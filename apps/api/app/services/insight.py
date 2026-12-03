# apps/api/app/services/insight.py
"""Store and read learners' written insights."""

from __future__ import annotations

import uuid
from typing import Any

from sqlalchemy import text
from sqlalchemy.engine import Row
from sqlalchemy.ext.asyncio import AsyncSession

PROBLEM_SQL = text(
    """
    SELECT p.id, p.title, p.insight_question, p.insight_question_vi, p.visible_data_key, t.slug AS topic_slug,
           COALESCE(g.status = 'solved', false) AS solved
    FROM problems p
    JOIN topics t ON t.id = p.topic_id AND t.is_published
    LEFT JOIN user_problem_progress g ON g.problem_id = p.id AND g.user_id = :user_id
    WHERE p.slug = :slug AND p.is_published
    """
)
MINE_SQL = text(
    "SELECT body, score, feedback, updated_at, graded_at FROM user_insights WHERE user_id = :user_id AND problem_id = :pid"
)
TODAY_SQL = text(
    """
    SELECT count(*) FROM user_insights
    WHERE user_id = :user_id AND graded_at > now() - interval '1 day'
    """
)
UPSERT_SQL = text(
    """
    INSERT INTO user_insights (user_id, problem_id, body, score, feedback, graded_count, graded_at)
    VALUES (:user_id, :pid, :body, :score, CAST(:feedback AS jsonb), CASE WHEN :graded THEN 1 ELSE 0 END,
            CASE WHEN :graded THEN now() END)
    ON CONFLICT (user_id, problem_id) DO UPDATE SET
        body = EXCLUDED.body,
        score = EXCLUDED.score,
        feedback = EXCLUDED.feedback,
        graded_count = user_insights.graded_count + CASE WHEN :graded THEN 1 ELSE 0 END,
        graded_at = COALESCE(EXCLUDED.graded_at, user_insights.graded_at),
        updated_at = now()
    """
)


async def problem(session: AsyncSession, user_id: uuid.UUID, slug: str) -> Row[Any] | None:
    return (await session.execute(PROBLEM_SQL, {"user_id": user_id, "slug": slug})).first()


async def mine(session: AsyncSession, user_id: uuid.UUID, problem_id: int) -> Row[Any] | None:
    return (await session.execute(MINE_SQL, {"user_id": user_id, "pid": problem_id})).first()


async def graded_today(session: AsyncSession, user_id: uuid.UUID) -> int:
    return int((await session.execute(TODAY_SQL, {"user_id": user_id})).scalar_one())


async def save(
    session: AsyncSession,
    user_id: uuid.UUID,
    problem_id: int,
    body: str,
    score: int | None,
    feedback_json: str | None,
) -> None:
    await session.execute(
        UPSERT_SQL,
        {
            "user_id": user_id,
            "pid": problem_id,
            "body": body,
            "score": score,
            "feedback": feedback_json,
            "graded": feedback_json is not None,
        },
    )
    await session.commit()
