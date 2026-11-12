# apps/api/app/services/submissions.py
"""Submissions: create (queued), read one, list history. Plain SQL via sqlalchemy.text.

The API never reads problem_tests or the grading bucket: it stores the code and enqueues; the worker
fills status/verdict/results. Hidden test rows have NULL output/error by a DB CHECK, and the response
schema drops those fields for hidden tests anyway (architecture §8).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.catalog import TableData
from app.schemas.submissions import SubmissionListItem, SubmissionOut, TestResultOut

PROBLEM_FOR_SUBMIT_SQL = text(
    """
    SELECT p.id, p.version
    FROM problems p JOIN topics t ON t.id = p.topic_id AND t.is_published
    WHERE p.slug = :slug AND p.is_published
    """
)

PENDING_SQL = text(
    """
    SELECT count(*) FROM submissions
    WHERE user_id = :user_id AND problem_id = :problem_id AND status IN ('queued', 'running')
    """
)

INSERT_SQL = text(
    """
    INSERT INTO submissions (user_id, problem_id, problem_version, mode, code)
    VALUES (:user_id, :problem_id, :version, :mode, :code)
    RETURNING id, status
    """
)

GET_SQL = text(
    """
    SELECT s.id, s.user_id, s.mode, s.status, s.verdict, s.score, s.runtime_ms, s.error,
           s.problem_version, s.code, s.created_at, s.finished_at, p.slug AS problem_slug
    FROM submissions s JOIN problems p ON p.id = s.problem_id
    WHERE s.id = :id
    """
)

RESULTS_SQL = text(
    """
    SELECT test_id, hidden, verdict, runtime_ms, output, error
    FROM submission_test_results WHERE submission_id = :id ORDER BY id
    """
)

# Keyset pagination on created_at; nullable filters cast so asyncpg infers a type for NULL.
LIST_SQL = text(
    """
    SELECT s.id, s.mode, s.status, s.verdict, s.score, s.created_at, p.slug AS problem_slug
    FROM submissions s JOIN problems p ON p.id = s.problem_id
    WHERE s.user_id = :user_id
      AND (CAST(:slug AS text) IS NULL OR p.slug = CAST(:slug AS text))
      AND (CAST(:mode AS text) IS NULL OR s.mode = CAST(:mode AS text))
      AND (CAST(:before AS timestamptz) IS NULL OR s.created_at < CAST(:before AS timestamptz))
    ORDER BY s.created_at DESC
    LIMIT :limit
    """
)


async def find_problem(session: AsyncSession, slug: str) -> tuple[int, str] | None:
    row = (await session.execute(PROBLEM_FOR_SUBMIT_SQL, {"slug": slug})).first()
    return (row.id, row.version) if row else None


async def pending_count(session: AsyncSession, user_id: uuid.UUID, problem_id: int) -> int:
    return int((await session.execute(PENDING_SQL, {"user_id": user_id, "problem_id": problem_id})).scalar_one())


async def create(
    session: AsyncSession, user_id: uuid.UUID, problem_id: int, version: str, mode: str, code: str
) -> tuple[uuid.UUID, str]:
    row = (
        await session.execute(
            INSERT_SQL,
            {"user_id": user_id, "problem_id": problem_id, "version": version, "mode": mode, "code": code},
        )
    ).one()
    await session.commit()  # commit BEFORE enqueue: the worker must find the row
    return row.id, row.status


async def mark_failed(session: AsyncSession, submission_id: uuid.UUID, error: str) -> None:
    await session.execute(
        text(
            "UPDATE submissions SET status = 'failed', verdict = 'SE', error = :error, finished_at = now() "
            "WHERE id = :id AND status = 'queued'"
        ),
        {"id": submission_id, "error": error},
    )
    await session.commit()


def _table(value: Any) -> TableData | None:
    if not isinstance(value, dict):
        return None
    return TableData(
        columns=[str(c) for c in value.get("columns", [])],
        rows=[[None if c is None else str(c) for c in row] for row in value.get("rows", [])],
        truncated=bool(value.get("truncated", False)),
    )


async def get(
    session: AsyncSession, submission_id: uuid.UUID, poll_after_ms: int
) -> tuple[uuid.UUID, SubmissionOut] | None:
    """(owner_id, submission) or None."""
    row = (await session.execute(GET_SQL, {"id": submission_id})).first()
    if row is None:
        return None
    results = (await session.execute(RESULTS_SQL, {"id": submission_id})).all()
    tests = [
        TestResultOut(
            test_id=r.test_id,
            hidden=r.hidden,
            verdict=r.verdict,
            runtime_ms=r.runtime_ms,
            output=None if r.hidden else _table(r.output),
            error=None if r.hidden else r.error,
        )
        for r in results
    ]
    pending = row.status in ("queued", "running")
    out = SubmissionOut(
        id=row.id,
        mode=row.mode,
        status=row.status,
        verdict=row.verdict,
        score=row.score,
        runtime_ms=row.runtime_ms,
        error=row.error,
        problem_slug=row.problem_slug,
        problem_version=row.problem_version,
        code=row.code,
        created_at=row.created_at,
        finished_at=row.finished_at,
        tests=tests,
        poll_after_ms=poll_after_ms if pending else None,
    )
    return row.user_id, out


async def list_for_user(
    session: AsyncSession,
    user_id: uuid.UUID,
    *,
    slug: str | None,
    mode: str | None,
    before: dt.datetime | None,
    limit: int,
) -> list[SubmissionListItem]:
    rows = (
        await session.execute(
            LIST_SQL, {"user_id": user_id, "slug": slug, "mode": mode, "before": before, "limit": limit}
        )
    ).all()
    return [
        SubmissionListItem(
            id=r.id,
            mode=r.mode,
            status=r.status,
            verdict=r.verdict,
            score=r.score,
            problem_slug=r.problem_slug,
            created_at=r.created_at,
        )
        for r in rows
    ]
