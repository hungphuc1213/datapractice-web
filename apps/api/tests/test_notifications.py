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


def test_admins_are_told_about_learner_discussion(client: Any, admin: Any, clean: None) -> None:
    def feed() -> list[tuple[str, str]]:
        return [(i["kind"], i["title"]) for i in admin.get("/api/notifications").json()["items"]]

    post = client.post("/api/discuss/posts", json={"category": "idea", "title": "Dark mode", "body": "please"}).json()
    item = admin.get("/api/notifications").json()["items"][0]
    assert item["title"] == "Student đăng thảo luận mới: “Dark mode”" and item["body"] == "please"
    assert item["link"] == f"/discuss/{post['id']}" and item["read"] is False
    client.post(f"/api/discuss/posts/{post['id']}/comments", json={"body": "Any news?"})
    assert feed()[0] == ("system", "Student bình luận trong “Dark mode”")
    assert client.get("/api/notifications").json()["unread"] == 0  # learners get none of this

    # On the admin's own post the learner's comment gives one notification (the reply), not two.
    mine = admin.post("/api/discuss/posts", json={"category": "idea", "title": "Roadmap", "body": "x"}).json()
    client.post(f"/api/discuss/posts/{mine['id']}/comments", json={"body": "Nice"})
    assert len(feed()) == 3 and feed()[0][0] == "reply"

    r = client.post("/api/topics/joins-and-unions/lesson/comments", json={"body": "Unclear part"})
    assert r.status_code == 201
    item = admin.get("/api/notifications").json()["items"][0]
    assert "bình luận trong bài học" in item["title"] and item["link"] == "/lessons/joins-and-unions"
    # Admins' own posts and comments are not announced to admins.
    before = len(feed())
    admin.post("/api/topics/joins-and-unions/lesson/comments", json={"body": "Fixed"})
    admin.post(f"/api/discuss/posts/{post['id']}/comments", json={"body": "Soon"})
    assert len(feed()) == before


def test_notifications_require_login(anon: Any) -> None:
    anon.cookies.clear()
    assert anon.get("/api/notifications").status_code == 401
