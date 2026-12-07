# apps/api/app/services/covers.py
"""Profile covers (owner request 2026-12-07): a drawn template (no bytes stored) or an uploaded image.

The browser crops the upload to 3:1 and re-encodes it (1500 x 500 WebP / JPEG); the server checks it with the
avatar rules (data URL, file signature) and a 1.5 MB cap. Picking a template removes an uploaded image, so the
profile always shows exactly what the learner chose last. Served to the owner only (GET /api/auth/me/cover).
"""

from __future__ import annotations

import datetime as dt

from sqlalchemy import delete
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User, UserCover
from app.services import avatars

MAX_BYTES = 1536 * 1024
TEMPLATES = ("mountains", "waves", "aurora", "grid", "sunset", "confetti")  # keep in sync with migration 0026


def decode(data_url: str) -> tuple[str, bytes]:
    return avatars.decode(data_url, MAX_BYTES, "cover")


async def save(session: AsyncSession, user: User, mime: str, raw: bytes) -> None:
    now = dt.datetime.now(dt.UTC)
    stmt = insert(UserCover).values(user_id=user.id, mime=mime, image=raw, updated_at=now)
    stmt = stmt.on_conflict_do_update(index_elements=[UserCover.user_id], set_={"mime": mime, "image": raw, "updated_at": now})
    await session.execute(stmt)
    user.cover_updated_at = now
    await session.commit()


async def use_template(session: AsyncSession, user: User, template: str) -> None:
    """Show a drawn template; any uploaded image is removed."""
    await session.execute(delete(UserCover).where(UserCover.user_id == user.id))
    user.cover_template = template
    user.cover_updated_at = None
    await session.commit()


async def load(session: AsyncSession, user: User) -> UserCover | None:
    return await session.get(UserCover, user.id)
