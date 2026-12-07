# apps/api/tests/test_certificates.py
"""Certificates (audit B7): whole courses only (2026-12-03), issued only when complete, real completion date,
public verification by id."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url

STUDENT = "(SELECT id FROM users WHERE email = 'student@example.com')"


@pytest.fixture
def db(database_url: str, seeded: dict[str, Any]) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM certificates")
        yield conn
        conn.execute("DELETE FROM certificates")
        # Back to the seed: sql-001 solved, sql-002 attempted, nothing else.
        conn.execute(
            f"DELETE FROM user_problem_progress WHERE user_id = {STUDENT} AND problem_id IN "
            "(SELECT id FROM problems WHERE slug NOT IN ('sql-001-revenue', 'sql-002-anti-join'))"
        )
        conn.execute(
            f"UPDATE user_problem_progress SET status = 'attempted', best_score = 33.3, first_solved_at = NULL "
            f"WHERE user_id = {STUDENT} AND problem_id = (SELECT id FROM problems WHERE slug = 'sql-002-anti-join')"
        )
        conn.execute(
            f"UPDATE user_problem_progress SET first_solved_at = NULL "
            f"WHERE user_id = {STUDENT} AND problem_id = (SELECT id FROM problems WHERE slug = 'sql-001-revenue')"
        )


def test_topic_certificates_are_gone(client: Any, db: Any) -> None:
    # Topic certificates were withdrawn: the kind is rejected by validation, whatever the topic.
    assert client.post("/api/certificates/topic/joins-and-unions").status_code == 422
    assert client.post("/api/certificates/badkind/sql").status_code == 422
    with pytest.raises(psycopg.errors.CheckViolation):  # migration 0024 check
        db.execute(
            f"INSERT INTO certificates (id, user_id, kind, ref, title, issued_at) "
            f"VALUES ('LY-TOPIC000', {STUDENT}, 'topic', 'joins-and-unions', 'x', now())"
        )


def test_not_completed_course_gives_409_and_unknown_gives_404(client: Any, db: Any) -> None:
    r = client.post("/api/certificates/course/sql")
    assert r.status_code == 409 and r.json()["code"] == "not_completed"
    assert client.post("/api/certificates/course/nope").status_code == 404


def test_completed_course_issues_once_with_the_completion_date_and_verifies(client: Any, anon: Any, db: Any) -> None:
    done_at = dt.datetime(2026, 11, 30, 8, 0, tzinfo=dt.UTC)
    # Solve every published problem of every published SQL topic; the last first-solve is done_at.
    db.execute(
        "INSERT INTO user_problem_progress (user_id, problem_id, status, best_score, attempts, first_solved_at) "
        "SELECT u.id, p.id, 'solved', 100, 1, %s - interval '1 day' FROM users u, problems p "
        "JOIN topics t ON t.id = p.topic_id "
        "WHERE u.email = 'student@example.com' AND p.is_published AND t.is_published AND t.course = 'sql' "
        "ON CONFLICT (user_id, problem_id) DO UPDATE SET status = 'solved', first_solved_at = EXCLUDED.first_solved_at",
        (done_at,),
    )
    db.execute(
        f"UPDATE user_problem_progress SET first_solved_at = %s WHERE user_id = {STUDENT} "
        "AND problem_id = (SELECT id FROM problems WHERE slug = 'sql-001-revenue')",
        (done_at,),
    )
    first = client.post("/api/certificates/course/sql")
    assert first.status_code == 200, first.text
    cert = first.json()
    assert cert["id"].startswith("LY-") and len(cert["id"]) == 11
    assert cert["kind"] == "course" and cert["title"] == "SQL for Data Analysis"
    assert cert["issued_at"].startswith("2026-11-30") and cert["holder"] == "Student"
    assert client.post("/api/certificates/course/sql").json()["id"] == cert["id"]  # idempotent
    assert [c["id"] for c in client.get("/api/certificates").json()] == [cert["id"]]

    anon.cookies.clear()
    ok = anon.get(f"/api/certificates/verify/{cert['id'].lower()}").json()
    assert ok["valid"] is True and ok["certificate"]["title"] == cert["title"]
    assert "example.com" not in str(ok)  # never the email
    assert anon.get("/api/certificates/verify/LY-XXXXXXXX").json() == {"valid": False, "certificate": None}
