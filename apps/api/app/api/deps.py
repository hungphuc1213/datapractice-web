# apps/api/app/api/deps.py
"""Shared dependencies: DB session, current user (JWT from the httpOnly cookie)."""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings, get_settings
from app.core.errors import ApiError
from app.core.security import decode_access_token
from app.db.session import get_session
from app.models import User

SessionDep = Annotated[AsyncSession, Depends(get_session)]
SettingsDep = Annotated[Settings, Depends(get_settings)]


async def get_current_user(request: Request, session: SessionDep, settings: SettingsDep) -> User:
    token = request.cookies.get(settings.cookie_name)
    user_id = decode_access_token(token, settings.jwt_secret) if token else None
    if user_id is None:
        raise ApiError(401, "unauthorized", "Not signed in")
    user = await session.get(User, user_id)
    if user is None or not user.is_active:
        raise ApiError(401, "unauthorized", "Not signed in")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


async def require_admin(user: CurrentUser) -> User:
    if user.role != "admin":
        raise ApiError(403, "forbidden", "Admin only")
    return user


AdminUser = Annotated[User, Depends(require_admin)]
