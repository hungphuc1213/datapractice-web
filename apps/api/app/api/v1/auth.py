# apps/api/app/api/v1/auth.py
from __future__ import annotations

import datetime as dt
import logging
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, Request, Response
from fastapi.responses import RedirectResponse
from sqlalchemy import func, select

from app.api.deps import CurrentUser, SessionDep, SettingsDep
from app.core.config import Settings
from app.core.errors import ApiError
from app.core.security import create_access_token, hash_password, verify_password
from app.models import User
from app.schemas.account import PasswordChange, ProfileUpdate
from app.schemas.auth import (
    AvatarIn,
    ConsentIn,
    CoverIn,
    CoverTemplateIn,
    ForgotPasswordIn,
    LoginIn,
    ProvidersOut,
    ResetPasswordIn,
    ResetTokenIn,
    ResetTokenStatus,
    UserOut,
)
from app.services import avatars, covers, oauth, password_reset
from app.services.access import has_premium
from app.services.names import public_name
from app.services.mailer import Mailer, get_mailer, password_reset_email

log = logging.getLogger(__name__)

# Version of the privacy notice (= its date on /privacy). Change it when the purposes or the kinds of data change:
# every learner is then asked again at the next visit.
PRIVACY_VERSION = "2026-12-28"

router = APIRouter(prefix="/auth", tags=["auth"])

MailerDep = Annotated[Mailer, Depends(get_mailer)]


def _user_out(user: User) -> UserOut:
    return UserOut(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        display_name=user.display_name,
        public_name=public_name(user.full_name, user.display_name, user.id),
        name_confirmed=user.name_confirmed_at is not None,
        consent_required=user.privacy_consent_version != PRIVACY_VERSION,
        role=user.role,  # type: ignore[arg-type]
        plan=user.plan,  # type: ignore[arg-type]
        premium_until=user.premium_until,
        has_premium=has_premium(user),
        has_password=not user.password_hash.startswith("!"),
        created_at=user.created_at,
        avatar_version=int(user.avatar_updated_at.timestamp()) if user.avatar_updated_at else None,
        cover_template=user.cover_template,  # type: ignore[arg-type]
        cover_version=int(user.cover_updated_at.timestamp()) if user.cover_updated_at else None,
    )


def _set_session(response: Response, user: User, settings: Settings) -> None:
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


@router.post("/login", response_model=UserOut)
async def login(body: LoginIn, response: Response, session: SessionDep, settings: SettingsDep) -> UserOut:
    user = (await session.execute(select(User).where(User.email == body.email.lower()))).scalar_one_or_none()
    # Same message for unknown email / wrong password / disabled account (no account enumeration).
    if user is None or not user.is_active or not verify_password(body.password, user.password_hash):
        raise ApiError(401, "invalid_credentials", "Wrong email or password")
    user.last_login_at = func.now()
    await session.commit()
    await session.refresh(user)
    _set_session(response, user, settings)
    return _user_out(user)


@router.post("/logout", status_code=204)
async def logout(response: Response, settings: SettingsDep) -> Response:
    response.delete_cookie(settings.cookie_name, path="/")
    response.status_code = 204
    return response


@router.get("/me", response_model=UserOut)
async def me(user: CurrentUser) -> UserOut:
    return _user_out(user)


@router.patch("/me", response_model=UserOut)
async def update_me(body: ProfileUpdate, user: CurrentUser, session: SessionDep) -> UserOut:
    name = " ".join(body.full_name.split())
    if not name:
        raise ApiError(422, "empty_name", "Name is required")
    user.full_name = name
    if body.display_name is not None:
        user.display_name = " ".join(body.display_name.split())
    user.name_confirmed_at = dt.datetime.now(dt.UTC)  # first sign-in prompt answered
    await session.commit()
    await session.refresh(user)
    return _user_out(user)


