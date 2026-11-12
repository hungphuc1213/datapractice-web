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
        "INSERT INTO submission_test_results (submission_id, test_id, hidden, verdict, runtime_ms, output, error) "
        "VALUES (%s, 'visible', false, 'AC', 12, %s, NULL), (%s, 'hidden_1', true, 'WA', 9, NULL, NULL)",
        (sid, '{"columns": ["id"], "rows": [[1], [null]], "truncated": false}', sid),
    )
    db.execute(
        "UPDATE submissions SET status = 'done', verdict = 'WA', score = 33.33, runtime_ms = 21, "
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
    assert done["status"] == "done" and done["verdict"] == "WA" and done["score"] == 33.33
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
    }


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
