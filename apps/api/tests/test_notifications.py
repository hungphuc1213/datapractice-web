# apps/api/tests/test_notifications.py
"""Announcements notify every active learner; replies notify the post author."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url

from .conftest import PASSWORD


@pytest.fixture
def clean(database_url: str) -> Iterator[None]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM notifications")
        conn.execute("DELETE FROM discuss_posts")
        yield
        conn.execute("DELETE FROM notifications")
        conn.execute("DELETE FROM discuss_posts")


@pytest.fixture
def admin(app: Any) -> Iterator[Any]:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        c.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD})
        yield c


def test_announcement_and_reply_notifications(client: Any, admin: Any, clean: None) -> None:
    assert client.get("/api/notifications").json() == {"items": [], "unread": 0}
    admin.post("/api/discuss/posts", json={"category": "announcement", "title": "Window functions live", "body": "Go!"})
    feed = client.get("/api/notifications").json()
    assert feed["unread"] == 1 and feed["items"][0]["kind"] == "announcement"
    assert feed["items"][0]["link"].startswith("/discuss/")
    assert admin.get("/api/notifications").json()["unread"] == 0  # not to the author

    post = client.post("/api/discuss/posts", json={"category": "idea", "title": "Dark mode", "body": "please"}).json()
    admin.post(f"/api/discuss/posts/{post['id']}/comments", json={"body": "Done!"})
    client.post(f"/api/discuss/posts/{post['id']}/comments", json={"body": "Thanks"})  # own post: no notification
    feed = client.get("/api/notifications").json()
    assert feed["unread"] == 2 and feed["items"][0]["kind"] == "reply"

    first = feed["items"][0]["id"]
    assert client.post(f"/api/notifications/{first}/read").status_code == 204
    assert client.get("/api/notifications").json()["unread"] == 1
    assert client.post("/api/notifications/read-all").status_code == 204
    assert client.get("/api/notifications").json()["unread"] == 0
    assert admin.post(f"/api/notifications/{first}/read").status_code == 404  # someone else's


def test_notifications_require_login(anon: Any) -> None:
    anon.cookies.clear()
    assert anon.get("/api/notifications").status_code == 401
