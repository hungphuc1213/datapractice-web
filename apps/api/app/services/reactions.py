# apps/api/app/services/reactions.py
"""Emoji reactions on posts, comments and lesson comments: one per person and target."""

from __future__ import annotations

import uuid
from typing import Literal

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.community import ReactionKind, ReactionsOut
from app.services.names import public_name_sql

Target = Literal["post", "comment", "lesson_comment"]
# target -> (column in reactions, table). Constants only: they are written into the SQL below.
TARGETS: dict[Target, tuple[str, str]] = {
    "post": ("post_id", "discuss_posts"),
    "comment": ("comment_id", "discuss_comments"),
    "lesson_comment": ("lesson_comment_id", "lesson_comments"),
}
MAX_NAMES = 20  # names shown in the tooltip; `total` counts everyone


async def summaries(
    session: AsyncSession, target: Target, ids: list[int], viewer: uuid.UUID | None
) -> dict[int, ReactionsOut]:
    """id -> reactions, for every id asked (an empty summary when nobody reacted)."""
    out = {i: ReactionsOut() for i in ids}
    if not ids:
        return out
    column, _ = TARGETS[target]
    rows = await session.execute(
        text(
            f"SELECT r.{column} AS target_id, r.kind, r.user_id, {public_name_sql('u')} AS name "
            f"FROM reactions r JOIN users u ON u.id = r.user_id "
            f"WHERE r.{column} = ANY(CAST(:ids AS bigint[])) ORDER BY r.created_at, r.id"
        ),
        {"ids": ids},
    )
    for r in rows.all():
        s = out[r.target_id]
        s.counts[r.kind] = s.counts.get(r.kind, 0) + 1
        s.total += 1
        if len(s.names) < MAX_NAMES:
            s.names.append(r.name)
        if viewer is not None and r.user_id == viewer:
            s.mine = r.kind
    return out


async def react(
    session: AsyncSession, target: Target, target_id: int, user_id: uuid.UUID, kind: ReactionKind | None
) -> ReactionsOut:
    """Set, change (another kind) or remove (None) the caller's reaction."""
    column, table = TARGETS[target]
    params = {"id": target_id, "user_id": user_id}
    if kind is None:
        await session.execute(text(f"DELETE FROM reactions WHERE {column} = :id AND user_id = :user_id"), params)
    else:
        await session.execute(
            text(
                f"INSERT INTO reactions (user_id, kind, {column}) "
                f"SELECT CAST(:user_id AS uuid), CAST(:kind AS text), t.id FROM {table} t WHERE t.id = :id "
                f"ON CONFLICT ({column}, user_id) DO UPDATE SET kind = EXCLUDED.kind"
            ),
            {**params, "kind": kind},
        )
    await session.commit()
    return (await summaries(session, target, [target_id], user_id))[target_id]
