# apps/api/app/services/submissions.py
"""Submissions: create (queued), read one, list history. Plain SQL via sqlalchemy.text.

The API never reads problem_tests or the grading bucket: it stores the code and enqueues; the worker
fills status/verdict/results. Hidden test rows have NULL output/error by a DB CHECK, and the response
schema drops those fields for hidden tests anyway (architecture §8).
"""

from __future__ import annotations

import asyncio
import datetime as dt
import json
import uuid
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.catalog import TableData
from app.schemas.submissions import Diagnosis, SubmissionListItem, SubmissionOut, TestReason, TestResultOut
from app.services.catalog import loc, test_cases

PROBLEM_FOR_SUBMIT_SQL = text(
    """
    SELECT p.id, p.version, t.slug AS topic_slug, p.type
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
           s.problem_version, s.code, s.created_at, s.finished_at, s.diagnosis, p.slug AS problem_slug,
           p.tests_info
    FROM submissions s JOIN problems p ON p.id = s.problem_id
    WHERE s.id = :id
    """
)

RESULTS_SQL = text(
    """
    SELECT test_id, hidden, verdict, runtime_ms, output, error, reason
    FROM submission_test_results WHERE submission_id = :id ORDER BY id
    """
)

# Keyset pagination on created_at; nullable filters cast so asyncpg infers a type for NULL.
LIST_SQL = text(
    f"""
    SELECT s.id, s.mode, s.status, s.verdict, s.score, s.runtime_ms, s.created_at,
           p.slug AS problem_slug, {loc("p.title", "p.title_vi")} AS problem_title, p.difficulty,
           t.slug AS topic_slug, {loc("t.title", "t.title_vi")} AS topic_title
    FROM submissions s
    JOIN problems p ON p.id = s.problem_id
    JOIN topics t ON t.id = p.topic_id
    WHERE s.user_id = :user_id
      AND p.is_published
      AND (CAST(:slug AS text) IS NULL OR p.slug = CAST(:slug AS text))
      AND (CAST(:mode AS text) IS NULL OR s.mode = CAST(:mode AS text))
      AND (CAST(:before AS timestamptz) IS NULL OR s.created_at < CAST(:before AS timestamptz))
    ORDER BY s.created_at DESC
    LIMIT :limit
    """
)


async def find_problem(session: AsyncSession, slug: str) -> tuple[int, str, str, str] | None:
    """(problem id, version, topic slug, problem type) of a published problem."""
    row = (await session.execute(PROBLEM_FOR_SUBMIT_SQL, {"slug": slug})).first()
    return (row.id, row.version, row.topic_slug, row.type) if row else None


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


GRADED_VERDICTS = {"AC", "WA"}


def public_verdict(mode: str, verdict: str | None) -> str | None:
    """Run is not graded: hide AC/WA, keep execution errors (CE/RE/TLE/MLE/SE)."""
    if mode == "run" and verdict in GRADED_VERDICTS:
        return None
    return verdict


def _table(value: Any) -> TableData | None:
    if not isinstance(value, dict):
        return None
    return TableData(
        columns=[str(c) for c in value.get("columns", [])],
        rows=[[None if c is None else str(c) for c in row] for row in value.get("rows", [])],
        truncated=bool(value.get("truncated", False)),
    )


_REASON_PARAMS = {"expected", "got", "missing", "extra", "direction", "columns", "hint"}


def _reason(mode: str, raw: Any) -> TestReason | None:
    """Data-free reason of one test (grader.explain). Run is not graded, so no reason there.

    Only whitelisted params pass, so a future worker bug cannot leak anything else.
    """
    if mode != "submit" or not raw:
        return None
    data = raw if isinstance(raw, dict) else json.loads(raw)
    params = {k: v for k, v in (data.get("params") or {}).items() if k in _REASON_PARAMS}
    return TestReason(code=str(data.get("code", "")), params=params)


