# apps/api/app/services/avatars.py
"""Profile photos (owner request 2026-12-03).

The browser crops and re-encodes the photo (square, 256 px, WebP or JPEG) before upload, so the server only
checks it: a data URL, at most MAX_BYTES once decoded, and real JPEG / PNG / WebP bytes (the type comes from the
file signature, never from what the client claims). The image is served only to its owner
(GET /api/auth/me/avatar); other learners keep seeing initials.
"""

from __future__ import annotations

import base64
import binascii
import datetime as dt
import re

from sqlalchemy import delete
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import ApiError
from app.models import User, UserAvatar

MAX_BYTES = 512 * 1024
DATA_URL = re.compile(r"^data:image/[a-z+.-]+;base64,(?P<b64>[A-Za-z0-9+/=\s]+)$")


def sniff(data: bytes) -> str | None:
    """MIME type from the file signature, or None for anything that is not JPEG / PNG / WebP."""
    if data.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if len(data) >= 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    return None


def decode(data_url: str, max_bytes: int = MAX_BYTES, code: str = "avatar") -> tuple[str, bytes]:
    """(mime, bytes) of an uploaded data URL; ApiError 422 / 413 when it is not an acceptable image.
    Also used for profile covers (services/covers.py) with a larger cap and error code prefix "cover"."""
    match = DATA_URL.match(data_url.strip())
    if match is None:
        raise ApiError(422, f"{code}_invalid", "Send the photo as a base64 data URL")
    try:
        raw = base64.b64decode(match.group("b64"), validate=False)
    except (binascii.Error, ValueError) as exc:
        raise ApiError(422, f"{code}_invalid", "The photo could not be read") from exc
    if len(raw) > max_bytes:
        raise ApiError(413, f"{code}_too_large", f"The photo is larger than {max_bytes // 1024} KB")
    mime = sniff(raw)
    if mime is None:
        raise ApiError(422, f"{code}_invalid", "Use a JPEG, PNG or WebP photo")
    return mime, raw


async def save(session: AsyncSession, user: User, mime: str, raw: bytes) -> None:
    now = dt.datetime.now(dt.UTC)
    stmt = insert(UserAvatar).values(user_id=user.id, mime=mime, image=raw, updated_at=now)
    stmt = stmt.on_conflict_do_update(index_elements=[UserAvatar.user_id], set_={"mime": mime, "image": raw, "updated_at": now})
    await session.execute(stmt)
    user.avatar_updated_at = now
    await session.commit()


async def remove(session: AsyncSession, user: User) -> None:
    await session.execute(delete(UserAvatar).where(UserAvatar.user_id == user.id))
    user.avatar_updated_at = None
    await session.commit()


async def load(session: AsyncSession, user: User) -> UserAvatar | None:
    return await session.get(UserAvatar, user.id)
