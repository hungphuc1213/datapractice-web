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
    try:
        payload = jwt.decode(token, secret, algorithms=[_ALGORITHM], options={"require": ["sub", "exp"]})
        return uuid.UUID(str(payload["sub"]))
    except (jwt.PyJWTError, ValueError):
        return None
