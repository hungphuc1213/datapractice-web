# apps/api/app/api/v1/tutor.py
"""GET|POST /api/problems/{slug}/tutor: ask the AI tutor about one problem (hints only).

Signed-in learners with access to the problem. Quota per Vietnam calendar day: Free tutor_daily_free,
Premium / admin tutor_daily_premium questions. Disabled (enabled=false, POST 503) without the provider key (GEMINI_API_KEY by default)
and always for the Power BI and AI for Data Analyst courses, which must run without any paid AI service (owner decision 2026-12-23).
"""

from __future__ import annotations

import logging

from fastapi import APIRouter

from app.api.deps import CurrentUser, LangDep, SessionDep, SettingsDep
from app.core.errors import ApiError, not_found
from app.schemas.tutor import TutorIn, TutorMessage, TutorOut, TutorReply
from app.services import tutor
from app.services.access import has_premium, require_access

log = logging.getLogger(__name__)
router = APIRouter(prefix="/problems", tags=["tutor"])


def _enabled(topic_slug: str, settings: SettingsDep) -> bool:
    return not topic_slug.startswith(("pbi-", "pbii-", "ai-", "ecm-", "bnk-", "scm-", "mkt-", "hrm-", "mfg-", "sas-", "hlc-")) and tutor.enabled(settings)


def _msg(row: object) -> TutorMessage:
    return TutorMessage(role=row.role, body=row.body, created_at=row.created_at)  # type: ignore[attr-defined]


@router.get("/{slug}/tutor", response_model=TutorOut)
async def get_tutor(slug: str, user: CurrentUser, session: SessionDep, settings: SettingsDep) -> TutorOut:
    prob = await tutor.problem(session, slug)
    if prob is None:
        raise not_found("Problem")
    require_access(user, prob.topic_slug, settings)
    limit = tutor.daily_limit(settings, has_premium(user))
    used = await tutor.asked_today(session, user.id)
    return TutorOut(
        enabled=_enabled(prob.topic_slug, settings),
        limit=limit,
        remaining=max(limit - used, 0),
        messages=[_msg(r) for r in await tutor.history(session, user.id, prob.id)],
    )


@router.post("/{slug}/tutor", response_model=TutorReply)
async def ask_tutor(
    slug: str, body: TutorIn, user: CurrentUser, session: SessionDep, settings: SettingsDep, lang: LangDep
) -> TutorReply:
    prob = await tutor.problem(session, slug)
    if prob is None:
        raise not_found("Problem")
    require_access(user, prob.topic_slug, settings)
    if not _enabled(prob.topic_slug, settings):
        raise ApiError(503, "tutor_disabled", "The AI tutor is not available yet")
    question = body.message.strip()
    if not question:
        raise ApiError(422, "tutor_empty", "Write a question first")
    limit = tutor.daily_limit(settings, has_premium(user))
    used = await tutor.asked_today(session, user.id)
    if used >= limit:
        raise ApiError(429, "tutor_daily_limit", "Daily AI tutor limit reached. Try again tomorrow")

    past = await tutor.history(session, user.id, prob.id)
    context = tutor.build_context(prob, await tutor.last_submission(session, user.id, prob.id), body.code, lang)
    messages = tutor.build_messages(context, past, question, settings.tutor_max_history)
    try:
        answer = await tutor.ask(settings, messages)
    except tutor.TutorAIBusy as exc:
        log.warning("AI tutor rate limited for %s: %s", slug, exc)
        raise ApiError(429, "tutor_busy", "The AI tutor is busy right now. Try again in a minute") from exc
    except tutor.TutorAIError as exc:
        log.warning("AI tutor failed for %s: %s", slug, exc)
        raise ApiError(503, "tutor_unavailable", "The AI tutor is unavailable right now. Try again later") from exc

    await tutor.save(session, user.id, prob.id, "user", question)
    reply = await tutor.save(session, user.id, prob.id, "assistant", answer)
    return TutorReply(reply=_msg(reply), limit=limit, remaining=max(limit - used - 1, 0))
