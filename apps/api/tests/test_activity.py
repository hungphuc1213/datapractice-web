# apps/api/tests/test_activity.py
"""GET /api/me/activity: per-day counts in the learner's time zone, streak, total solved."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterator
from typing import Any
from zoneinfo import ZoneInfo

import psycopg
import pytest

from app.core.config import libpq_url

TZ = "Asia/Ho_Chi_Minh"


@pytest.fixture
def db(database_url: str) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM submission_test_results")
        conn.execute("DELETE FROM submissions")
        yield conn
        conn.execute("DELETE FROM submissions")


def add(db: Any, mode: str, verdict: str | None, at: dt.datetime, slug: str = "sql-001-revenue") -> None:
    db.execute(
        "INSERT INTO submissions (user_id, problem_id, problem_version, mode, code, status, verdict, created_at) "
        "SELECT u.id, p.id, p.version, %s, 'SELECT 1', 'done', %s, %s "
        "FROM users u, problems p WHERE u.email = 'student@example.com' AND p.slug = %s",
        (mode, verdict, at, slug),
    )


def local(day: dt.date, hour: int) -> dt.datetime:
    return dt.datetime.combine(day, dt.time(hour), tzinfo=ZoneInfo(TZ))


def test_days_are_counted_in_the_learner_time_zone(client: Any, db: Any) -> None:
    today = dt.datetime.now(ZoneInfo(TZ)).date()
    yesterday = today - dt.timedelta(days=1)
    add(db, "run", None, local(yesterday, 23))  # 23:00 local = still yesterday
    add(db, "submit", "WA", local(today, 0))  # 00:30-ish local = today (UTC: still yesterday)
    add(db, "submit", "AC", local(today, 9))
    add(db, "submit", "AC", local(today, 10))  # same problem solved twice -> solved = 1
    add(db, "submit", "AC", local(today, 11), slug="sql-002-anti-join")

    r = client.get("/api/me/activity", params={"from": yesterday.isoformat(), "to": today.isoformat(), "tz": TZ})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["timezone"] == TZ
    assert body["days"] == [
        {"date": yesterday.isoformat(), "runs": 1, "submissions": 0, "solved": 0},
        {"date": today.isoformat(), "runs": 0, "submissions": 4, "solved": 2},
    ]
    assert body["current_streak"] == 1  # yesterday only had a run


def test_streak_counts_consecutive_submit_days(client: Any, db: Any) -> None:
    today = dt.datetime.now(ZoneInfo(TZ)).date()
    for back in (1, 2, 3, 5):  # yesterday, 2 and 3 days ago, then a gap
        add(db, "submit", "WA", local(today - dt.timedelta(days=back), 12))
    body = client.get("/api/me/activity", params={"tz": TZ}).json()
    assert body["current_streak"] == 3  # a streak ending yesterday still counts


def test_defaults_to_current_month(client: Any, db: Any) -> None:
    body = client.get("/api/me/activity").json()
    today = dt.datetime.now(ZoneInfo("UTC")).date()
    assert body["from_date"] == today.replace(day=1).isoformat()
    assert body["to_date"] == today.isoformat()
    assert body["days"] == [] and body["current_streak"] == 0
    assert isinstance(body["total_solved"], int)


def test_validation(client: Any, anon: Any) -> None:
    assert client.get("/api/me/activity", params={"tz": "Mars/Base"}).json()["code"] == "invalid_timezone"
    r = client.get("/api/me/activity", params={"from": "2026-02-01", "to": "2026-01-01"})
    assert r.status_code == 422 and r.json()["code"] == "invalid_range"
    r = client.get("/api/me/activity", params={"from": "2024-01-01", "to": "2026-01-01"})
    assert r.json()["code"] == "invalid_range"
    assert anon.get("/api/me/activity").status_code == 401


def test_only_own_activity(client: Any, db: Any) -> None:
    db.execute(
        "INSERT INTO submissions (user_id, problem_id, problem_version, mode, code, status, verdict) "
        "SELECT u.id, p.id, p.version, 'submit', 'x', 'done', 'AC' FROM users u, problems p "
        "WHERE u.email = 'admin@example.com' AND p.slug = 'sql-001-revenue'"
    )
    assert client.get("/api/me/activity", params={"tz": TZ}).json()["days"] == []
