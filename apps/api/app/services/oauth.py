# apps/api/app/services/oauth.py
"""Sign in with Google / GitHub (OAuth 2.0 authorization-code flow).

The state (CSRF token + where to go back) travels in a short-lived signed cookie. Only verified
emails are accepted; an existing account with the same email is signed in, otherwise a student
account is created on the free plan.
"""

from __future__ import annotations

import datetime as dt
import secrets
from dataclasses import dataclass
from typing import Literal
from urllib.parse import urlencode

import httpx
import jwt

from app.core.config import Settings

Provider = Literal["google", "github"]
STATE_COOKIE = "practice_oauth"
STATE_TTL_MIN = 10


@dataclass(frozen=True)
class Profile:
    email: str
    name: str


class OAuthError(Exception):
    pass


def enabled(settings: Settings) -> dict[str, bool]:
    return {
        "google": bool(settings.google_client_id and settings.google_client_secret),
        "github": bool(settings.github_client_id and settings.github_client_secret),
    }


def redirect_uri(provider: Provider, settings: Settings) -> str:
    return f"{settings.public_base_url.rstrip('/')}/api/auth/oauth/{provider}/callback"


def safe_next(next_path: str | None) -> str:
    """Same-site paths only (never redirect to another origin)."""
    return next_path if next_path and next_path.startswith("/") and not next_path.startswith("//") else "/courses"


def make_state(provider: Provider, next_path: str | None, settings: Settings) -> tuple[str, str]:
    """(state for the provider, signed cookie value)."""
    state = secrets.token_urlsafe(24)
    exp = dt.datetime.now(dt.UTC) + dt.timedelta(minutes=STATE_TTL_MIN)
    cookie = jwt.encode(
        {"s": state, "p": provider, "n": safe_next(next_path), "exp": exp}, settings.jwt_secret, algorithm="HS256"
    )
    return state, cookie


def check_state(provider: Provider, state: str | None, cookie: str | None, settings: Settings) -> str:
    """Return the `next` path when state matches the cookie, else raise OAuthError."""
    if not state or not cookie:
        raise OAuthError("missing state")
    try:
        data = jwt.decode(cookie, settings.jwt_secret, algorithms=["HS256"])
    except jwt.PyJWTError as exc:
        raise OAuthError("bad state cookie") from exc
    if data.get("p") != provider or not secrets.compare_digest(str(data.get("s")), state):
        raise OAuthError("state mismatch")
    return safe_next(data.get("n"))


def authorize_url(provider: Provider, state: str, settings: Settings) -> str:
    if provider == "google":
        params = {
            "client_id": settings.google_client_id,
            "redirect_uri": redirect_uri(provider, settings),
            "response_type": "code",
            "scope": "openid email profile",
            "state": state,
            "prompt": "select_account",
        }
        return "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(params)
    params = {
        "client_id": settings.github_client_id,
        "redirect_uri": redirect_uri(provider, settings),
        "scope": "read:user user:email",
        "state": state,
        "allow_signup": "true",
    }
    return "https://github.com/login/oauth/authorize?" + urlencode(params)


async def fetch_profile(provider: Provider, code: str, settings: Settings) -> Profile:
    """Exchange the code and read the verified email + display name."""
    async with httpx.AsyncClient(timeout=10) as client:
        if provider == "google":
            tok = await client.post(
                "https://oauth2.googleapis.com/token",
                data={
                    "code": code,
                    "client_id": settings.google_client_id,
                    "client_secret": settings.google_client_secret,
                    "redirect_uri": redirect_uri(provider, settings),
                    "grant_type": "authorization_code",
                },
            )
            access = tok.json().get("access_token") if tok.status_code == 200 else None
            if not access:
                raise OAuthError("google token exchange failed")
            info = (
                await client.get(
                    "https://openidconnect.googleapis.com/v1/userinfo", headers={"Authorization": f"Bearer {access}"}
                )
            ).json()
            if not info.get("email") or not info.get("email_verified"):
                raise OAuthError("google email not verified")
            return Profile(email=info["email"].lower(), name=info.get("name") or "")

        tok = await client.post(
            "https://github.com/login/oauth/access_token",
            headers={"Accept": "application/json"},
            data={
                "code": code,
                "client_id": settings.github_client_id,
                "client_secret": settings.github_client_secret,
                "redirect_uri": redirect_uri(provider, settings),
            },
        )
        access = tok.json().get("access_token") if tok.status_code == 200 else None
        if not access:
            raise OAuthError("github token exchange failed")
        headers = {"Authorization": f"Bearer {access}", "Accept": "application/vnd.github+json"}
        user = (await client.get("https://api.github.com/user", headers=headers)).json()
        emails = (await client.get("https://api.github.com/user/emails", headers=headers)).json()
        primary = (
            next((e for e in emails if e.get("primary") and e.get("verified")), None)
            if isinstance(emails, list)
            else None
        )
        if primary is None:
            raise OAuthError("github has no verified primary email")
        return Profile(email=primary["email"].lower(), name=user.get("name") or user.get("login") or "")
