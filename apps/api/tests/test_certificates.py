# apps/api/tests/test_certificates.py
"""Certificates (audit B7): issued only when complete, real completion date, public verification by id."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url


@pytest.fixture
def db(database_url: str, seeded: dict[str, Any]) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM certificates")
        yield conn
        conn.execute("DELETE FROM certificates")
        conn.execute(
            "DELETE FROM user_problem_progress WHERE user_id = (SELECT id FROM users WHERE email = 'student@example.com') "
            "AND problem_id IN (SELECT id FROM problems WHERE slug IN ('sql-002-anti-join', 'sql-004-self-join'))"
        )


def test_not_completed_topic_gives_409_and_unknown_gives_404(client: Any, db: Any) -> None:
    r = client.post("/api/certificates/topic/joins-and-unions")
    assert r.status_code == 409 and r.json()["code"] == "not_completed"
    assert client.post("/api/certificates/topic/nope").status_code == 404
    assert client.post("/api/certificates/course/nope").status_code == 404
    assert client.post("/api/certificates/badkind/sql").status_code == 422


def test_completed_topic_issues_once_with_the_completion_date_and_verifies(client: Any, anon: Any, db: Any) -> None:
    done_at = dt.datetime(2026, 11, 30, 8, 0, tzinfo=dt.UTC)
    # Solve every published problem of joins-and-unions (sql-001 is already solved in the seed).
    db.execute(
        "INSERT INTO user_problem_progress (user_id, problem_id, status, best_score, attempts, first_solved_at) "
        "SELECT u.id, p.id, 'solved', 100, 1, %s FROM users u, problems p "
        "WHERE u.email = 'student@example.com' AND p.slug IN ('sql-002-anti-join', 'sql-004-self-join') "
        "ON CONFLICT (user_id, problem_id) DO UPDATE SET status = 'solved', first_solved_at = EXCLUDED.first_solved_at",
        (done_at,),
    )
    db.execute(
        "UPDATE user_problem_progress SET first_solved_at = %s - interval '1 day' "
        "WHERE first_solved_at IS NULL AND user_id = (SELECT id FROM users WHERE email = 'student@example.com')",
        (done_at,),
    )
    first = client.post("/api/certificates/topic/joins-and-unions")
    assert first.status_code == 200, first.text
    cert = first.json()
    assert cert["id"].startswith("LY-") and len(cert["id"]) == 11
    assert cert["issued_at"].startswith("2026-11-30") and cert["holder"] == "Student"
    assert client.post("/api/certificates/topic/joins-and-unions").json()["id"] == cert["id"]  # idempotent
    assert [c["id"] for c in client.get("/api/certificates").json()] == [cert["id"]]

    anon.cookies.clear()
    ok = anon.get(f"/api/certificates/verify/{cert['id'].lower()}").json()
    assert ok["valid"] is True and ok["certificate"]["title"] == cert["title"]
    assert "example.com" not in str(ok)  # never the email
    assert anon.get("/api/certificates/verify/LY-XXXXXXXX").json() == {"valid": False, "certificate": None}
