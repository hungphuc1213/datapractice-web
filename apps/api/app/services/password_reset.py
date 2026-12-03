# apps/api/app/services/password_reset.py
"""Forgot-password tokens: random, single use, short-lived, stored as SHA-256 only."""

from __future__ import annotations

import datetime as dt
import hashlib
import secrets

from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.core.security import hash_password
from app.models import PasswordResetToken, User

TOKEN_BYTES = 32  # 256 bits: guessing is not an option, so the reset endpoint needs no rate limit
MAX_TOKEN_CHARS = 128


def token_hash(raw: str) -> str:
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _now() -> dt.datetime:
    return dt.datetime.now(dt.UTC)


async def request_reset(session: AsyncSession, email: str, settings: Settings) -> tuple[User, str] | None:
    """New token for an active account, or None (unknown email, disabled account, too many requests).

    The caller answers the same way in every case, so the response never reveals whether an account exists.
    Issuing a token cancels the account's earlier unused tokens: only the newest email works.
    """
    user = (await session.execute(select(User).where(User.email == email.strip().lower()))).scalar_one_or_none()
    if user is None or not user.is_active:
        return None
    hour_ago = _now() - dt.timedelta(hours=1)
    recent = await session.scalar(
        select(func.count())
        .select_from(PasswordResetToken)
        .where(PasswordResetToken.user_id == user.id, PasswordResetToken.created_at > hour_ago)
    )
    if (recent or 0) >= settings.password_reset_per_hour:
        return None

    raw = secrets.token_urlsafe(TOKEN_BYTES)
    await _cancel_open_tokens(session, user)
    session.add(
        PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash(raw),
            expires_at=_now() + dt.timedelta(minutes=settings.password_reset_ttl_min),
        )
    )
    await session.commit()
    return user, raw


async def _find_valid(session: AsyncSession, raw: str) -> tuple[PasswordResetToken, User] | None:
    if not raw or len(raw) > MAX_TOKEN_CHARS:
        return None
    row = (
        await session.execute(
            select(PasswordResetToken, User)
            .join(User, User.id == PasswordResetToken.user_id)
            .where(
                PasswordResetToken.token_hash == token_hash(raw),
                PasswordResetToken.used_at.is_(None),
                PasswordResetToken.expires_at > _now(),
                User.is_active.is_(True),
            )
        )
    ).first()
    return (row[0], row[1]) if row else None


async def is_valid(session: AsyncSession, raw: str) -> bool:
    return await _find_valid(session, raw) is not None


async def reset_password(session: AsyncSession, raw: str, new_password: str) -> User | None:
    """Set the new password and burn the token. None when the token is unknown, used or expired.

    Also signs the account out of every device (password_changed_at) and cancels its other open tokens.
    Google/GitHub accounts may use this too: the email proves ownership, and they gain a password.
    """
    found = await _find_valid(session, raw)
    if found is None:
        return None
    token, user = found
    now = _now()
    token.used_at = now
    user.password_hash = hash_password(new_password)
    user.password_changed_at = now
    await _cancel_open_tokens(session, user)
    await session.commit()
    return user


async def _cancel_open_tokens(session: AsyncSession, user: User) -> None:
    await session.execute(
        update(PasswordResetToken)
        .where(PasswordResetToken.user_id == user.id, PasswordResetToken.used_at.is_(None))
        .values(used_at=func.now())
    )
