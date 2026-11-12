# apps/api/app/api/v1/auth.py
from __future__ import annotations

from fastapi import APIRouter, Response
from sqlalchemy import func, select

from app.api.deps import CurrentUser, SessionDep, SettingsDep
from app.core.errors import ApiError
from app.core.security import create_access_token, verify_password
from app.models import User
from app.schemas.auth import LoginIn, UserOut

router = APIRouter(prefix="/auth", tags=["auth"])


def _user_out(user: User) -> UserOut:
    return UserOut(id=user.id, email=user.email, full_name=user.full_name, role=user.role)  # type: ignore[arg-type]


@router.post("/login", response_model=UserOut)
async def login(body: LoginIn, response: Response, session: SessionDep, settings: SettingsDep) -> UserOut:
    user = (await session.execute(select(User).where(User.email == body.email.lower()))).scalar_one_or_none()
    # Same message for unknown email / wrong password / disabled account (no account enumeration).
    if user is None or not user.is_active or not verify_password(body.password, user.password_hash):
        raise ApiError(401, "invalid_credentials", "Wrong email or password")
    user.last_login_at = func.now()
    await session.commit()
    await session.refresh(user)
    token = create_access_token(user.id, settings.jwt_secret, settings.jwt_ttl_min)
    response.set_cookie(
        settings.cookie_name,
        token,
        max_age=settings.jwt_ttl_min * 60,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        path="/",
    )
    return _user_out(user)


@router.post("/logout", status_code=204)
async def logout(response: Response, settings: SettingsDep) -> Response:
    response.delete_cookie(settings.cookie_name, path="/")
    response.status_code = 204
    return response


@router.get("/me", response_model=UserOut)
async def me(user: CurrentUser) -> UserOut:
    return _user_out(user)
