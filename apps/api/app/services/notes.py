# apps/api/app/services/notes.py
"""Private notes a learner keeps for each problem."""

from __future__ import annotations

import uuid

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.account import NoteListItem, NoteOut

from app.services.catalog import loc

LIST_SQL = text(
    f"""
    SELECT p.slug AS problem_slug, {loc("p.title", "p.title_vi")} AS problem_title, t.slug AS topic_slug,
           {loc("t.title", "t.title_vi")} AS topic_title,
           p.difficulty, n.body, n.updated_at
    FROM user_notes n
    JOIN problems p ON p.id = n.problem_id AND p.is_published
    JOIN topics t ON t.id = p.topic_id
    WHERE n.user_id = :user_id
    ORDER BY n.updated_at DESC
    """
)
GET_SQL = text(
    """
    SELECT n.body, n.updated_at FROM user_notes n JOIN problems p ON p.id = n.problem_id
    WHERE n.user_id = :user_id AND p.slug = :slug
    """
)
PROBLEM_ID_SQL = text("SELECT id FROM problems WHERE slug = :slug AND is_published")
UPSERT_SQL = text(
    """
    INSERT INTO user_notes (user_id, problem_id, body) VALUES (:user_id, :problem_id, :body)
    ON CONFLICT (user_id, problem_id) DO UPDATE SET body = EXCLUDED.body, updated_at = now()
    RETURNING updated_at
    """
)
DELETE_SQL = text("DELETE FROM user_notes WHERE user_id = :user_id AND problem_id = :problem_id")


async def list_notes(session: AsyncSession, user_id: uuid.UUID, lang: str = "en") -> list[NoteListItem]:
    rows = (await session.execute(LIST_SQL, {"user_id": user_id, "lang": lang})).all()
    return [NoteListItem.model_validate(r._mapping) for r in rows]


async def get_note(session: AsyncSession, user_id: uuid.UUID, slug: str) -> NoteOut:
    row = (await session.execute(GET_SQL, {"user_id": user_id, "slug": slug})).first()
    return NoteOut(problem_slug=slug, body=row.body if row else "", updated_at=row.updated_at if row else None)


async def save_note(session: AsyncSession, user_id: uuid.UUID, slug: str, body: str) -> NoteOut | None:
    """None when the problem does not exist. An empty body deletes the note."""
    problem_id = (await session.execute(PROBLEM_ID_SQL, {"slug": slug})).scalar_one_or_none()
    if problem_id is None:
        return None
    params = {"user_id": user_id, "problem_id": problem_id}
    if not body.strip():
        await session.execute(DELETE_SQL, params)
        await session.commit()
        return NoteOut(problem_slug=slug, body="", updated_at=None)
    updated = (await session.execute(UPSERT_SQL, {**params, "body": body})).scalar_one()
    await session.commit()
    return NoteOut(problem_slug=slug, body=body, updated_at=updated)
