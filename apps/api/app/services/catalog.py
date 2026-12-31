# apps/api/app/services/catalog.py
"""Catalog queries: topics, problem lists, problem detail, bookmarks.

Plain SQL (sqlalchemy.text) so every query can be read and run as-is in psql. Only published
topics/problems are visible. Nothing here ever touches `problem_tests` (architecture §8).
"""

from __future__ import annotations

import json
import re
import uuid
from collections.abc import Iterable
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.catalog import (
    CheckerPublic,
    FunctionPublic,
    PbiPublic,
    PbiVisualPublic,
    ProblemDetail,
    ProblemListItem,
    TestCaseInfo,
    TestCheck,
    TopicDetail,
    TopicListItem,
    TopicRef,
)
from app.services import timer

# Courses open to every learner (no Premium): Data Foundations is the free entry course.
FREE_COURSES = frozenset({"foundations"})
# Courses whose topics may have no problem (lesson + quizzes only): listed when they have a lesson.
LESSON_COURSES = ("foundations", "viz", "ct", "kpi", "story", "git", "pbi", "pbii", "ai", "sql", "sqli", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health")
# Domain knowledge courses mix sql, python and excel (the slug order would group the tools): easy exercises come first.
RANK = (
    "CASE WHEN {t}.course IN ('ecom', 'bank', 'scm', 'mkt', 'hr', 'mfg', 'saas', 'health')"
    " THEN array_position(ARRAY['easy', 'medium', 'hard'], {p}.difficulty) ELSE 0 END"
)

_LESSON_COURSES_SQL = ", ".join(f"'{c}'" for c in LESSON_COURSES)


def with_arg_order(checker_config: Any, tables_schema: Any) -> Any:
    """Restore `function.arg_order` on a checker_config read from JSONB (same rule as grader.spec.with_arg_order).

    JSONB re-sorts `function.args`; problems declare their tables in argument order and tables_schema is
    plain JSON, so the tables give the positional order back for rows synced before arg_order existed.
    """
    if not isinstance(checker_config, dict):
        return checker_config
    fn = checker_config.get("function")
    if not isinstance(fn, dict) or fn.get("arg_order") or not isinstance(fn.get("args"), dict):
        return checker_config
    args = fn["args"]
    tables = [t for t in tables_schema if t in args] if isinstance(tables_schema, dict) else []
    return {**checker_config, "function": {**fn, "arg_order": tables + [a for a in args if a not in tables]}}


def _function_public(fn: Any) -> FunctionPublic | None:
    """Whitelist of checker.function: entry name + argument kinds (never harness / catch / constructs).

    Arguments follow `arg_order` (positional order); `args` alone comes from JSONB, whose key order is not
    the declared one. Call it on a checker_config passed through with_arg_order.
    """
    if not isinstance(fn, dict) or not fn.get("entry"):
        return None
    args = fn.get("args") or {}
    order = [a for a in (fn.get("arg_order") or []) if a in args] or list(args)
    return FunctionPublic(entry=str(fn["entry"]), args={str(k): str(args[k]) for k in order})


def _pbi_public(spec: Any) -> PbiPublic | None:
    """checker.pbi of a Power BI problem: DAX (model + visual to build) or Power Query. No expected output."""
    if not isinstance(spec, dict) or spec.get("mode") not in ("dax", "pq"):
        return None
    visual = spec.get("visual") if isinstance(spec.get("visual"), dict) else None
    return PbiPublic(
        mode=spec["mode"],
        relationships=[str(r) for r in spec.get("relationships") or []],
        date_table=spec.get("date_table"),
        visual=PbiVisualPublic(
            rows=[str(r) for r in visual.get("rows") or []],
            values=[str(v) for v in visual.get("values") or []],
            filters={str(k): list(v) for k, v in (visual.get("filters") or {}).items()},
        )
        if visual
        else None,
    )


def loc(en: str, vi: str) -> str:
    """SQL expression: the Vietnamese column when :lang = 'vi' and it is filled in, else English."""
    return f"(CASE WHEN CAST(:lang AS text) = 'vi' AND {vi} <> '' THEN {vi} ELSE {en} END)"


LIST_TOPICS_SQL = text(
    f"""
    SELECT t.slug, {loc("t.title", "t.title_vi")} AS title, {loc("t.description", "t.description_vi")} AS description,
           t.course,
           COUNT(p.id) AS problem_count,
           COUNT(upp.problem_id) FILTER (WHERE upp.status = 'solved') AS solved_count,
           (t.lesson_md <> '') AS has_lesson,
           EXISTS (SELECT 1 FROM lesson_progress lp WHERE lp.topic_id = t.id AND lp.user_id = :user_id) AS lesson_learned,
           (SELECT count(*) FROM quizzes q WHERE q.topic_id = t.id AND q.is_published) AS quiz_count
    FROM topics t
    LEFT JOIN problems p ON p.topic_id = t.id AND p.is_published
    LEFT JOIN user_problem_progress upp ON upp.problem_id = p.id AND upp.user_id = :user_id
    WHERE t.is_published AND (CAST(:course AS text) IS NULL OR t.course = CAST(:course AS text))
    GROUP BY t.id
    -- topics need >= 1 published problem; topics of LESSON_COURSES may instead have only a lesson
    HAVING COUNT(p.id) > 0 OR (t.course IN ({_LESSON_COURSES_SQL}) AND t.lesson_md <> '')
    ORDER BY t.ord, t.slug
    """
)

GET_TOPIC_SQL = text(
    f"""
    SELECT t.id, t.slug, t.course, {loc("t.title", "t.title_vi")} AS title,
           {loc("t.description", "t.description_vi")} AS description
    FROM topics t WHERE t.slug = :slug AND t.is_published
    """
)

LIST_PROBLEMS_SQL = text(
    f"""
    SELECT p.slug, {loc("p.title", "p.title_vi")} AS title, p.type, p.difficulty, t.slug AS topic_slug, p.tags,
           upp.status, upp.best_score, (b.user_id IS NOT NULL) AS bookmarked
    FROM problems p
    JOIN topics t ON t.id = p.topic_id AND t.is_published
    LEFT JOIN user_problem_progress upp ON upp.problem_id = p.id AND upp.user_id = :user_id
    LEFT JOIN bookmarks b ON b.problem_id = p.id AND b.user_id = :user_id
    WHERE p.is_published
      AND (CAST(:topic AS text) IS NULL OR t.slug = CAST(:topic AS text))
      AND (CAST(:course AS text) IS NULL OR t.course = CAST(:course AS text))
      AND (CAST(:type AS text) IS NULL OR p.type = CAST(:type AS text))
      AND (CAST(:difficulty AS text) IS NULL OR p.difficulty = CAST(:difficulty AS text))
      AND (CAST(:tag AS text) IS NULL OR CAST(:tag AS text) = ANY (p.tags))
      AND (CAST(:q AS text) IS NULL
           OR p.title ILIKE '%' || CAST(:q AS text) || '%'
           OR p.title_vi ILIKE '%' || CAST(:q AS text) || '%'
           OR p.slug ILIKE '%' || CAST(:q AS text) || '%')
    ORDER BY t.ord, t.slug, {RANK.format(t='t', p='p')}, p.slug
    """
)

ACCEPTED_CODE_SQL = text(
    """
    SELECT code, COALESCE(finished_at, created_at) AS accepted_at
    FROM submissions
    WHERE user_id = :user_id AND problem_id = :problem_id AND mode = 'submit' AND verdict = 'AC'
    ORDER BY COALESCE(finished_at, created_at) DESC
    LIMIT 1
    """
)

GET_PROBLEM_SQL = text(
    f"""
    SELECT p.id, p.slug, p.version, {loc("p.title", "p.title_vi")} AS title, p.type, p.difficulty, p.tags,
           {loc("p.statement_md", "p.statement_md_vi")} AS statement_md, p.starter,
           p.tables_schema, p.timeout_s, p.checker_config, p.topic_id, p.tests_info,
           t.slug AS topic_slug, {loc("t.title", "t.title_vi")} AS topic_title, t.course,
           upp.status, upp.best_score, (b.user_id IS NOT NULL) AS bookmarked,
           (sr.user_id IS NOT NULL) AS solution_revealed
    FROM problems p
    JOIN topics t ON t.id = p.topic_id AND t.is_published
    LEFT JOIN user_problem_progress upp ON upp.problem_id = p.id AND upp.user_id = :user_id
    LEFT JOIN bookmarks b ON b.problem_id = p.id AND b.user_id = :user_id
    LEFT JOIN solution_reveals sr ON sr.problem_id = p.id AND sr.user_id = :user_id
    WHERE p.slug = :slug AND p.is_published
    """
)

NEIGHBORS_SQL = text(  # same order as LIST_PROBLEMS_SQL
    f"""
    SELECT prev_slug, next_slug FROM (
      SELECT p.slug, LAG(p.slug) OVER w AS prev_slug, LEAD(p.slug) OVER w AS next_slug
      FROM problems p JOIN topics t ON t.id = p.topic_id
      WHERE p.topic_id = :topic_id AND p.is_published
      WINDOW w AS (ORDER BY {RANK.format(t="t", p="p")}, p.slug)
    ) n WHERE slug = :slug
    """
)

VISIBLE_KEY_SQL = text(
    """
    SELECT p.id, p.visible_data_key, p.tables_schema, t.slug AS topic_slug, p.tests_info
    FROM problems p JOIN topics t ON t.id = p.topic_id AND t.is_published
    WHERE p.slug = :slug AND p.is_published
    """
)

PUBLISHED_PROBLEM_ID_SQL = text(
    """
    SELECT p.id FROM problems p JOIN topics t ON t.id = p.topic_id AND t.is_published
    WHERE p.slug = :slug AND p.is_published
    """
)

ADD_BOOKMARK_SQL = text(
    "INSERT INTO bookmarks (user_id, problem_id) VALUES (:user_id, :problem_id) ON CONFLICT DO NOTHING"
)
REMOVE_BOOKMARK_SQL = text("DELETE FROM bookmarks WHERE user_id = :user_id AND problem_id = :problem_id")


def _json(value: Any) -> Any:
    """jsonb arrives as a dict with SQLAlchemy's asyncpg codec; accept a JSON string too."""
    return json.loads(value) if isinstance(value, str) else value


def _status(value: str | None) -> str:
    return value if value in ("attempted", "solved") else "todo"


def _problem_item(row: Any) -> ProblemListItem:
    return ProblemListItem(
        slug=row.slug,
        title=row.title,
        type=row.type,
        difficulty=row.difficulty,
        topic_slug=row.topic_slug,
        tags=list(row.tags or []),
        status=_status(row.status),  # type: ignore[arg-type]
        best_score=row.best_score,
        bookmarked=bool(row.bookmarked),
    )


async def list_topics(
    session: AsyncSession,
    user_id: uuid.UUID | None,
    free_topics: Iterable[str] = (),
    *,
    lang: str = "en",
    course: str | None = None,
) -> list[TopicListItem]:
    free = set(free_topics)
    rows = (await session.execute(LIST_TOPICS_SQL, {"user_id": user_id, "lang": lang, "course": course})).all()
    return [
        TopicListItem(
            slug=r.slug,
            title=r.title,
            description=r.description,
            course=r.course,
            problem_count=r.problem_count,
            solved_count=r.solved_count,
            access="free" if r.slug in free or r.course in FREE_COURSES else "premium",
            has_lesson=r.has_lesson,
            lesson_learned=r.lesson_learned,
            quiz_count=r.quiz_count,
        )
        for r in rows
    ]


async def list_problems(
    session: AsyncSession,
    user_id: uuid.UUID | None,
    *,
    free_topics: Iterable[str] = (),
    topic: str | None = None,
    type: str | None = None,
    difficulty: str | None = None,
    tag: str | None = None,
    q: str | None = None,
    status: str | None = None,
    course: str | None = None,
    lang: str = "en",
) -> list[ProblemListItem]:
    params = {
        "user_id": user_id,
        "topic": topic,
        "type": type,
        "difficulty": difficulty,
        "tag": tag,
        "q": q or None,
        "course": course,
        "lang": lang,
    }
    items = [_problem_item(r) for r in (await session.execute(LIST_PROBLEMS_SQL, params)).all()]
    free = set(free_topics)
    for item in items:
        item.access = "free" if item.topic_slug in free else "premium"
    if status:
        items = [i for i in items if i.status == status]
    return items


async def get_topic(
    session: AsyncSession,
    user_id: uuid.UUID | None,
    slug: str,
    *,
    difficulty: str | None,
    tag: str | None,
    status: str | None,
    free_topics: Iterable[str] = (),
    lang: str = "en",
) -> TopicDetail | None:
    topic = (await session.execute(GET_TOPIC_SQL, {"slug": slug, "lang": lang})).first()
    if topic is None:
        return None
    problems = await list_problems(
        session,
        user_id,
        free_topics=free_topics,
        topic=slug,
        difficulty=difficulty,
        tag=tag,
        status=status,
        lang=lang,
    )
    return TopicDetail(
        slug=topic.slug, title=topic.title, description=topic.description, course=topic.course, problems=problems
    )


def test_cases(raw: Any, lang: str = "en") -> dict[str, TestCaseInfo]:
    """problems.tests_info -> {internal test id: learner view (number + localized bug notes it catches)}.

    The internal test id is only used to match submission results; it is never serialized.
    """
    items = _json(raw) or []
    out: dict[str, TestCaseInfo] = {}
    for i, item in enumerate(items, start=1):
        checks = []
        for c in item.get("checks") or []:
            kind = c.get("kind")
            text_ = (c.get("vi") if lang == "vi" else None) or c.get("en") or ""
            if kind in ("rule", "trap") and text_:
                checks.append(TestCheck(kind=kind, text=str(text_)))
        out[str(item.get("test_id", ""))] = TestCaseInfo(number=i, hidden=bool(item.get("hidden")), checks=checks)
    return out


async def get_problem(session: AsyncSession, user_id: uuid.UUID, slug: str, lang: str = "en") -> ProblemDetail | None:
    row = (await session.execute(GET_PROBLEM_SQL, {"user_id": user_id, "slug": slug, "lang": lang})).first()
    if row is None:
        return None
    nb = (await session.execute(NEIGHBORS_SQL, {"topic_id": row.topic_id, "slug": row.slug})).one()
    accepted = (await session.execute(ACCEPTED_CODE_SQL, {"user_id": user_id, "problem_id": row.id})).first()
    checker = with_arg_order(_json(row.checker_config) or {}, _json(row.tables_schema))
    return ProblemDetail(
        slug=row.slug,
        version=row.version,
        title=row.title,
        type=row.type,
        difficulty=row.difficulty,
        topic=TopicRef(slug=row.topic_slug, title=row.topic_title, course=row.course),
        tags=list(row.tags or []),
        statement_md=row.statement_md,
        starter=row.starter,
        tables_schema=_json(row.tables_schema) or {},
        timeout_s=row.timeout_s,
        # Whitelist: only these checker fields are public (pbi: the form, never the answers).
        checker_public=CheckerPublic(
            order_matters=bool(checker.get("order_matters", False)),
            check_column_names=bool(checker.get("check_column_names", True)),
            function=_function_public(checker.get("function")),
            pbi=_pbi_public(checker.get("pbi")),
        ),
        status=_status(row.status),  # type: ignore[arg-type]
        best_score=row.best_score,
        bookmarked=bool(row.bookmarked),
        solution_revealed=bool(row.solution_revealed),
        prev_slug=nb.prev_slug,
        next_slug=nb.next_slug,
        accepted_code=accepted.code if accepted else None,
        accepted_at=accepted.accepted_at if accepted else None,
        test_cases=list(test_cases(row.tests_info, lang).values()),
        timer=None if user_id is None else await timer.get_timer(session, user_id, row.id),
    )


async def problem_id(session: AsyncSession, slug: str) -> int | None:
    value = (
        await session.execute(text("SELECT id FROM problems WHERE slug = :slug AND is_published"), {"slug": slug})
    ).scalar()
    return None if value is None else int(value)


async def get_visible_key(session: AsyncSession, slug: str) -> tuple[str, dict[str, Any], str] | None:
    row = (await session.execute(VISIBLE_KEY_SQL, {"slug": slug})).first()
    return None if row is None else (row.visible_data_key, _json(row.tables_schema) or {}, row.topic_slug)


def public_samples(visible_key: str, raw_tests_info: Any) -> list[tuple[int, str]]:
    """[(test case number, PUBLIC bucket prefix)] of the public tests after Test 1 (decision 2026-11-18).

    sync_problems writes them next to the visible test: <version>/samples/<test_id>/. Hidden tests are
    never listed, so their data can never be read through this path.
    """
    base = visible_key[: -len("visible/")] if visible_key.endswith("visible/") else None
    if base is None:
        return []
    out = []
    for number, item in enumerate(_json(raw_tests_info) or [], start=1):
        test_id = str(item.get("test_id", ""))
        if number == 1 or item.get("hidden", True) or not re.fullmatch(r"[a-z0-9_]+", test_id):
            continue
        out.append((number, f"{base}samples/{test_id}/"))
    return out


async def get_samples_info(session: AsyncSession, slug: str) -> list[tuple[int, str]]:
    row = (await session.execute(VISIBLE_KEY_SQL, {"slug": slug})).first()
    return [] if row is None else public_samples(row.visible_data_key, row.tests_info)


async def set_bookmark(session: AsyncSession, user_id: uuid.UUID, slug: str, on: bool) -> bool | None:
    """Returns the new state, or None when the problem does not exist / is unpublished."""
    problem_id = (await session.execute(PUBLISHED_PROBLEM_ID_SQL, {"slug": slug})).scalar_one_or_none()
    if problem_id is None:
        return None
    params = {"user_id": user_id, "problem_id": problem_id}
    await session.execute(ADD_BOOKMARK_SQL if on else REMOVE_BOOKMARK_SQL, params)
    await session.commit()
    return on


RECORD_REVEAL_SQL = text(
    """
    INSERT INTO solution_reveals (user_id, problem_id)
    SELECT CAST(:user_id AS uuid), p.id FROM problems p  -- typed: an untyped param in a SELECT list is text
    WHERE p.slug = :slug
      AND NOT EXISTS (SELECT 1 FROM user_problem_progress g
                      WHERE g.user_id = CAST(:user_id AS uuid) AND g.problem_id = p.id AND g.status = 'solved')
    ON CONFLICT DO NOTHING
    """
)


async def record_reveal(session: AsyncSession, user_id: uuid.UUID, slug: str) -> None:
    """The learner opened the official solution: if the problem is not solved yet, its points are cut later."""
    await session.execute(RECORD_REVEAL_SQL, {"user_id": user_id, "slug": slug})
    await session.commit()


EDITORIAL_SQL = text(
    f"""
    SELECT {loc("p.editorial_md", "p.editorial_md_vi")} AS editorial_md, t.slug AS topic_slug
    FROM problems p JOIN topics t ON t.id = p.topic_id AND t.is_published
    WHERE p.slug = :slug AND p.is_published
    """
)


async def get_editorial(session: AsyncSession, slug: str, lang: str = "en") -> tuple[str, str] | None:
    """(editorial markdown, topic slug) of a published problem."""
    row = (await session.execute(EDITORIAL_SQL, {"slug": slug, "lang": lang})).first()
    return None if row is None else (row.editorial_md, row.topic_slug)
