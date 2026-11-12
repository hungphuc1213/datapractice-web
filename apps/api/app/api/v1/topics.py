# apps/api/app/api/v1/topics.py
from __future__ import annotations

from typing import Literal

from fastapi import APIRouter

from app.api.deps import CurrentUser, SessionDep
from app.core.errors import not_found
from app.schemas.catalog import TopicDetail, TopicListItem
from app.services import catalog

router = APIRouter(prefix="/topics", tags=["catalog"])


@router.get("", response_model=list[TopicListItem])
async def list_topics(user: CurrentUser, session: SessionDep) -> list[TopicListItem]:
    return await catalog.list_topics(session, user.id)


@router.get("/{slug}", response_model=TopicDetail)
async def get_topic(
    slug: str,
    user: CurrentUser,
    session: SessionDep,
    difficulty: Literal["easy", "medium", "hard"] | None = None,
    tag: str | None = None,
    status: Literal["todo", "attempted", "solved"] | None = None,
) -> TopicDetail:
    topic = await catalog.get_topic(session, user.id, slug, difficulty=difficulty, tag=tag, status=status)
    if topic is None:
        raise not_found("Topic")
    return topic
