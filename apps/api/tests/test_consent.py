# apps/api/tests/test_consent.py
"""Consent to personal data processing: asked until given, stored with time and version, asked again after a change."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.api.v1 import auth
from app.core.config import libpq_url

ROW = "SELECT privacy_consent_at, privacy_consent_version FROM users WHERE email = 'student@example.com'"


@pytest.fixture
def db(database_url: str) -> Iterator[Any]:
    clear = "UPDATE users SET privacy_consent_at = NULL, privacy_consent_version = NULL"
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute(clear)
        yield conn
        conn.execute(clear)


def test_consent_is_asked_once_and_recorded(client: Any, db: Any) -> None:
    assert client.get("/api/auth/me").json()["consent_required"] is True
    r = client.post("/api/auth/me/consent", json={"agreed": True})
    assert r.status_code == 200 and r.json()["consent_required"] is False
    at, version = db.execute(ROW).fetchone()
    assert at is not None and version == auth.PRIVACY_VERSION

    client.post("/api/auth/me/consent", json={"agreed": True})
    assert db.execute(ROW).fetchone() == (at, version)  # the first time stays the proof
    assert client.get("/api/auth/me").json()["consent_required"] is False


@pytest.mark.parametrize("body", [{}, {"agreed": False}, {"agreed": None}])
def test_only_an_explicit_yes_counts(client: Any, db: Any, body: dict[str, Any]) -> None:
    assert client.post("/api/auth/me/consent", json=body).status_code == 422
    assert db.execute(ROW).fetchone() == (None, None)


def test_a_new_notice_is_asked_again(client: Any, db: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    client.post("/api/auth/me/consent", json={"agreed": True})
    monkeypatch.setattr(auth, "PRIVACY_VERSION", "2099-01-01")
    assert client.get("/api/auth/me").json()["consent_required"] is True


def test_guests_cannot_consent(app: Any) -> None:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        assert c.post("/api/auth/me/consent", json={"agreed": True}).status_code == 401
