# apps/api/tests/test_analytics.py
"""GET /api/admin/analytics: admins only; every learner comes with nickname and public name."""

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
        before = conn.execute("SELECT full_name, display_name FROM users WHERE email = 'student@example.com'").fetchone()
        yield conn
        conn.execute("UPDATE users SET full_name = %s, display_name = %s WHERE email = 'student@example.com'", before)


@pytest.fixture
def admin(app: Any) -> Iterator[Any]:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        assert c.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD}).status_code == 200
        yield c


def learner(admin: Any) -> dict[str, Any]:
    r = admin.get("/api/admin/analytics", params={"period": "all"})
    assert r.status_code == 200, r.text
    rows = {x["email"]: x for x in r.json()["records"]["learners"]}
    assert "admin@example.com" not in rows and "disabled@example.com" not in rows
    return rows["student@example.com"]


def test_only_admins(client: Any, anon: Any) -> None:
    assert client.get("/api/admin/analytics").status_code == 403
    assert anon.get("/api/admin/analytics").status_code == 401


def test_nickname_of_each_learner(admin: Any, db: Any) -> None:
    db.execute("UPDATE users SET full_name = 'Hứa Lý Thảo', display_name = '  Mèo  Data ' WHERE email = 'student@example.com'")
    row = learner(admin)
    assert (row["name"], row["nickname"], row["public_name"]) == ("Hứa Lý Thảo", "Mèo Data", "Mèo Data")

    db.execute("UPDATE users SET display_name = '' WHERE email = 'student@example.com'")
    row = learner(admin)
    assert (row["nickname"], row["public_name"]) == (None, "Thảo H.")