@router.post("/me/consent", response_model=UserOut)
async def give_consent(_body: ConsentIn, user: CurrentUser, session: SessionDep) -> UserOut:
    """Keep when the learner agreed, and to which version (proof of consent). Agreeing again changes nothing."""
    if user.privacy_consent_version != PRIVACY_VERSION:
        user.privacy_consent_at = dt.datetime.now(dt.UTC)
        user.privacy_consent_version = PRIVACY_VERSION
        await session.commit()
        await session.refresh(user)
    return _user_out(user)


@router.put("/me/avatar", response_model=UserOut)
async def upload_avatar(body: AvatarIn, user: CurrentUser, session: SessionDep) -> UserOut:
    mime, raw = avatars.decode(body.image)
    await avatars.save(session, user, mime, raw)
    await session.refresh(user)
    return _user_out(user)


@router.delete("/me/avatar", response_model=UserOut)
async def delete_avatar(user: CurrentUser, session: SessionDep) -> UserOut:
    await avatars.remove(session, user)
    await session.refresh(user)
    return _user_out(user)


@router.get("/me/avatar")
async def get_avatar(user: CurrentUser, session: SessionDep) -> Response:
    """The owner's photo. Private cache for a year: the URL carries ?v=<version>, so a new photo is a new URL."""
    avatar = await avatars.load(session, user)
    if avatar is None:
        raise ApiError(404, "not_found", "No profile photo")
    return Response(
        content=avatar.image,
        media_type=avatar.mime,
        headers={"Cache-Control": "private, max-age=31536000, immutable", "X-Content-Type-Options": "nosniff"},
    )


@router.put("/me/cover", response_model=UserOut)
async def upload_cover(body: CoverIn, user: CurrentUser, session: SessionDep) -> UserOut:
    mime, raw = covers.decode(body.image)
    await covers.save(session, user, mime, raw)
    await session.refresh(user)
    return _user_out(user)


@router.put("/me/cover-template", response_model=UserOut)
async def set_cover_template(body: CoverTemplateIn, user: CurrentUser, session: SessionDep) -> UserOut:
    """Pick a drawn cover; an uploaded cover image is removed."""
    await covers.use_template(session, user, body.template)
    await session.refresh(user)
    return _user_out(user)


@router.get("/me/cover")
async def get_cover(user: CurrentUser, session: SessionDep) -> Response:
    cover = await covers.load(session, user)
    if cover is None:
        raise ApiError(404, "not_found", "No uploaded cover")
    return Response(
        content=cover.image,
        media_type=cover.mime,
        headers={"Cache-Control": "private, max-age=31536000, immutable", "X-Content-Type-Options": "nosniff"},
    )


@router.post("/password", status_code=204)
async def change_password(
    body: PasswordChange, user: CurrentUser, session: SessionDep, settings: SettingsDep
) -> Response:
    if user.password_hash.startswith("!"):
        raise ApiError(400, "no_password", "This account signs in with Google or GitHub and has no password")
    if not verify_password(body.current_password, user.password_hash):
        raise ApiError(400, "wrong_password", "Current password is incorrect")
    user.password_hash = hash_password(body.new_password)
    user.password_changed_at = dt.datetime.now(dt.UTC)  # signs out the other devices
    await session.commit()
    await session.refresh(user)
    response = Response(status_code=204)
    _set_session(response, user, settings)  # fresh token for this device, issued after the change
    return response


# ------------------------------------------------------------------ forgot password


async def _send_reset_email(mailer: Mailer, to: str, name: str, link: str, ttl_min: int) -> None:
    subject, text, html = password_reset_email(name, link, ttl_min)
    try:
        await mailer.send(to, subject, text, html)
    except Exception:  # SMTP down / bad credentials: logged; the learner can ask again
        log.exception("password reset email to user failed")


