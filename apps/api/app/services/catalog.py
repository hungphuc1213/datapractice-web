# apps/api/app/services/catalog.py
"""Catalog queries: topics, problem lists, problem detail, bookmarks.

Plain SQL (sqlalchemy.text) so every query can be read and run as-is in psql. Only published
topics/problems are visible. Nothing here ever touches `problem_tests` (architecture §8).
"""

from __future__ import annotations

import json
import uuid
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.catalog import (
    CheckerPublic,
    ProblemDetail,
    ProblemListItem,
    TopicDetail,
    TopicListItem,
    TopicRef,
)

LIST_TOPICS_SQL = text(
    """
    SELECT t.slug, t.title, t.description,
           COUNT(p.id) AS problem_count,
           COUNT(upp.problem_id) FILTER (WHERE upp.status = 'solved') AS solved_count
    FROM topics t
    JOIN problems p ON p.topic_id = t.id AND p.is_published
    LEFT JOIN user_problem_progress upp ON upp.problem_id = p.id AND upp.user_id = :user_id
    WHERE t.is_published
    GROUP BY t.id
    ORDER BY t.ord, t.slug
    """
)

GET_TOPIC_SQL = text(
    "SELECT id, slug, title, description FROM topics WHERE slug = :slug AND is_published"
)

LIST_PROBLEMS_SQL = text(
    """
    SELECT p.slug, p.title, p.type, p.difficulty, t.slug AS topic_slug, p.tags,
           upp.status, upp.best_score, (b.user_id IS NOT NULL) AS bookmarked
    FROM problems p
    JOIN topics t ON t.id = p.topic_id AND t.is_published
    LEFT JOIN user_problem_progress upp ON upp.problem_id = p.id AND upp.user_id = :user_id
    LEFT JOIN bookmarks b ON b.problem_id = p.id AND b.user_id = :user_id
    WHERE p.is_published
      AND (CAST(:topic AS text) IS NULL OR t.slug = CAST(:topic AS text))
      AND (CAST(:type AS text) IS NULL OR p.type = CAST(:type AS text))
      AND (CAST(:difficulty AS text) IS NULL OR p.difficulty = CAST(:difficulty AS text))
      AND (CAST(:tag AS text) IS NULL OR CAST(:tag AS text) = ANY (p.tags))
      AND (CAST(:q AS text) IS NULL
           OR p.title ILIKE '%' || CAST(:q AS text) || '%'
           OR p.slug ILIKE '%' || CAST(:q AS text) || '%')
    ORDER BY t.ord, t.slug, p.slug
    """
)

GET_PROBLEM_SQL = text(
    """
    SELECT p.id, p.slug, p.version, p.title, p.type, p.difficulty, p.tags, p.statement_md, p.starter,
           p.tables_schema, p.timeout_s, p.checker_config, p.topic_id,
           t.slug AS topic_slug, t.title AS topic_title,
           upp.status, upp.best_score, (b.user_id IS NOT NULL) AS bookmarked
    FROM problems p
    JOIN topics t ON t.id = p.topic_id AND t.is_published
    LEFT JOIN user_problem_progress upp ON upp.problem_id = p.id AND upp.user_id = :user_id
    LEFT JOIN bookmarks b ON b.problem_id = p.id AND b.user_id = :user_id
    WHERE p.slug = :slug AND p.is_published
    """
)

NEIGHBORS_SQL = text(
    """
    SELECT
      (SELECT slug FROM problems
        WHERE topic_id = :topic_id AND is_published AND slug < :slug ORDER BY slug DESC LIMIT 1) AS prev_slug,
      (SELECT slug FROM problems
        WHERE topic_id = :topic_id AND is_published AND slug > :slug ORDER BY slug ASC LIMIT 1) AS next_slug
    """
)

VISIBLE_KEY_SQL = text(
    """
    SELECT p.id, p.visible_data_key, p.tables_schema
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


async def list_topics(session: AsyncSession, user_id: uuid.UUID) -> list[TopicListItem]:
    rows = (await session.execute(LIST_TOPICS_SQL, {"user_id": user_id})).all()
    return [
        TopicListItem(
            slug=r.slug,
            title=r.title,
            description=r.description,
            problem_count=r.problem_count,
            solved_count=r.solved_count,
        )
        for r in rows
    ]


async def list_problems(
    session: AsyncSession,
    user_id: uuid.UUID,
    *,
    topic: str | None = None,
    type: str | None = None,
    difficulty: str | None = None,
    tag: str | None = None,
    q: str | None = None,
    status: str | None = None,
) -> list[ProblemListItem]:
    params = {"user_id": user_id, "topic": topic, "type": type, "difficulty": difficulty, "tag": tag, "q": q or None}
    items = [_problem_item(r) for r in (await session.execute(LIST_PROBLEMS_SQL, params)).all()]
    if status:
        items = [i for i in items if i.status == status]
    return items


async def get_topic(
    session: AsyncSession, user_id: uuid.UUID, slug: str, *, difficulty: str | None, tag: str | None, status: str | None
) -> TopicDetail | None:
    topic = (await session.execute(GET_TOPIC_SQL, {"slug": slug})).first()
    if topic is None:
        return None
    problems = await list_problems(session, user_id, topic=slug, difficulty=difficulty, tag=tag, status=status)
    return TopicDetail(slug=topic.slug, title=topic.title, description=topic.description, problems=problems)


async def get_problem(session: AsyncSession, user_id: uuid.UUID, slug: str) -> ProblemDetail | None:
    row = (await session.execute(GET_PROBLEM_SQL, {"user_id": user_id, "slug": slug})).first()
    if row is None:
        return None
    nb = (await session.execute(NEIGHBORS_SQL, {"topic_id": row.topic_id, "slug": row.slug})).one()
    checker = _json(row.checker_config) or {}
    return ProblemDetail(
        slug=row.slug,
        version=row.version,
        title=row.title,
        type=row.type,
        difficulty=row.difficulty,
        topic=TopicRef(slug=row.topic_slug, title=row.topic_title),
        tags=list(row.tags or []),
        statement_md=row.statement_md,
        starter=row.starter,
        tables_schema=_json(row.tables_schema) or {},
        timeout_s=row.timeout_s,
        # Whitelist: only these two checker fields are public.
        checker_public=CheckerPublic(
            order_matters=bool(checker.get("order_matters", False)),
            check_column_names=bool(checker.get("check_column_names", True)),
        ),
        status=_status(row.status),  # type: ignore[arg-type]
        best_score=row.best_score,
        bookmarked=bool(row.bookmarked),
        prev_slug=nb.prev_slug,
        next_slug=nb.next_slug,
    )


async def get_visible_key(session: AsyncSession, slug: str) -> tuple[str, dict[str, Any]] | None:
    row = (await session.execute(VISIBLE_KEY_SQL, {"slug": slug})).first()
    return None if row is None else (row.visible_data_key, _json(row.tables_schema) or {})


async def set_bookmark(session: AsyncSession, user_id: uuid.UUID, slug: str, on: bool) -> bool | None:
    """Returns the new state, or None when the problem does not exist / is unpublished."""
    problem_id = (await session.execute(PUBLISHED_PROBLEM_ID_SQL, {"slug": slug})).scalar_one_or_none()
    if problem_id is None:
        return None
    params = {"user_id": user_id, "problem_id": problem_id}
    await session.execute(ADD_BOOKMARK_SQL if on else REMOVE_BOOKMARK_SQL, params)
    await session.commit()
    return on
