# apps/api/tests/test_password_reset.py
"""Forgot password: emailed single-use link, no account enumeration, sessions signed out after reset."""

from __future__ import annotations

import re
import time
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url
from app.core.security import hash_password
from app.services.mailer import get_mailer, password_reset_email
from app.services.password_reset import token_hash

from .conftest import PASSWORD

STUDENT = "student@example.com"


class RecordingMailer:
    def __init__(self) -> None:
        self.sent: list[dict[str, str]] = []

    async def send(self, to: str, subject: str, text: str, html: str) -> None:
        self.sent.append({"to": to, "subject": subject, "text": text, "html": html})


@pytest.fixture
def mailer(app: Any) -> Iterator[RecordingMailer]:
    fake = RecordingMailer()
    app.dependency_overrides[get_mailer] = lambda: fake
    yield fake
    app.dependency_overrides.pop(get_mailer, None)


@pytest.fixture
def db(database_url: str) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM password_reset_tokens")
        yield conn
        conn.execute("DELETE FROM password_reset_tokens")
        conn.execute(
            "UPDATE users SET password_hash = %s, password_changed_at = NULL WHERE email IN (%s, %s)",
            (hash_password(PASSWORD), STUDENT, "disabled@example.com"),
        )


def _token_from(mail: dict[str, str]) -> str:
    m = re.search(r"/reset-password\?token=([A-Za-z0-9_\-]+)", mail["text"])
    assert m, mail["text"]
    return m.group(1)


def _request(anon: Any, email: str) -> Any:
    return anon.post("/api/auth/forgot-password", json={"email": email})


def test_unknown_or_disabled_email_answers_the_same(anon: Any, mailer: RecordingMailer, db: Any) -> None:
    for email in ("nobody@example.com", "disabled@example.com"):
        r = _request(anon, email)
        assert r.status_code == 204 and r.content == b""
    assert mailer.sent == []
    assert db.execute("SELECT count(*) FROM password_reset_tokens").fetchone()[0] == 0
    assert _request(anon, "not-an-email").status_code == 422


def test_email_contains_single_use_link_and_only_hash_is_stored(
    anon: Any, mailer: RecordingMailer, db: Any
) -> None:
    assert _request(anon, "  Student@Example.com ").status_code == 204
    assert len(mailer.sent) == 1 and mailer.sent[0]["to"] == STUDENT
    raw = _token_from(mailer.sent[0])
    assert raw in mailer.sent[0]["html"]
    stored = db.execute("SELECT token_hash FROM password_reset_tokens").fetchall()
    assert stored == [(token_hash(raw),)]  # the raw token never reaches the DB
    assert raw not in str(stored)

    assert anon.post("/api/auth/reset-password/check", json={"token": raw}).json() == {"valid": True}
    assert anon.post("/api/auth/reset-password/check", json={"token": "garbage"}).json() == {"valid": False}


def test_reset_sets_password_and_signs_out_old_sessions(
    app: Any, client: Any, anon: Any, mailer: RecordingMailer, db: Any
) -> None:
    from fastapi.testclient import TestClient

    assert client.get("/api/auth/me").status_code == 200  # signed in before the reset
    time.sleep(1.1)  # JWT iat has whole-second precision
    _request(anon, STUDENT)
    raw = _token_from(mailer.sent[-1])

    short = anon.post("/api/auth/reset-password", json={"token": raw, "new_password": "short"})
    assert short.status_code == 422
    ok = anon.post("/api/auth/reset-password", json={"token": raw, "new_password": "brand-new-pass-1"})
    assert ok.status_code == 204

    assert client.get("/api/auth/me").status_code == 401  # old session signed out
    with TestClient(app) as c:
        assert c.post("/api/auth/login", json={"email": STUDENT, "password": PASSWORD}).status_code == 401
        assert c.post("/api/auth/login", json={"email": STUDENT, "password": "brand-new-pass-1"}).status_code == 200
        assert c.get("/api/auth/me").status_code == 200  # a session issued after the reset works

    again = anon.post("/api/auth/reset-password", json={"token": raw, "new_password": "another-pass-22"})
    assert again.status_code == 400 and again.json()["code"] == "invalid_token"  # single use


def test_expired_and_superseded_tokens_are_rejected(anon: Any, mailer: RecordingMailer, db: Any) -> None:
    _request(anon, STUDENT)
    first = _token_from(mailer.sent[-1])
    _request(anon, STUDENT)
    second = _token_from(mailer.sent[-1])
    assert anon.post("/api/auth/reset-password/check", json={"token": first}).json() == {"valid": False}
    assert anon.post("/api/auth/reset-password/check", json={"token": second}).json() == {"valid": True}

    db.execute("UPDATE password_reset_tokens SET expires_at = now() - interval '1 minute'")
    r = anon.post("/api/auth/reset-password", json={"token": second, "new_password": "brand-new-pass-1"})
    assert r.status_code == 400 and r.json()["code"] == "invalid_token"


def test_disabled_after_request_cannot_reset(anon: Any, mailer: RecordingMailer, db: Any) -> None:
    db.execute("UPDATE users SET is_active = true WHERE email = 'disabled@example.com'")
    try:
        _request(anon, "disabled@example.com")
        raw = _token_from(mailer.sent[-1])
    finally:
        db.execute("UPDATE users SET is_active = false WHERE email = 'disabled@example.com'")
    r = anon.post("/api/auth/reset-password", json={"token": raw, "new_password": "brand-new-pass-1"})
    assert r.status_code == 400


def test_requests_per_hour_are_capped(settings: Any, anon: Any, mailer: RecordingMailer, db: Any) -> None:
    limit = settings.password_reset_per_hour
    for _ in range(limit + 2):
        assert _request(anon, STUDENT).status_code == 204  # same answer when capped
    assert len(mailer.sent) == limit


def test_change_password_keeps_current_session(client: Any, db: Any) -> None:
    time.sleep(1.1)
    r = client.post("/api/auth/password", json={"current_password": PASSWORD, "new_password": "brand-new-pass-1"})
    assert r.status_code == 204
    assert client.get("/api/auth/me").status_code == 200  # cookie re-issued after the change


def test_email_template_escapes_name() -> None:
    subject, text, html = password_reset_email("<b>Lan</b>", "http://localhost:3100/reset-password?token=abc", 30)
    assert "Reset" in subject and "token=abc" in text and "30 minutes" in text
    assert "<b>Lan</b>" not in html and "&lt;b&gt;Lan&lt;/b&gt;" in html