@router.post("/forgot-password", status_code=204)
async def forgot_password(
    body: ForgotPasswordIn,
    background: BackgroundTasks,
    session: SessionDep,
    settings: SettingsDep,
    mailer: MailerDep,
) -> Response:
    """Email a reset link. Always 204, whether or not the account exists (no account enumeration).

    The email is sent after the response, so the response time does not reveal it either.
    """
    issued = await password_reset.request_reset(session, body.email, settings)
    if issued is not None:
        user, raw = issued
        link = f"{settings.public_base_url.rstrip('/')}/reset-password?token={raw}"
        background.add_task(
            _send_reset_email, mailer, user.email, user.full_name, link, settings.password_reset_ttl_min
        )
    return Response(status_code=204)


@router.post("/reset-password/check", response_model=ResetTokenStatus)
async def check_reset_token(body: ResetTokenIn, session: SessionDep) -> ResetTokenStatus:
    """Lets the reset page say "link expired" before the learner types a new password."""
    return ResetTokenStatus(valid=await password_reset.is_valid(session, body.token))


@router.post("/reset-password", status_code=204)
async def reset_password(body: ResetPasswordIn, session: SessionDep) -> Response:
    user = await password_reset.reset_password(session, body.token, body.new_password)
    if user is None:
        raise ApiError(400, "invalid_token", "This reset link is invalid or has expired. Ask for a new one.")
    log.info("password reset for user %s", user.id)
    return Response(status_code=204)


# ------------------------------------------------------------------ Google / GitHub

OAUTH_ACCOUNT_HASH = "!oauth"  # not a valid argon2 hash: password sign-in is impossible for these accounts


@router.get("/providers", response_model=ProvidersOut)
async def providers(settings: SettingsDep) -> ProvidersOut:
    return ProvidersOut(**oauth.enabled(settings))


@router.get("/oauth/{provider}/start")
async def oauth_start(
    provider: oauth.Provider, settings: SettingsDep, next: str | None = None
) -> Response:
    if not oauth.enabled(settings)[provider]:
        raise ApiError(404, "provider_disabled", f"Sign in with {provider} is not configured")
    state, cookie = oauth.make_state(provider, next, settings)
    response = RedirectResponse(oauth.authorize_url(provider, state, settings), status_code=307)
    response.set_cookie(
        oauth.STATE_COOKIE,
        cookie,
        max_age=oauth.STATE_TTL_MIN * 60,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        path="/api/auth/oauth",
    )
    return response


@router.get("/oauth/{provider}/callback")
async def oauth_callback(
    provider: oauth.Provider,
    request: Request,
    session: SessionDep,
    settings: SettingsDep,
    code: str | None = None,
    state: str | None = None,
    error: str | None = None,
) -> Response:
    def fail(reason: str) -> Response:
        r = RedirectResponse(f"/login?error={reason}", status_code=303)
        r.delete_cookie(oauth.STATE_COOKIE, path="/api/auth/oauth")
        return r

    if error or not code or not oauth.enabled(settings)[provider]:
        return fail("oauth_cancelled")
    try:
        next_path = oauth.check_state(provider, state, request.cookies.get(oauth.STATE_COOKIE), settings)
        profile = await oauth.fetch_profile(provider, code, settings)
    except oauth.OAuthError as exc:
        log.warning("oauth %s failed: %s", provider, exc)
        return fail("oauth_failed")
    except Exception:  # provider down / bad JSON
        log.exception("oauth %s error", provider)
        return fail("oauth_failed")

    user = (await session.execute(select(User).where(User.email == profile.email))).scalar_one_or_none()
    if user is None:
        user = User(email=profile.email, password_hash=OAUTH_ACCOUNT_HASH, full_name=profile.name[:120])
        session.add(user)
    elif not user.is_active:
        return fail("account_disabled")
    user.last_login_at = func.now()
    await session.commit()
    await session.refresh(user)

    response = RedirectResponse(next_path, status_code=303)
    _set_session(response, user, settings)
    response.delete_cookie(oauth.STATE_COOKIE, path="/api/auth/oauth")
    return response
