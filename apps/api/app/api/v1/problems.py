# apps/api/app/api/v1/problems.py
from __future__ import annotations

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Query

from app.api.deps import CurrentUser, LangDep, OptionalUser, SessionDep, SettingsDep
from app.core.errors import ApiError, not_found
from app.schemas.account import EditorialOut
from app.schemas.catalog import BookmarkOut, ProblemDetail, ProblemListItem, SampleTest, TimerBeat, TimerOut, VisibleData
from app.services import catalog, timer
from app.services.access import require_access, require_view_access
from app.services.storage import ObjectNotFound, PublicStorage, get_public_storage, parse_csv

router = APIRouter(prefix="/problems", tags=["catalog"])


@router.get("", response_model=list[ProblemListItem])
async def list_problems(
    user: OptionalUser,
    session: SessionDep,
    settings: SettingsDep,
    lang: LangDep,
    topic: str | None = None,
    course: Literal["sql", "sqli", "python", "excel", "foundations", "stats", "viz", "ct", "pyb", "pyi", "kpi", "story", "git", "pbi", "pbii", "ai", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"] | None = None,
    type: Literal["sql", "python", "excel", "git", "pbi"] | None = None,
    difficulty: Literal["easy", "medium", "hard"] | None = None,
    tag: str | None = None,
    q: Annotated[str | None, Query(max_length=100)] = None,
    status: Literal["todo", "attempted", "solved"] | None = None,
) -> list[ProblemListItem]:
    return await catalog.list_problems(
        session,
        user.id if user else None,
        free_topics=settings.free_topics,
        topic=topic,
        type=type,
        difficulty=difficulty,
        tag=tag,
        q=q,
        status=status,
        course=course,
        lang=lang,
    )


@router.get("/{slug}", response_model=ProblemDetail)
async def get_problem(
    slug: str, user: OptionalUser, session: SessionDep, settings: SettingsDep, lang: LangDep
) -> ProblemDetail:
    """Free topics: guests too (read-only; Run / Submit need an account). Premium topics: 401 guest / 403 Free."""
    problem = await catalog.get_problem(session, user.id if user else None, slug, lang)
    if problem is None:
        raise not_found("Problem")
    require_view_access(user, problem.topic.slug, settings)
    return problem


@router.get("/{slug}/visible-data", response_model=VisibleData)
async def get_visible_data(
    slug: str,
    user: OptionalUser,
    session: SessionDep,
    settings: SettingsDep,
    storage: Annotated[PublicStorage, Depends(get_public_storage)],
) -> VisibleData:
    """Tables + expected output of the public tests (Test 1, then the samples), PUBLIC bucket only."""
    found = await catalog.get_visible_key(session, slug)
    if found is None:
        raise not_found("Problem")
    prefix, tables_schema, topic_slug = found
    require_view_access(user, topic_slug, settings)  # public tests only: same data as the statement shows
    limit = settings.visible_rows_limit
    try:
        tables = {name: parse_csv(await storage.read_text(f"{prefix}{name}.csv"), limit) for name in tables_schema}
        expected = parse_csv(await storage.read_text(f"{prefix}expected.csv"), limit)
        samples = []
        for number, sprefix in await catalog.get_samples_info(session, slug):
            samples.append(
                SampleTest(
                    number=number,
                    tables={n: parse_csv(await storage.read_text(f"{sprefix}{n}.csv"), limit) for n in tables_schema},
                    expected=parse_csv(await storage.read_text(f"{sprefix}expected.csv"), limit),
                )
            )
    except ObjectNotFound as exc:
        # Catalog synced but artifacts not uploaded: an operator problem, not the learner's.
        raise ApiError(503, "data_unavailable", "Sample data is not available yet") from exc
    return VisibleData(tables=tables, expected=expected, samples=samples)


@router.get("/{slug}/editorial", response_model=EditorialOut)
async def get_editorial(
    slug: str, user: CurrentUser, session: SessionDep, settings: SettingsDep, lang: LangDep
) -> EditorialOut:
    """Step-by-step explanation + reference query written for learners (problems/<topic>/<slug>/editorial.md).

    Same access rules as the problem itself. The grading solution file never leaves the sync job.
    Opening it before solving the problem lowers the points it is worth in the rankings (REVEAL_PENALTY_PCT).
    """
    found = await catalog.get_editorial(session, slug, lang)
    if found is None:
        raise not_found("Problem")
    editorial_md, topic_slug = found
    require_access(user, topic_slug, settings)
    if not editorial_md.strip():
        raise ApiError(404, "editorial_missing", "The explanation for this problem is not published yet")
    await catalog.record_reveal(session, user.id, slug)  # unsolved -> fewer ranking points for this problem
    return EditorialOut(problem_slug=slug, editorial_md=editorial_md)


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


@router.post("/{slug}/timer", response_model=TimerOut)
async def timer_beat(slug: str, body: TimerBeat, user: CurrentUser, session: SessionDep) -> TimerOut:
    """Heartbeat of the solve timer: add the visible time since the previous beat (capped server-side).

    Ignored once the problem has been Accepted (the timer is frozen). `elapsed_ms = 0` just reads it.
    """
    problem_id = await catalog.problem_id(session, slug)
    if problem_id is None:
        raise not_found("Problem")
    if body.elapsed_ms == 0:
        return await timer.get_timer(session, user.id, problem_id)
    return await timer.beat(session, user.id, problem_id, body.elapsed_ms)