def _diagnosis(mode: str, verdict: str | None, raw: Any, lang: str = "en") -> Diagnosis | None:
    """Only for graded (submit) answers that are not accepted; Run stays ungraded.

    The worker stores the author's notes in both languages (mistake / mistake_vi, pitfalls /
    pitfalls_vi); hints carry code + params and the web renders them in the learner's language.
    """
    if mode != "submit" or verdict in (None, "AC") or not raw:
        return None
    data = dict(raw if isinstance(raw, dict) else json.loads(raw))
    mistake_vi = data.pop("mistake_vi", None)
    pitfalls_vi = data.pop("pitfalls_vi", None)
    if lang == "vi":
        if mistake_vi:
            data["mistake"] = mistake_vi
        if pitfalls_vi and len(pitfalls_vi) == len(data.get("pitfalls") or []):
            data["pitfalls"] = [vi or en for vi, en in zip(pitfalls_vi, data["pitfalls"], strict=True)]
    try:
        return Diagnosis.model_validate(data)
    except ValueError:
        return None


STATUS_SQL = text("SELECT status FROM submissions WHERE id = :id")


async def wait_until_done(session: AsyncSession, submission_id: uuid.UUID, max_s: float, step_s: float = 0.1) -> None:
    """Return as soon as the submission is no longer queued/running, or after max_s (long poll).
    PostgreSQL READ COMMITTED: every check sees the worker's latest commit without ending the transaction.
    (No rollback here: it would expire the signed-in user loaded in this session -> MissingGreenlet, 500.)"""
    deadline = asyncio.get_running_loop().time() + max_s
    while True:
        status = (await session.execute(STATUS_SQL, {"id": submission_id})).scalar_one_or_none()
        if status not in ("queued", "running") or asyncio.get_running_loop().time() >= deadline:
            return
        await asyncio.sleep(step_s)


async def get(
    session: AsyncSession, submission_id: uuid.UUID, poll_after_ms: int, lang: str = "en"
) -> tuple[uuid.UUID, SubmissionOut] | None:
    """(owner_id, submission) or None."""
    row = (await session.execute(GET_SQL, {"id": submission_id})).first()
    if row is None:
        return None
    results = (await session.execute(RESULTS_SQL, {"id": submission_id})).all()
    info = test_cases(row.tests_info, lang)
    tests = [
        TestResultOut(
            test_id=r.test_id,
            hidden=r.hidden,
            verdict=public_verdict(row.mode, r.verdict),
            runtime_ms=r.runtime_ms,
            output=None if r.hidden else _table(r.output),
            error=None if r.hidden else r.error,
            reason=_reason(row.mode, r.reason),
            number=info[r.test_id].number if r.test_id in info else i,
            checks=info[r.test_id].checks if r.test_id in info else [],
        )
        for i, r in enumerate(results, start=1)
    ]
    pending = row.status in ("queued", "running")
    out = SubmissionOut(
        id=row.id,
        mode=row.mode,
        status=row.status,
        verdict=public_verdict(row.mode, row.verdict),
        score=None if row.mode == "run" else row.score,
        runtime_ms=row.runtime_ms,
        diagnosis=_diagnosis(row.mode, row.verdict, row.diagnosis, lang),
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
    lang: str = "en",
) -> list[SubmissionListItem]:
    rows = (
        await session.execute(
            LIST_SQL,
            {"user_id": user_id, "slug": slug, "mode": mode, "before": before, "limit": limit, "lang": lang},
        )
    ).all()
    return [
        SubmissionListItem(
            id=r.id,
            mode=r.mode,
            status=r.status,
            verdict=public_verdict(r.mode, r.verdict),
            score=None if r.mode == "run" else r.score,
            problem_slug=r.problem_slug,
            problem_title=r.problem_title,
            difficulty=r.difficulty,
            topic_slug=r.topic_slug,
            topic_title=r.topic_title,
            runtime_ms=r.runtime_ms,
            created_at=r.created_at,
        )
        for r in rows
    ]
