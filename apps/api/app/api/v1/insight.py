# apps/api/app/api/v1/insight.py
"""GET|POST /api/problems/{slug}/insight: answer the problem's business question in words.

Unlocked after the learner solves the problem. AI feedback (Claude) when ANTHROPIC_API_KEY is set;
otherwise the insight is saved and the learner uses the self-check rubric.
"""

from __future__ import annotations

import datetime as dt
import json
import logging
from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import CurrentUser, LangDep, SessionDep, SettingsDep
from app.core.errors import ApiError, not_found
from app.schemas.insight import InsightFeedback, InsightIn, InsightOut, MyInsight
from app.services import insight, insight_ai
from app.services.access import require_access
from app.services.storage import ObjectNotFound, PublicStorage, get_public_storage, parse_csv

log = logging.getLogger(__name__)
router = APIRouter(prefix="/problems", tags=["insight"])


def _mine(row: object | None) -> MyInsight | None:
    if row is None:
        return None
    fb = row.feedback  # type: ignore[attr-defined]
    if isinstance(fb, str):
        fb = json.loads(fb)
    return MyInsight(
        body=row.body,  # type: ignore[attr-defined]
        score=row.score,  # type: ignore[attr-defined]
        feedback=InsightFeedback.model_validate(fb) if fb else None,
        updated_at=row.updated_at,  # type: ignore[attr-defined]
        graded_at=row.graded_at,  # type: ignore[attr-defined]
    )


def _question(prob: object, lang: str) -> str:
    vi = getattr(prob, "insight_question_vi", "") or ""
    return vi if lang == "vi" and vi else prob.insight_question  # type: ignore[attr-defined]


@router.get("/{slug}/insight", response_model=InsightOut)
async def get_insight(
    slug: str, user: CurrentUser, session: SessionDep, settings: SettingsDep, lang: LangDep
) -> InsightOut:
    prob = await insight.problem(session, user.id, slug)
    if prob is None:
        raise not_found("Problem")
    require_access(user, prob.topic_slug, settings)
    if not prob.insight_question:
        raise ApiError(404, "insight_missing", "This problem has no insight question yet")
    return InsightOut(
        problem_slug=slug,
        question=_question(prob, lang),
        ai_enabled=insight_ai.enabled(settings),
        unlocked=bool(prob.solved),
        rubric=insight_ai.rubric(lang),
        mine=_mine(await insight.mine(session, user.id, prob.id)),
    )


@router.post("/{slug}/insight", response_model=InsightOut)
async def submit_insight(
    slug: str,
    body: InsightIn,
    user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    lang: LangDep,
    storage: Annotated[PublicStorage, Depends(get_public_storage)],
) -> InsightOut:
    prob = await insight.problem(session, user.id, slug)
    if prob is None:
        raise not_found("Problem")
    require_access(user, prob.topic_slug, settings)
    if not prob.insight_question:
        raise ApiError(404, "insight_missing", "This problem has no insight question yet")
    if not prob.solved:
        raise ApiError(403, "solve_first", "Solve the problem first, then write your insight")
    text = " ".join(body.body.split())
    if len(text) < 20:
        raise ApiError(422, "insight_too_short", "Write at least one full sentence")

    feedback_json: str | None = None
    score: int | None = None
    if insight_ai.enabled(settings):
        previous = await insight.mine(session, user.id, prob.id)
        now = dt.datetime.now(dt.UTC)
        if previous and previous.graded_at and (now - previous.graded_at).total_seconds() < settings.insight_cooldown_s:
            raise ApiError(429, "insight_cooldown", "Please wait a few seconds before asking for feedback again")
        if await insight.graded_today(session, user.id) >= settings.insight_daily_limit:
            raise ApiError(429, "insight_daily_limit", "Daily feedback limit reached. Try again tomorrow")
        try:
            expected = parse_csv(await storage.read_text(f"{prob.visible_data_key}expected.csv"), 200)
        except ObjectNotFound as exc:
            raise ApiError(503, "data_unavailable", "Sample data is not available yet") from exc
        message = insight_ai.build_user_message(
            prob.title, prob.insight_question, expected.columns, expected.rows, text, lang
        )
        try:
            fb = await insight_ai.grade(settings, message)
        except insight_ai.InsightAIError as exc:
            log.warning("insight grading failed for %s: %s", slug, exc)
            raise ApiError(
                503, "insight_ai_unavailable", "AI feedback is unavailable right now. Try again later"
            ) from exc
        feedback_json = fb.model_dump_json()
        score = insight_ai.score_of(fb)

    await insight.save(session, user.id, prob.id, text, score, feedback_json)
    return await get_insight(slug, user, session, settings, lang)
