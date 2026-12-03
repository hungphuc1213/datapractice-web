# apps/api/tests/test_access.py
"""Guests browse the catalog; free learners solve free topics only; Premium / admins solve everything."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url

from .conftest import PASSWORD


@pytest.fixture
def plan(database_url: str) -> Iterator[Any]:
    """Set the student's plan; restored to free afterwards."""
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:

        def set_plan(name: str, until: dt.datetime | None = None) -> None:
            conn.execute(
                "UPDATE users SET plan = %s, premium_until = %s WHERE email = 'student@example.com'", (name, until)
            )

        yield set_plan
        set_plan("free")


def test_guest_can_browse_catalog_with_access_labels(anon: Any) -> None:
    anon.cookies.clear()
    topics = {t["slug"]: t for t in anon.get("/api/topics").json()}
    assert topics["joins-and-unions"]["access"] == "free"
    assert topics["subqueries-and-ctes"]["access"] == "premium"
    assert all(t["solved_count"] == 0 for t in topics.values())
    problems = anon.get("/api/problems").json()
    assert {p["slug"]: p["access"] for p in problems}["sql-008-subquery"] == "premium"
    assert all(p["status"] == "todo" for p in problems)
    assert anon.get("/api/topics/joins-and-unions").status_code == 200


def test_guest_can_read_free_problems_but_not_submit(anon: Any) -> None:
    # UI audit 2026-12-03: guests see the statement + sample data of free problems; Run / Submit need an account.
    anon.cookies.clear()
    r = anon.get("/api/problems/sql-001-revenue")
    assert r.status_code == 200
    body = r.json()
    assert body["accepted_code"] is None and body["timer"] is None and body["status"] == "todo"
    assert anon.get("/api/problems/sql-008-subquery").status_code == 401  # Premium: sign in first
    assert anon.get("/api/problems/sql-008-subquery/visible-data").status_code == 401
    r = anon.post("/api/submissions", json={"problem_slug": "sql-001-revenue", "code": "SELECT 1", "mode": "run"})
    assert r.status_code == 401
    assert anon.get("/api/problems/sql-001-revenue/editorial").status_code == 401


def test_free_learner_is_blocked_from_premium_topics(client: Any, plan: Any) -> None:
    assert client.get("/api/problems/sql-001-revenue").status_code == 200
    r = client.get("/api/problems/sql-008-subquery")
    assert r.status_code == 403 and r.json()["code"] == "premium_required"
    assert client.get("/api/problems/sql-008-subquery/visible-data").json()["code"] == "premium_required"
    r = client.post("/api/submissions", json={"problem_slug": "sql-008-subquery", "code": "SELECT 1", "mode": "run"})
    assert r.status_code == 403 and r.json()["code"] == "premium_required"
    me = client.get("/api/auth/me").json()
    assert me["plan"] == "free" and me["has_premium"] is False


def test_premium_learner_and_expiry(client: Any, plan: Any) -> None:
    plan("premium", dt.datetime.now(dt.UTC) + dt.timedelta(days=30))
    assert client.get("/api/problems/sql-008-subquery").status_code == 200
    assert client.get("/api/auth/me").json()["has_premium"] is True
    plan("premium", dt.datetime.now(dt.UTC) - dt.timedelta(days=1))  # expired
    assert client.get("/api/problems/sql-008-subquery").status_code == 403
    plan("premium", None)  # no expiry
    assert client.get("/api/problems/sql-008-subquery").status_code == 200


def test_admin_has_everything(app: Any) -> None:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        c.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD})
        assert c.get("/api/problems/sql-008-subquery").status_code == 200
        assert c.get("/api/auth/me").json()["has_premium"] is True


def test_oauth_providers_disabled_by_default(anon: Any) -> None:
    assert anon.get("/api/auth/providers").json() == {"google": False, "github": False}
    assert anon.get("/api/auth/oauth/google/start", follow_redirects=False).status_code == 404


def test_oauth_state_round_trip() -> None:
    from app.core.config import Settings
    from app.services import oauth

    s = Settings(jwt_secret="x" * 32, github_client_id="id", github_client_secret="sec")
    state, cookie = oauth.make_state("github", "/courses/sql-for-data-analysis", s)
    assert oauth.check_state("github", state, cookie, s) == "/courses/sql-for-data-analysis"
    assert "client_id=id" in oauth.authorize_url("github", state, s)
    for bad in [("github", "other", cookie), ("google", state, cookie), ("github", state, None)]:
        with pytest.raises(oauth.OAuthError):
            oauth.check_state(bad[0], bad[1], bad[2], s)
    _, evil = oauth.make_state("github", "//evil.example.com", s)
    assert (
        oauth.check_state("github", oauth.jwt.decode(evil, s.jwt_secret, algorithms=["HS256"])["s"], evil, s)
        == "/courses"
    )


def test_oauth_callback_creates_account(
    anon: Any, app: Any, settings: Any, monkeypatch: Any, database_url: str
) -> None:
    from app.services import oauth

    monkeypatch.setattr(settings, "google_client_id", "id")
    monkeypatch.setattr(settings, "google_client_secret", "secret")

    async def fake_profile(provider: str, code: str, s: Any) -> oauth.Profile:
        return oauth.Profile(email="new.learner@example.com", name="New Learner")

    monkeypatch.setattr(oauth, "fetch_profile", fake_profile)
    anon.cookies.clear()
    start = anon.get("/api/auth/oauth/google/start?next=/store", follow_redirects=False)
    assert start.status_code == 307 and start.headers["location"].startswith("https://accounts.google.com/")
    state = start.headers["location"].split("state=")[1].split("&")[0]
    r = anon.get(f"/api/auth/oauth/google/callback?code=abc&state={state}", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/store"
    me = anon.get("/api/auth/me").json()
    assert me["email"] == "new.learner@example.com" and me["plan"] == "free"
    bad = anon.get("/api/auth/oauth/google/callback?code=abc&state=wrong", follow_redirects=False)
    assert bad.headers["location"] == "/login?error=oauth_failed"
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM users WHERE email = 'new.learner@example.com'")
    anon.cookies.clear()
