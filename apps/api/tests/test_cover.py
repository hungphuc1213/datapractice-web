# apps/api/tests/test_cover.py
"""Profile cover (2026-12-07): drawn template or uploaded image, owner-only serving, template resets the upload."""

from __future__ import annotations

import base64
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url
from app.services import covers

WEBP = b"RIFF\x24\x00\x00\x00WEBPVP8 " + b"\x00" * 64


def data_url(raw: bytes, mime: str = "image/webp") -> str:
    return f"data:{mime};base64,{base64.b64encode(raw).decode()}"


@pytest.fixture
def db(database_url: str, seeded: dict[str, Any]) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM user_covers")
        conn.execute("UPDATE users SET cover_updated_at = NULL, cover_template = 'mountains'")
        yield conn
        conn.execute("DELETE FROM user_covers")
        conn.execute("UPDATE users SET cover_updated_at = NULL, cover_template = 'mountains'")


def test_default_template_then_upload_then_template_resets(client: Any, anon: Any, db: Any) -> None:
    me = client.get("/api/auth/me").json()
    assert me["cover_template"] == "mountains" and me["cover_version"] is None

    r = client.put("/api/auth/me/cover", json={"image": data_url(WEBP)})
    assert r.status_code == 200, r.text
    version = r.json()["cover_version"]
    got = client.get(f"/api/auth/me/cover?v={version}")
    assert got.status_code == 200 and got.content == WEBP and got.headers["content-type"] == "image/webp"
    assert anon.get("/api/auth/me/cover").status_code == 401

    r = client.put("/api/auth/me/cover-template", json={"template": "aurora"})
    assert r.status_code == 200
    assert r.json()["cover_template"] == "aurora" and r.json()["cover_version"] is None
    assert db.execute("SELECT count(*) FROM user_covers").fetchone()[0] == 0
    assert client.get("/api/auth/me/cover").status_code == 404


def test_cover_validation(client: Any, db: Any) -> None:
    assert client.put("/api/auth/me/cover-template", json={"template": "space-cats"}).status_code == 422
    svg = data_url(b"<svg xmlns='http://www.w3.org/2000/svg'/>", "image/svg+xml")
    r = client.put("/api/auth/me/cover", json={"image": svg})
    assert r.status_code == 422 and r.json()["code"] == "cover_invalid"
    big = data_url(WEBP + b"\x00" * (covers.MAX_BYTES + 1))
    r = client.put("/api/auth/me/cover", json={"image": big})
    assert r.status_code == 413 and r.json()["code"] == "cover_too_large"
    # Every template the web offers is accepted by the database check.
    for name in covers.TEMPLATES:
        assert client.put("/api/auth/me/cover-template", json={"template": name}).status_code == 200
