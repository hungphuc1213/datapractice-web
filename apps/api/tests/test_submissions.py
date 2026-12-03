# apps/api/tests/test_submissions.py
"""POST/GET /api/submissions with a fake queue (no Redis); the worker's writes are simulated in SQL."""

from __future__ import annotations

import uuid
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url
from app.services.queue import get_queue

from .conftest import PASSWORD


class FakeQueue:
    def __init__(self) -> None:
        self.enqueued: list[uuid.UUID] = []
        self.hits: dict[str, int] = {}
        self.fail = False

    async def enqueue(self, submission_id: uuid.UUID) -> None:
        if self.fail:
            raise ConnectionError("redis down")
        self.enqueued.append(submission_id)

    async def allow(self, key: str, limit: int, window_s: int) -> bool:
        self.hits[key] = self.hits.get(key, 0) + 1
        return self.hits[key] <= limit


@pytest.fixture
def queue(app: Any) -> Iterator[FakeQueue]:
    fake = FakeQueue()
    app.dependency_overrides[get_queue] = lambda: fake
    yield fake
    app.dependency_overrides.pop(get_queue, None)


@pytest.fixture
def db(database_url: str) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        yield conn
        conn.execute("UPDATE submissions SET status = 'done' WHERE status IN ('queued', 'running')")


def submit(client: Any, mode: str = "submit", slug: str = "sql-001-revenue", code: str = "SELECT 1") -> Any:
    return client.post("/api/submissions", json={"problem_slug": slug, "code": code, "mode": mode})


def finish_as_worker(db: Any, sid: str) -> None:
    """What the worker writes for a WA: visible output kept, hidden test without output/error."""
    db.execute(
        "INSERT INTO submission_test_results "
        "(submission_id, test_id, hidden, verdict, runtime_ms, output, error, reason) "
        "VALUES (%s, 'visible', false, 'AC', 12, %s, NULL, '{\"code\": \"ok\", \"params\": {}}'), "
        "(%s, 'hidden_1', true, 'WA', 9, NULL, NULL, %s)",
        (
            sid,
            '{"columns": ["id"], "rows": [[1], [null]], "truncated": false}',
            sid,
            # a param outside the whitelist must never reach the client
            '{"code": "values", "params": {"columns": ["revenue"], "hint": "", "row": 7}}',
        ),
    )
    db.execute(
        "UPDATE submissions SET status = 'done', verdict = 'WA', score = 50, runtime_ms = 21, "
        "started_at = now(), finished_at = now() WHERE id = %s",
        (sid,),
    )


def test_submit_queues_and_polls(client: Any, queue: FakeQueue, db: Any) -> None:
    r = submit(client)
    assert r.status_code == 202, r.text
    body = r.json()
    assert body["status"] == "queued" and body["poll_after_ms"] > 0
    assert queue.enqueued == [uuid.UUID(body["id"])]

    pending = client.get(f"/api/submissions/{body['id']}").json()
    assert pending["status"] == "queued" and pending["tests"] == [] and pending["poll_after_ms"] > 0
    assert pending["problem_slug"] == "sql-001-revenue" and pending["problem_version"] == "v1"

    finish_as_worker(db, body["id"])
    done = client.get(f"/api/submissions/{body['id']}").json()
    assert done["status"] == "done" and done["verdict"] == "WA" and done["score"] == 50
    assert done["poll_after_ms"] is None and done["code"] == "SELECT 1"
    visible, hidden = done["tests"]
    assert visible["output"] == {"columns": ["id"], "rows": [["1"], [None]], "truncated": False}
    assert hidden == {
        "test_id": "hidden_1",
        "hidden": True,
        "verdict": "WA",
        "runtime_ms": 9,
        "output": None,
        "error": None,
        "reason": {"code": "values", "params": {"columns": ["revenue"], "hint": ""}},
        "number": 2,
        "checks": [{"kind": "trap", "text": "Uses INNER JOIN"}],
    }
    assert visible["reason"] == {"code": "ok", "params": {}}


def test_one_pending_submission_per_problem(client: Any, queue: FakeQueue, db: Any) -> None:
    assert submit(client).status_code == 202
    r = submit(client, mode="run")
    assert r.status_code == 429 and r.json()["code"] == "submission_pending"
    assert submit(client, slug="sql-002-anti-join").status_code == 202  # other problem is fine


def test_rate_limit(client: Any, queue: FakeQueue, db: Any, settings: Any) -> None:
    for _ in range(settings.submit_per_min):
        assert submit(client).status_code == 202
        db.execute("UPDATE submissions SET status = 'done' WHERE status = 'queued'")
    r = submit(client)
    assert r.status_code == 429 and r.json()["code"] == "rate_limited"
    assert submit(client, mode="run").status_code == 202  # run has its own budget


def test_validation(client: Any, queue: FakeQueue, settings: Any) -> None:
    assert submit(client, slug="nope").status_code == 404
    assert submit(client, slug="sql-003-removed").status_code == 404  # unpublished
    assert submit(client, mode="grade").status_code == 422
    assert submit(client, code="   ").json()["code"] == "empty_code"
    assert submit(client, code="x" * (settings.max_code_chars + 1)).status_code == 413
    assert queue.enqueued == []


