# apps/api/tests/test_auth.py
from __future__ import annotations

from typing import Any

import pytest

from .conftest import PASSWORD


def test_health(anon: Any) -> None:
    assert anon.get("/api/health").json() == {"status": "ok"}


def test_login_sets_httponly_cookie_and_me(app: Any, settings: Any) -> None:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        r = c.post("/api/auth/login", json={"email": "Student@Example.com", "password": PASSWORD})
        assert r.status_code == 200
        assert r.json()["email"] == "student@example.com"
        assert r.json()["role"] == "student"
        set_cookie = r.headers["set-cookie"].lower()
        assert settings.cookie_name in set_cookie and "httponly" in set_cookie and "samesite=lax" in set_cookie
        assert PASSWORD not in r.text and "password_hash" not in r.text  # has_password (a flag) is fine
        me = c.get("/api/auth/me")
        assert me.status_code == 200 and me.json()["email"] == "student@example.com"
        assert c.post("/api/auth/logout").status_code == 204
        assert c.get("/api/auth/me").status_code == 401


@pytest.mark.parametrize(
    ("email", "password"),
    [
        ("student@example.com", "wrong-password"),
        ("nobody@example.com", PASSWORD),
        ("disabled@example.com", PASSWORD),
    ],
)
def test_login_rejected_with_same_message(anon: Any, email: str, password: str) -> None:
    r = anon.post("/api/auth/login", json={"email": email, "password": password})
    assert r.status_code == 401
    assert r.json() == {"detail": "Wrong email or password", "code": "invalid_credentials"}


def test_login_validation_error_format(anon: Any) -> None:
    r = anon.post("/api/auth/login", json={"email": "not-an-email", "password": "x"})
    assert r.status_code == 422
    assert r.json()["code"] == "validation_error"


@pytest.mark.parametrize(
    "path",
    [
        "/api/auth/me",
        "/api/certificates",
        "/api/notes/sql-001-revenue",
        "/api/problems/sql-001-revenue/editorial",
    ],
)
def test_endpoints_require_login(anon: Any, path: str) -> None:
    anon.cookies.clear()
    r = anon.get(path)
    assert r.status_code == 401
    assert r.json()["code"] == "unauthorized"


def test_forged_token_rejected(anon: Any, settings: Any) -> None:
    import uuid

    from app.core.security import create_access_token

    anon.cookies.clear()
    forged = create_access_token(uuid.uuid4(), "another-secret-another-secret-123", 60)
    r = anon.get("/api/auth/me", headers={"Cookie": f"{settings.cookie_name}={forged}"})
    assert r.status_code == 401
    garbage = anon.get("/api/auth/me", headers={"Cookie": f"{settings.cookie_name}=not-a-jwt"})
    assert garbage.status_code == 401
