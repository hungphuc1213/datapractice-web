# apps/api/tests/test_account.py
"""Profile update, password change, per-problem notes, editorials, richer submission list."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url

from .conftest import PASSWORD


@pytest.fixture
def db(database_url: str) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM user_notes")
        yield conn
        conn.execute("DELETE FROM user_notes")
        conn.execute("UPDATE problems SET editorial_md = ''")
        conn.execute(
            "UPDATE users SET full_name = 'Student', display_name = '', name_confirmed_at = NULL "
            "WHERE email = 'student@example.com'"
        )


def test_update_display_name(client: Any, db: Any) -> None:
    r = client.patch("/api/auth/me", json={"full_name": "  Lan   Nguyen "})
    assert r.status_code == 200 and r.json()["full_name"] == "Lan Nguyen"
    assert client.get("/api/auth/me").json()["full_name"] == "Lan Nguyen"
    assert client.patch("/api/auth/me", json={"full_name": ""}).status_code == 422


def test_first_sign_in_name_prompt_and_display_name(client: Any, db: Any) -> None:
    me = client.get("/api/auth/me").json()
    assert me["name_confirmed"] is False and me["public_name"] == "Student"
    r = client.patch("/api/auth/me", json={"full_name": "Hứa Lý Thị Thảo", "display_name": ""}).json()
    assert r["name_confirmed"] is True and r["public_name"] == "Thảo H." and r["display_name"] == ""
    r = client.patch("/api/auth/me", json={"full_name": "Hứa Lý Thị Thảo", "display_name": "  Thảo   DA "}).json()
    assert r["display_name"] == "Thảo DA" and r["public_name"] == "Thảo DA"
    assert client.patch("/api/auth/me", json={"full_name": "X", "display_name": "x" * 41}).status_code == 422


def test_change_password(client: Any, app: Any, db: Any) -> None:
    from fastapi.testclient import TestClient

    r = client.post("/api/auth/password", json={"current_password": "wrong", "new_password": "new-password-1"})
    assert r.status_code == 400 and r.json()["code"] == "wrong_password"
    assert (
        client.post("/api/auth/password", json={"current_password": PASSWORD, "new_password": "short"}).status_code
        == 422
    )
    assert (
        client.post(
            "/api/auth/password", json={"current_password": PASSWORD, "new_password": "new-password-1"}
        ).status_code
        == 204
    )
    with TestClient(app) as c:
        assert (
            c.post("/api/auth/login", json={"email": "student@example.com", "password": "new-password-1"}).status_code
            == 200
        )
    # restore for the other tests
    client.post("/api/auth/password", json={"current_password": "new-password-1", "new_password": PASSWORD})


def test_oauth_accounts_have_no_password(client: Any, database_url: str) -> None:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("UPDATE users SET password_hash = '!oauth' WHERE email = 'disabled@example.com'")
    me = client.get("/api/auth/me").json()
    assert me["has_password"] is True and me["created_at"]


def test_notes_crud(client: Any, db: Any) -> None:
    assert client.get("/api/notes/sql-001-revenue").json()["body"] == ""
    r = client.put("/api/notes/sql-001-revenue", json={"body": "Filter in ON, not WHERE"})
    assert r.status_code == 200 and r.json()["updated_at"]
    items = client.get("/api/notes").json()
    assert [(n["problem_slug"], n["body"], n["topic_slug"]) for n in items] == [
        ("sql-001-revenue", "Filter in ON, not WHERE", "joins-and-unions")
    ]
    client.put("/api/notes/sql-001-revenue", json={"body": "   "})  # empty = delete
    assert client.get("/api/notes").json() == []
    assert client.put("/api/notes/sql-999-nope", json={"body": "x"}).status_code == 404


def test_notes_are_private(client: Any, app: Any, db: Any) -> None:
    from fastapi.testclient import TestClient

    client.put("/api/notes/sql-001-revenue", json={"body": "mine"})
    with TestClient(app) as admin:
        admin.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD})
        assert admin.get("/api/notes").json() == []
        assert admin.get("/api/notes/sql-001-revenue").json()["body"] == ""


def test_editorial_access_rules(client: Any, anon: Any, db: Any) -> None:
    assert client.get("/api/problems/sql-001-revenue/editorial").json()["code"] == "editorial_missing"
    db.execute(
        "UPDATE problems SET editorial_md = '## Approach\n\n1. Join.' WHERE slug IN ('sql-001-revenue', 'sql-008-subquery')"
    )
    r = client.get("/api/problems/sql-001-revenue/editorial")
    assert r.status_code == 200 and r.json()["editorial_md"].startswith("## Approach")
    assert client.get("/api/problems/sql-008-subquery/editorial").json()["code"] == "premium_required"
    anon.cookies.clear()
    assert anon.get("/api/problems/sql-001-revenue/editorial").status_code == 401
    assert client.get("/api/problems/sql-404/editorial").status_code == 404


def test_editorial_never_exposes_grading_internals(client: Any, db: Any) -> None:
    db.execute("UPDATE problems SET editorial_md = 'text' WHERE slug = 'sql-001-revenue'")
    body = client.get("/api/problems/sql-001-revenue/editorial").text
    for forbidden in ("hidden_1", "expected.arrow", "data_key", "checker_config"):
        assert forbidden not in body
