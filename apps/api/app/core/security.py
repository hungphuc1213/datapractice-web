# apps/api/app/core/security.py
"""Password hashing (argon2) and session tokens (JWT, sent as an httpOnly cookie)."""

from __future__ import annotations

import datetime as dt
import uuid

import jwt
from pwdlib import PasswordHash

_hasher = PasswordHash.recommended()  # argon2id
_ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return _hasher.verify(password, password_hash)
    except Exception:  # malformed hash in DB -> treat as wrong password
        return False


def create_access_token(user_id: uuid.UUID, secret: str, ttl_min: int) -> str:
    now = dt.datetime.now(dt.UTC)
    payload = {"sub": str(user_id), "iat": now, "exp": now + dt.timedelta(minutes=ttl_min)}
    return jwt.encode(payload, secret, algorithm=_ALGORITHM)


def decode_access_token(token: str, secret: str) -> uuid.UUID | None:
    """User id from a valid, unexpired token; None otherwise."""
    claims = decode_session(token, secret)
    return claims[0] if claims else None


def decode_session(token: str, secret: str) -> tuple[uuid.UUID, int] | None:
    """(user id, issued-at as Unix seconds) from a valid, unexpired token; None otherwise."""
    try:
        payload = jwt.decode(token, secret, algorithms=[_ALGORITHM], options={"require": ["sub", "exp", "iat"]})
        return uuid.UUID(str(payload["sub"])), int(payload["iat"])
    except (jwt.PyJWTError, ValueError, TypeError):
        return None


def issued_before(iat: int, changed_at: dt.datetime | None) -> bool:
    """True when a session token was issued before the password last changed (token must be rejected).

    JWT iat has whole-second precision, so a token issued in the same second as the change is kept:
    the session re-issued right after a password change must stay valid.
    """
    return changed_at is not None and iat < int(changed_at.timestamp())
