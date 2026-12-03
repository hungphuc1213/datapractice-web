# apps/api/app/services/activity.py
"""Per-day practice activity of one learner, in the learner's time zone."""

from __future__ import annotations

import datetime as dt
import uuid

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.activity import ActivityDay

# created_at is timestamptz; the day is taken in the learner's zone (validated by the caller).
DAYS_SQL = text(
    """
    SELECT (s.created_at AT TIME ZONE CAST(:tz AS text))::date AS day,
           count(*) FILTER (WHERE s.mode = 'run') AS runs,
           count(*) FILTER (WHERE s.mode = 'submit') AS submissions,
           count(DISTINCT s.problem_id) FILTER (WHERE s.mode = 'submit' AND s.verdict = 'AC') AS solved
    FROM submissions s
    WHERE s.user_id = :user_id
      AND s.created_at >= (CAST(:from_date AS date)::timestamp AT TIME ZONE CAST(:tz AS text))
      AND s.created_at < ((CAST(:to_date AS date) + 1)::timestamp AT TIME ZONE CAST(:tz AS text))
    GROUP BY 1
    ORDER BY 1
    """
)

SUBMIT_DAYS_SQL = text(
    """
    SELECT DISTINCT (created_at AT TIME ZONE CAST(:tz AS text))::date AS day
    FROM submissions
    WHERE user_id = :user_id AND mode = 'submit'
      AND created_at >= ((CAST(:today AS date) - 400)::timestamp AT TIME ZONE CAST(:tz AS text))
    ORDER BY 1 DESC
    """
)

TOTAL_SOLVED_SQL = text("SELECT count(*) FROM user_problem_progress WHERE user_id = :user_id AND status = 'solved'")


async def days(
    session: AsyncSession, user_id: uuid.UUID, from_date: dt.date, to_date: dt.date, tz: str
) -> list[ActivityDay]:
    rows = (
        await session.execute(DAYS_SQL, {"user_id": user_id, "from_date": from_date, "to_date": to_date, "tz": tz})
    ).all()
    return [ActivityDay(date=r.day, runs=r.runs, submissions=r.submissions, solved=r.solved) for r in rows]


async def current_streak(session: AsyncSession, user_id: uuid.UUID, today: dt.date, tz: str) -> int:
    """Consecutive days with a submit ending today; a streak that ended yesterday still counts."""
    submit_days = [
        r.day for r in (await session.execute(SUBMIT_DAYS_SQL, {"user_id": user_id, "today": today, "tz": tz}))
    ]
    if not submit_days or submit_days[0] < today - dt.timedelta(days=1):
        return 0
    streak, expected = 0, submit_days[0]
    for day in submit_days:
        if day != expected:
            break
        streak += 1
        expected = day - dt.timedelta(days=1)
    return streak


async def total_solved(session: AsyncSession, user_id: uuid.UUID) -> int:
    return int((await session.execute(TOTAL_SOLVED_SQL, {"user_id": user_id})).scalar_one())
