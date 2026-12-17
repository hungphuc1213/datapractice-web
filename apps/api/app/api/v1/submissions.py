# apps/api/app/api/v1/submissions.py
"""Run / Submit + polling + history (architecture §4.2-4.3).

POST   /api/submissions           -> 202 {id, status: queued, poll_after_ms}
GET    /api/submissions/{id}      -> owner (or admin) only; others get 404, not 403
                                     ?wait_ms=N (<= 10000): long poll, answers as soon as grading ends
GET    /api/submissions           -> the caller's history, newest first (keyset: ?before=created_at)
"""

from __future__ import annotations

import datetime as dt
import logging
import uuid
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Query

from app.api.deps import CurrentUser, LangDep, SessionDep, SettingsDep
from app.core.errors import ApiError, not_found
from app.schemas.submissions import SubmissionAccepted, SubmissionCreate, SubmissionListItem, SubmissionOut
from app.services import submissions
from app.services.access import require_access
from app.services.queue import Queue, get_queue

log = logging.getLogger(__name__)
router = APIRouter(prefix="/submissions", tags=["submissions"])
QueueDep = Annotated[Queue, Depends(get_queue)]


@router.post("", status_code=202, response_model=SubmissionAccepted)
async def create_submission(
    body: SubmissionCreate, user: CurrentUser, session: SessionDep, settings: SettingsDep, queue: QueueDep
) -> SubmissionAccepted:
    if len(body.code) > settings.max_code_chars:
        raise ApiError(413, "code_too_large", f"Code is longer than {settings.max_code_chars} characters")
    if not body.code.strip():
        raise ApiError(422, "empty_code", "Code is empty")
    found = await submissions.find_problem(session, body.problem_slug)
    if found is None:
        raise not_found("Problem")
    problem_id, version, topic_slug, _problem_type = found
    require_access(user, topic_slug, settings)

    # One pending job per user and problem: protects the queue from double clicks and scripts.
    if await submissions.pending_count(session, user.id, problem_id) > 0:
        raise ApiError(429, "submission_pending", "Wait for your previous run to finish")
    limit = settings.submit_per_min if body.mode == "submit" else settings.run_per_min
    if not await queue.allow(f"rl:{body.mode}:{user.id}", limit, 60):
        raise ApiError(429, "rate_limited", f"Too many {body.mode}s: at most {limit} per minute")

    submission_id, status = await submissions.create(session, user.id, problem_id, version, body.mode, body.code)
    try:
        await queue.enqueue(submission_id)
    except Exception as exc:  # the row exists; fail it so the learner is not left polling forever
        log.exception("enqueue failed for %s", submission_id)
        await submissions.mark_failed(session, submission_id, "Could not queue the submission. Please retry.")
        if isinstance(exc, ApiError):
            raise
        raise ApiError(503, "queue_unavailable", "Grading is temporarily unavailable") from exc
    return SubmissionAccepted(id=submission_id, status=status, poll_after_ms=settings.poll_after_ms)


@router.get("/{submission_id}", response_model=SubmissionOut)
async def get_submission(
    submission_id: uuid.UUID,
    user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    lang: LangDep,
    wait_ms: Annotated[int, Query(ge=0, le=10_000)] = 0,
) -> SubmissionOut:
    # Long poll (speed, 2026-12-16): one request that returns within ~0.1 s of the end of grading,
    # instead of the browser asking again every second.
    user_id, is_admin = user.id, user.role == "admin"
    if wait_ms:
        await submissions.wait_until_done(session, submission_id, wait_ms / 1000)
    found = await submissions.get(session, submission_id, settings.poll_after_ms, lang)
    if found is None:
        raise not_found("Submission")
    owner_id, out = found
    if owner_id != user_id and not is_admin:
        raise not_found("Submission")  # do not reveal that the id exists
    return out


@router.get("", response_model=list[SubmissionListItem])
async def list_submissions(
    user: CurrentUser,
    session: SessionDep,
    lang: LangDep,
    problem_slug: str | None = None,
    mode: Literal["run", "submit"] | None = None,
    before: dt.datetime | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[SubmissionListItem]:
    return await submissions.list_for_user(
        session, user.id, slug=problem_slug, mode=mode, before=before, limit=limit, lang=lang
    )
