# apps/api/app/api/v1/problems.py
from __future__ import annotations

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Query

from app.api.deps import CurrentUser, SessionDep, SettingsDep
from app.core.errors import ApiError, not_found
from app.schemas.catalog import BookmarkOut, ProblemDetail, ProblemListItem, VisibleData
from app.services import catalog
from app.services.storage import ObjectNotFound, PublicStorage, get_public_storage, parse_csv

router = APIRouter(prefix="/problems", tags=["catalog"])


@router.get("", response_model=list[ProblemListItem])
async def list_problems(
    user: CurrentUser,
    session: SessionDep,
    topic: str | None = None,
    type: Literal["sql", "python", "excel"] | None = None,
    difficulty: Literal["easy", "medium", "hard"] | None = None,
    tag: str | None = None,
    q: Annotated[str | None, Query(max_length=100)] = None,
    status: Literal["todo", "attempted", "solved"] | None = None,
) -> list[ProblemListItem]:
    return await catalog.list_problems(
        session, user.id, topic=topic, type=type, difficulty=difficulty, tag=tag, q=q, status=status
    )


@router.get("/{slug}", response_model=ProblemDetail)
async def get_problem(slug: str, user: CurrentUser, session: SessionDep) -> ProblemDetail:
    problem = await catalog.get_problem(session, user.id, slug)
    if problem is None:
        raise not_found("Problem")
    return problem


@router.get("/{slug}/visible-data", response_model=VisibleData)
async def get_visible_data(
    slug: str,
    _user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    storage: Annotated[PublicStorage, Depends(get_public_storage)],
) -> VisibleData:
    """Sample tables + expected output of the visible test, read from the PUBLIC bucket only."""
    found = await catalog.get_visible_key(session, slug)
    if found is None:
        raise not_found("Problem")
    prefix, tables_schema = found
    limit = settings.visible_rows_limit
    try:
        tables = {name: parse_csv(await storage.read_text(f"{prefix}{name}.csv"), limit) for name in tables_schema}
        expected = parse_csv(await storage.read_text(f"{prefix}expected.csv"), limit)
    except ObjectNotFound as exc:
        # Catalog synced but artifacts not uploaded: an operator problem, not the learner's.
        raise ApiError(503, "data_unavailable", "Sample data is not available yet") from exc
    return VisibleData(tables=tables, expected=expected)


@router.put("/{slug}/bookmark", response_model=BookmarkOut)
async def add_bookmark(slug: str, user: CurrentUser, session: SessionDep) -> BookmarkOut:
    if await catalog.set_bookmark(session, user.id, slug, True) is None:
        raise not_found("Problem")
    return BookmarkOut(bookmarked=True)


@router.delete("/{slug}/bookmark", response_model=BookmarkOut)
async def remove_bookmark(slug: str, user: CurrentUser, session: SessionDep) -> BookmarkOut:
    if await catalog.set_bookmark(session, user.id, slug, False) is None:
        raise not_found("Problem")
    return BookmarkOut(bookmarked=False)
