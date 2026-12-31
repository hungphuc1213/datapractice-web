# apps/api/app/api/v1/topics.py
from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Response

from app.api.deps import LangDep, OptionalUser, SessionDep, SettingsDep
from app.core.errors import not_found
from app.schemas.catalog import TopicDetail, TopicListItem
from app.services import catalog

router = APIRouter(prefix="/topics", tags=["catalog"])


@router.get("", response_model=list[TopicListItem])
async def list_topics(
    user: OptionalUser,
    session: SessionDep,
    settings: SettingsDep,
    lang: LangDep,
    course: Literal["sql", "sqli", "python", "excel", "foundations", "stats", "viz", "ct", "pyb", "pyi", "kpi", "story", "git", "pbi", "pbii", "ai", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"] | None = None,
) -> list[TopicListItem]:
    """Guests can browse the catalog (no progress). `course` filters one course; titles follow `lang`."""
    return await catalog.list_topics(session, user.id if user else None, settings.free_topics, lang=lang, course=course)


@router.get("/{slug}", response_model=TopicDetail)
async def get_topic(
    slug: str,
    user: OptionalUser,
    session: SessionDep,
    settings: SettingsDep,
    lang: LangDep,
    response: Response,
    difficulty: Literal["easy", "medium", "hard"] | None = None,
    tag: str | None = None,
    status: Literal["todo", "attempted", "solved"] | None = None,
) -> TopicDetail:
    # Per-viewer progress: never cached by a shared cache / CDN (audit A1). Problem bodies are not in this
    # response; they stay behind require_access on /api/problems/{slug}.
    response.headers["Cache-Control"] = "private, no-store"
    topic = await catalog.get_topic(
        session,
        user.id if user else None,
        slug,
        difficulty=difficulty,
        tag=tag,
        status=status,
        free_topics=settings.free_topics,
        lang=lang,
    )
    if topic is None:
        raise not_found("Topic")
    return topic
