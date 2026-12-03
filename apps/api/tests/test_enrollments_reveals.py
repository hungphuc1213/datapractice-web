# apps/api/tests/test_enrollments_reveals.py
"""Course enrollments and the ranking-point cut for opening a solution before solving (decision 2026-11-27)."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url
from app.services.community import POINTS, POINTS_AFTER_REVEAL, REVEAL_PENALTY_PCT


@pytest.fixture
def db(database_url: str, seeded: dict[str, Any]) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM course_enrollments")
        conn.execute("DELETE FROM solution_reveals")
        yield conn
        conn.execute("DELETE FROM course_enrollments")
        conn.execute("DELETE FROM solution_reveals")
        conn.execute("UPDATE problems SET editorial_md = '' WHERE slug IN ('sql-001-revenue', 'sql-002-anti-join')")


def test_penalty_is_heaviest_for_easy_problems() -> None:
    assert REVEAL_PENALTY_PCT["easy"] > REVEAL_PENALTY_PCT["medium"] > REVEAL_PENALTY_PCT["hard"]
    assert POINTS_AFTER_REVEAL == {"easy": 3, "medium": 10, "hard": 21}
    assert all(POINTS_AFTER_REVEAL[d] < POINTS[d] for d in POINTS)


def test_enroll_count_and_recent(client: Any, db: Any) -> None:
    # One TestClient per test touches the database: the session-wide `anon` client runs on another event loop.
    r = client.post("/api/courses/sql/enroll").json()
    assert r == {"course": "sql", "enrolled": True, "count": 1}
    assert client.post("/api/courses/sql/enroll").json()["count"] == 1  # idempotent

    mine = client.get("/api/courses/enrollments").json()
    assert mine["mine"] == ["sql"] and mine["counts"]["sql"] == 1 and set(mine["counts"]) >= {"sql", "excel", "story"}
    assert mine["recent"][0]["course"] == "sql" and mine["recent"][0]["name"] == "Student"
    assert "example.com" not in str(mine)  # never the email

    assert client.delete("/api/courses/sql/enroll").json() == {"course": "sql", "enrolled": False, "count": 0}
    assert client.post("/api/courses/nope/enroll").status_code == 422

    client.post("/api/auth/logout")
    guest = client.get("/api/courses/enrollments").json()
    assert guest["mine"] == [] and guest["counts"]["sql"] == 0
    assert guest["recent"] == []  # guests never see other learners' names (audit A2)
    assert client.post("/api/courses/sql/enroll").status_code == 401


def test_opening_solution_marks_only_unsolved_problems(client: Any, db: Any) -> None:
    db.execute("UPDATE problems SET editorial_md = '## Approach' WHERE slug IN ('sql-001-revenue', 'sql-002-anti-join')")
    # sql-001 is already solved by the student, sql-002 only attempted.
    assert client.get("/api/problems/sql-001-revenue/editorial").status_code == 200
    assert client.get("/api/problems/sql-002-anti-join/editorial").status_code == 200
    rows = db.execute(
        "SELECT p.slug FROM solution_reveals r JOIN problems p ON p.id = r.problem_id ORDER BY p.slug"
    ).fetchall()
    assert [r[0] for r in rows] == ["sql-002-anti-join"]
    assert client.get("/api/problems/sql-002-anti-join").json()["solution_revealed"] is True
    assert client.get("/api/problems/sql-001-revenue").json()["solution_revealed"] is False
