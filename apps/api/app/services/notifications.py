# apps/api/app/services/notifications.py
"""In-app notifications: announcements (to every active learner), replies to your Discuss posts,
and new discussion by learners (to every admin)."""

from __future__ import annotations

import uuid
from collections.abc import Collection

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.notifications import NotificationOut

LIST_SQL = text(
    """
    SELECT id, kind, title, body, link, created_at, read_at IS NOT NULL AS read
    FROM notifications WHERE user_id = :user_id
    ORDER BY created_at DESC, id DESC LIMIT :limit
    """
)
UNREAD_SQL = text("SELECT count(*) FROM notifications WHERE user_id = :user_id AND read_at IS NULL")
READ_ALL_SQL = text("UPDATE notifications SET read_at = now() WHERE user_id = :user_id AND read_at IS NULL")
READ_ONE_SQL = text(
    "UPDATE notifications SET read_at = COALESCE(read_at, now()) WHERE id = :id AND user_id = :user_id RETURNING id"
)
BROADCAST_SQL = text(
    """
    INSERT INTO notifications (user_id, kind, title, body, link)
    SELECT id, 'announcement', CAST(:title AS text), CAST(:body AS text), CAST(:link AS text)
    FROM users WHERE is_active AND id <> CAST(:author AS uuid)
    """
)
NOTIFY_SQL = text(
    """
    INSERT INTO notifications (user_id, kind, title, body, link)
    VALUES (:user_id, :kind, :title, :body, :link)
    """
)
NOTIFY_ADMINS_SQL = text(
    """
    INSERT INTO notifications (user_id, kind, title, body, link)
    SELECT id, 'system', CAST(:title AS text), CAST(:body AS text), CAST(:link AS text)
    FROM users
    WHERE is_active AND role = 'admin' AND NOT (id = ANY(CAST(:skip AS uuid[])))
    """
)


async def list_for_user(
    session: AsyncSession, user_id: uuid.UUID, limit: int = 30
) -> tuple[list[NotificationOut], int]:
    rows = (await session.execute(LIST_SQL, {"user_id": user_id, "limit": limit})).all()
    unread = int((await session.execute(UNREAD_SQL, {"user_id": user_id})).scalar_one())
    return [NotificationOut.model_validate(r._mapping) for r in rows], unread


async def mark_all_read(session: AsyncSession, user_id: uuid.UUID) -> None:
    await session.execute(READ_ALL_SQL, {"user_id": user_id})
    await session.commit()


async def mark_read(session: AsyncSession, user_id: uuid.UUID, notification_id: int) -> bool:
    found = (await session.execute(READ_ONE_SQL, {"id": notification_id, "user_id": user_id})).scalar_one_or_none()
    await session.commit()
    return found is not None


async def broadcast_announcement(session: AsyncSession, author: uuid.UUID, title: str, body: str, link: str) -> None:
    excerpt = " ".join(body.split())[:160]
    await session.execute(BROADCAST_SQL, {"author": author, "title": title, "body": excerpt, "link": link})


async def notify(session: AsyncSession, user_id: uuid.UUID, kind: str, title: str, body: str, link: str | None) -> None:
    await session.execute(
        NOTIFY_SQL, {"user_id": user_id, "kind": kind, "title": title, "body": body[:160], "link": link}
    )


def preview(body: str, attachment: str | None) -> str:
    """Notification text of a comment; one without words says what was sent."""
    return body or ("[GIF]" if (attachment or "").startswith("gif/") else "[Nhãn dán]")


async def notify_admins(
    session: AsyncSession, title: str, body: str, link: str, skip: Collection[uuid.UUID] = ()
) -> None:
    """A learner started or joined a discussion (owner request 2026-12-21). `skip`: people already told another way."""
    excerpt = " ".join(body.split())[:160]
    await session.execute(NOTIFY_ADMINS_SQL, {"title": title, "body": excerpt, "link": link, "skip": list(skip)})
