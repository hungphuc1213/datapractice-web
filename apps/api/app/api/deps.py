# apps/api/app/api/deps.py
"""Shared dependencies: DB session, current user (JWT from the httpOnly cookie)."""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings, get_settings
from app.core.errors import ApiError
from app.core.security import decode_session, issued_before
from app.db.session import get_session
from app.models import User

SessionDep = Annotated[AsyncSession, Depends(get_session)]
SettingsDep = Annotated[Settings, Depends(get_settings)]


async def get_current_user(request: Request, session: SessionDep, settings: SettingsDep) -> User:
    token = request.cookies.get(settings.cookie_name)
    claims = decode_session(token, settings.jwt_secret) if token else None
    if claims is None:
        raise ApiError(401, "unauthorized", "Not signed in")
    user_id, issued_at = claims
    user = await session.get(User, user_id)
    # Sessions from before a password reset/change are signed out.
    if user is None or not user.is_active or issued_before(issued_at, user.password_changed_at):
        raise ApiError(401, "unauthorized", "Not signed in")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


async def get_optional_user(request: Request, session: SessionDep, settings: SettingsDep) -> User | None:
    """The signed-in user, or None for guests (pages that guests may browse)."""
    try:
        return await get_current_user(request, session, settings)
    except ApiError:
        return None


OptionalUser = Annotated[User | None, Depends(get_optional_user)]


async def require_admin(user: CurrentUser) -> User:
    if user.role != "admin":
        raise ApiError(403, "forbidden", "Admin only")
    return user


AdminUser = Annotated[User, Depends(require_admin)]


def get_lang(request: Request) -> str:
    """Learner's language for problem content: ?lang=vi|en, else Accept-Language (web sends it). English default."""
    explicit = request.query_params.get("lang")
    value = explicit or request.headers.get("accept-language", "")
    return "vi" if value.strip().lower().startswith("vi") else "en"


LangDep = Annotated[str, Depends(get_lang)]
