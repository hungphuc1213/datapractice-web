# apps/api/tests/test_avatar.py
"""Profile photo (2026-12-03): data URL upload, signature check, size cap, owner-only serving, removal."""

from __future__ import annotations

import base64
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url
from app.services import avatars

PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 64
JPEG = b"\xff\xd8\xff\xe0" + b"\x00" * 64
WEBP = b"RIFF\x24\x00\x00\x00WEBPVP8 " + b"\x00" * 64


def data_url(raw: bytes, mime: str = "image/png") -> str:
    return f"data:{mime};base64,{base64.b64encode(raw).decode()}"


@pytest.fixture
def db(database_url: str, seeded: dict[str, Any]) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM user_avatars")
        conn.execute("UPDATE users SET avatar_updated_at = NULL")
        yield conn
        conn.execute("DELETE FROM user_avatars")
        conn.execute("UPDATE users SET avatar_updated_at = NULL")


def test_sniff_uses_the_file_signature_not_the_claimed_type() -> None:
    assert avatars.sniff(PNG) == "image/png"
    assert avatars.sniff(JPEG) == "image/jpeg"
    assert avatars.sniff(WEBP) == "image/webp"
    assert avatars.sniff(b"<svg xmlns='http://www.w3.org/2000/svg'/>") is None
    assert avatars.sniff(b"GIF89a....") is None
    # A PNG declared as JPEG is stored as what it really is.
    assert avatars.decode(data_url(PNG, "image/jpeg"))[0] == "image/png"


def test_upload_serve_and_remove(client: Any, anon: Any, db: Any) -> None:
    assert client.get("/api/auth/me").json()["avatar_version"] is None
    assert client.get("/api/auth/me/avatar").status_code == 404

    r = client.put("/api/auth/me/avatar", json={"image": data_url(WEBP, "image/webp")})
    assert r.status_code == 200, r.text
    version = r.json()["avatar_version"]
    assert isinstance(version, int) and version > 0
    got = client.get(f"/api/auth/me/avatar?v={version}")
    assert got.status_code == 200 and got.content == WEBP
    assert got.headers["content-type"] == "image/webp"
    assert "private" in got.headers["cache-control"] and got.headers["x-content-type-options"] == "nosniff"

    # Replacing keeps one row; guests never get anyone's photo.
    assert client.put("/api/auth/me/avatar", json={"image": data_url(JPEG, "image/jpeg")}).status_code == 200
    assert db.execute("SELECT count(*) FROM user_avatars").fetchone()[0] == 1
    assert anon.get("/api/auth/me/avatar").status_code == 401

    r = client.delete("/api/auth/me/avatar")
    assert r.status_code == 200 and r.json()["avatar_version"] is None
    assert client.get("/api/auth/me/avatar").status_code == 404


def test_rejects_non_images_and_large_files(client: Any, db: Any) -> None:
    svg = data_url(b"<svg xmlns='http://www.w3.org/2000/svg'><script>alert(1)</script></svg>", "image/svg+xml")
    r = client.put("/api/auth/me/avatar", json={"image": svg})
    assert r.status_code == 422 and r.json()["code"] == "avatar_invalid"
    r = client.put("/api/auth/me/avatar", json={"image": "https://example.com/me.png"})
    assert r.status_code == 422
    big = data_url(PNG + b"\x00" * (avatars.MAX_BYTES + 1))
    r = client.put("/api/auth/me/avatar", json={"image": big})
    assert r.status_code in (413, 422)  # 413 from the service, or 422 when the JSON field cap triggers first
    assert db.execute("SELECT count(*) FROM user_avatars").fetchone()[0] == 0