def test_enqueue_failure_marks_failed(client: Any, queue: FakeQueue, db: Any) -> None:
    queue.fail = True
    r = submit(client)
    assert r.status_code == 503
    status, verdict = db.execute("SELECT status, verdict FROM submissions ORDER BY created_at DESC LIMIT 1").fetchone()
    assert (status, verdict) == ("failed", "SE")


def test_requires_login(anon: Any) -> None:
    assert anon.post("/api/submissions", json={"problem_slug": "x", "code": "y", "mode": "run"}).status_code == 401
    assert anon.get("/api/submissions").status_code == 401


def test_other_users_cannot_read(client: Any, queue: FakeQueue, db: Any, app: Any) -> None:
    from fastapi.testclient import TestClient

    sid = submit(client).json()["id"]
    student2 = "student2@example.com"
    db.execute(
        "INSERT INTO users (email, password_hash) SELECT %s, password_hash FROM users "
        "WHERE email = 'student@example.com' ON CONFLICT DO NOTHING",
        (student2,),
    )
    with TestClient(app) as other:
        assert other.post("/api/auth/login", json={"email": student2, "password": PASSWORD}).status_code == 200
        assert other.get(f"/api/submissions/{sid}").status_code == 404
        assert all(item["id"] != sid for item in other.get("/api/submissions").json())
    with TestClient(app) as admin:
        admin.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD})
        assert admin.get(f"/api/submissions/{sid}").status_code == 200
    assert client.get(f"/api/submissions/{uuid.uuid4()}").status_code == 404


def test_history(client: Any, queue: FakeQueue, db: Any) -> None:
    first = submit(client, mode="run", slug="sql-004-self-join").json()["id"]
    db.execute("UPDATE submissions SET status = 'done' WHERE id = %s", (first,))
    second = submit(client, mode="submit", slug="sql-004-self-join").json()["id"]

    items = client.get("/api/submissions", params={"problem_slug": "sql-004-self-join"}).json()
    assert [i["id"] for i in items] == [second, first]  # newest first
    runs = client.get("/api/submissions", params={"problem_slug": "sql-004-self-join", "mode": "run"}).json()
    assert [i["id"] for i in runs] == [first]
    older = client.get(
        "/api/submissions", params={"problem_slug": "sql-004-self-join", "before": items[0]["created_at"]}
    ).json()
    assert [i["id"] for i in older] == [first]
    assert len(client.get("/api/submissions", params={"limit": 1}).json()) == 1


def test_run_is_not_graded(client: Any, queue: FakeQueue, db: Any) -> None:
    """Run only executes the query: AC/WA and the score are hidden, execution errors are not."""
    sid = submit(client, mode="run").json()["id"]
    db.execute(
        "INSERT INTO submission_test_results (submission_id, test_id, hidden, verdict, runtime_ms, output, error) "
        "VALUES (%s, 'visible', false, 'WA', 8, %s, NULL)",
        (sid, '{"columns": ["id"], "rows": [[1]], "truncated": false}'),
    )
    db.execute(
        "UPDATE submissions SET status = 'done', verdict = 'WA', score = 0, finished_at = now() WHERE id = %s", (sid,)
    )
    run = client.get(f"/api/submissions/{sid}").json()
    assert run["verdict"] is None and run["score"] is None
    assert run["tests"][0]["verdict"] is None and run["tests"][0]["output"]["rows"] == [["1"]]
    listed = next(i for i in client.get("/api/submissions", params={"mode": "run"}).json() if i["id"] == sid)
    assert listed["verdict"] is None and listed["score"] is None

    sid2 = submit(client, mode="run", slug="sql-002-anti-join", code="SELECT 1/0").json()["id"]
    db.execute(
        "UPDATE submissions SET status = 'done', verdict = 'RE', error = 'division by zero' WHERE id = %s", (sid2,)
    )
    errored = client.get(f"/api/submissions/{sid2}").json()
    assert errored["verdict"] == "RE" and errored["error"] == "division by zero"


def test_problem_detail_returns_latest_accepted_code(client: Any, queue: FakeQueue, db: Any) -> None:
    assert client.get("/api/problems/sql-004-self-join").json()["accepted_code"] is None
    old = submit(client, slug="sql-004-self-join", code="SELECT 'first AC'").json()["id"]
    db.execute(
        "UPDATE submissions SET status = 'done', verdict = 'AC', finished_at = now() - interval '1 day' WHERE id = %s",
        (old,),
    )
    new = submit(client, slug="sql-004-self-join", code="SELECT 'latest AC'").json()["id"]
    db.execute("UPDATE submissions SET status = 'done', verdict = 'AC', finished_at = now() WHERE id = %s", (new,))
    wa = submit(client, slug="sql-004-self-join", code="SELECT 'wrong'").json()["id"]
    db.execute("UPDATE submissions SET status = 'done', verdict = 'WA', finished_at = now() WHERE id = %s", (wa,))
    run = submit(client, mode="run", slug="sql-004-self-join", code="SELECT 'run'").json()["id"]
    db.execute("UPDATE submissions SET status = 'done', verdict = 'AC', finished_at = now() WHERE id = %s", (run,))

    detail = client.get("/api/problems/sql-004-self-join").json()
    assert detail["accepted_code"] == "SELECT 'latest AC'"  # runs and wrong answers never count
    assert detail["accepted_at"] is not None
