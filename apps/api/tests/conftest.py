# apps/api/tests/conftest.py
"""API test fixtures.

Needs a PostgreSQL server where the configured user may CREATE DATABASE: the compose `postgres`
service (user `practice`) is fine. The suite creates and drops its own database `practice_test`.

  TEST_DATABASE_URL  full URL of the test DB (default: DATABASE_URL with the db name -> practice_test).
                     Give each run its own name to run parts of the suite side by side.

Everything is skipped with a clear reason when the server is unreachable.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit, urlunsplit

import pytest

API_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = API_DIR.parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))  # sync_db

from app.core.config import Settings, get_settings, libpq_url  # noqa: E402

TEST_DB_NAME = "practice_test"
PASSWORD = "correct-horse-battery"


def _test_database_url() -> str:
    explicit = os.environ.get("TEST_DATABASE_URL")
    if explicit:
        return explicit
    base = os.environ.get("DATABASE_URL") or Settings().database_url
    parts = urlsplit(base)
    return urlunsplit(parts._replace(path=f"/{TEST_DB_NAME}"))


def _db_name(url: str) -> str:
    """Database of the URL. It is dropped and created again, so only names of test databases pass."""
    name = urlsplit(url).path.lstrip("/")
    if not re.fullmatch(r"[a-z0-9_]*test[a-z0-9_]*", name):
        raise pytest.UsageError(f"TEST_DATABASE_URL must name a test database (with 'test' in it), got {name!r}")
    return name


def _admin_url(test_url: str) -> str:
    parts = urlsplit(libpq_url(test_url))
    return urlunsplit(parts._replace(path="/postgres"))


def make_manifest() -> dict[str, Any]:
    """Small catalog: 2 published topics, 4 problems (sql-003 removed from the repo)."""

    def problem(slug: str, topic: str, difficulty: str, tags: list[str], published: bool = True) -> dict[str, Any]:
        return {
            "slug": slug,
            "version": "v1",
            "type": "sql",
            "title": f"Title of {slug}",
            "difficulty": difficulty,
            "topic": topic,
            "tags": tags,
            "statement_md": f"# {slug}",
            "starter": "SELECT",
            "checker_config": {
                "order_matters": False,
                "check_column_names": True,
                "float_tolerance": 1e-6,
                "null_equals_zero": False,
                "required_functions": [],
                "target_cells": [],
            },
            "tables_schema": {"t": {"id": "INTEGER", "name": "TEXT"}},
            "visible_data_key": f"problems/{slug}/v1/visible/",
            "timeout_s": 5,
            "is_published": published,
            "tests": [
                {
                    "test_id": "visible",
                    "hidden": False,
                    "weight": 1,
                    "ord": 0,
                    "data_key": f"problems/{slug}/v1/tests/visible/input/",
                    "expected_key": f"problems/{slug}/v1/tests/visible/expected.arrow",
                },
                {
                    "test_id": "hidden_1",
                    "hidden": True,
                    "weight": 2,
                    "ord": 1,
                    "data_key": f"problems/{slug}/v1/tests/hidden_1/input/",
                    "expected_key": f"problems/{slug}/v1/tests/hidden_1/expected.arrow",
                },
            ],
            "tests_info": [
                {"test_id": "visible", "hidden": False, "checks": [{"kind": "rule", "en": "Keep every row", "vi": ""}]},
                {"test_id": "hidden_1", "hidden": True, "checks": [{"kind": "trap", "en": "Uses INNER JOIN", "vi": "Dùng INNER JOIN"}]},
            ],
        }

    return {
        "schema_version": 2,
        "topics": {
            "joins-and-unions": {
                "slug": "joins-and-unions",
                "title": "Joins & Unions",
                "order": 1,
                "description": "JOIN and UNION",
                "lesson_md": "# Joins\n\nINNER JOIN keeps matching rows.",
                "lesson_md_vi": "# Joins (VI)\n\nINNER JOIN giữ các dòng khớp.",
                "quizzes": [
                    {
                        "slug": "joins-basics",
                        "title": "Join basics",
                        "title_vi": "Join cơ bản",
                        "questions": [
                            {
                                "prompt": "Which join keeps unmatched left rows?",
                                "prompt_vi": "JOIN nào giữ dòng bên trái không khớp?",
                                "options": ["INNER", "LEFT"],
                                "options_vi": ["INNER", "LEFT"],
                                "answer": 1,
                                "explanation": "LEFT JOIN keeps every left row.",
                                "explanation_vi": "LEFT JOIN giữ mọi dòng bên trái.",
                            },
                            {
                                "prompt": "UNION removes duplicates?",
                                "prompt_vi": "UNION có bỏ trùng không?",
                                "options": ["Yes", "No"],
                                "options_vi": ["Có", "Không"],
                                "answer": 0,
                                "explanation": "UNION de-duplicates, UNION ALL does not.",
                                "explanation_vi": "UNION bỏ trùng, UNION ALL thì không.",
                            },
                        ],
                    }
                ],
            },
            "subqueries-and-ctes": {
                "slug": "subqueries-and-ctes",
                "title": "Subqueries & CTEs",
                "order": 2,
                "description": "",
                "quizzes": [
                    {
                        "slug": "cte-basics",
                        "title": "CTE basics",
                        "questions": [
                            {"prompt": "WITH starts a CTE?", "options": ["Yes", "No"], "answer": 0, "explanation": "Yes."}
                        ],
                    }
                ],
            },
        },
        "problems": {
            "sql-001-revenue": problem("sql-001-revenue", "joins-and-unions", "easy", ["inner-join", "group-by"]),
            "sql-002-anti-join": problem("sql-002-anti-join", "joins-and-unions", "easy", ["left-join"]),
            "sql-003-removed": problem("sql-003-removed", "joins-and-unions", "medium", ["x"], published=False),
            "sql-004-self-join": problem("sql-004-self-join", "joins-and-unions", "medium", ["self-join"]),
            "sql-008-subquery": problem("sql-008-subquery", "subqueries-and-ctes", "hard", ["cte"]),
        },
    }


@pytest.fixture(scope="session")
def database_url() -> Iterator[str]:
    psycopg = pytest.importorskip("psycopg")
    pytest.importorskip("alembic")
    url = _test_database_url()
    name = _db_name(url)
    try:
        with psycopg.connect(_admin_url(url), autocommit=True, connect_timeout=3) as admin:
            admin.execute(f"DROP DATABASE IF EXISTS {name} WITH (FORCE)")
            admin.execute(f"CREATE DATABASE {name}")
    except psycopg.OperationalError as exc:
        pytest.skip(
            f"PostgreSQL not reachable for API tests ({str(exc).strip().splitlines()[0]}); "
            "run `docker compose up -d postgres` or set TEST_DATABASE_URL"
        )
    run_alembic(url, "upgrade", "head")
    yield url
    with psycopg.connect(_admin_url(url), autocommit=True) as admin:
        admin.execute(f"DROP DATABASE IF EXISTS {name} WITH (FORCE)")


def run_alembic(url: str, command_name: str, revision: str) -> None:
    from alembic import command
    from alembic.config import Config

    cfg = Config(str(API_DIR / "alembic.ini"))
    cfg.set_main_option("script_location", str(API_DIR / "alembic"))
    cfg.cmd_opts = argparse.Namespace(x=[f"url={url}"])
    getattr(command, command_name)(cfg, revision)


@pytest.fixture(scope="session")
def seeded(database_url: str) -> dict[str, Any]:
    """Catalog from make_manifest() + a student, an admin and a disabled user."""
    import psycopg
    import sync_db

    from app.core.security import hash_password

    with psycopg.connect(libpq_url(database_url)) as conn:
        # First sync with sql-003 still in the repo, second sync after it was removed.
        first = make_manifest()
        first["problems"]["sql-003-removed"]["is_published"] = True
        sync_db.apply_manifest(conn, first)
        sync_db.apply_manifest(conn, make_manifest())
        ids: dict[str, Any] = {}
        for email, role, active in (
            ("student@example.com", "student", True),
            ("admin@example.com", "admin", True),
            ("disabled@example.com", "student", False),
        ):
            ids[email] = conn.execute(
                "INSERT INTO users (email, password_hash, full_name, role, is_active) VALUES (%s, %s, %s, %s, %s) "
                "RETURNING id",
                (email, hash_password(PASSWORD), email.split("@")[0].title(), role, active),
            ).fetchone()[0]
        # The student solved sql-001 and attempted sql-002.
        for slug, status, score in (("sql-001-revenue", "solved", 100.0), ("sql-002-anti-join", "attempted", 33.3)):
            conn.execute(
                "INSERT INTO user_problem_progress (user_id, problem_id, status, best_score, attempts) "
                "SELECT %s, id, %s, %s, 1 FROM problems WHERE slug = %s",
                (ids["student@example.com"], status, score, slug),
            )
    return ids


@pytest.fixture(scope="session")
def public_dir(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Fake public bucket with the visible data of sql-001 (300 rows -> truncated at 200)."""
    root = tmp_path_factory.mktemp("practice-public")
    visible = root / "problems" / "sql-001-revenue" / "v1" / "visible"
    visible.mkdir(parents=True)
    rows = "".join(f"{i},Name {i}\n" if i % 10 else f"{i},\n" for i in range(1, 301))
    (visible / "t.csv").write_text("id,name\n" + rows, encoding="utf-8")
    (visible / "expected.csv").write_text("category,total\nF&B,10\nBooks,\n", encoding="utf-8")
    return root


@pytest.fixture(scope="session")
def settings(database_url: str, public_dir: Path) -> Settings:
    return Settings(
        database_url=database_url,
        jwt_secret="test-secret-test-secret-test-secret",
        public_data_dir=str(public_dir),
        free_topics=["joins-and-unions"],  # subqueries-and-ctes is Premium in the tests
        # Settings also read the repo .env: pin what a public deployment sets there (HTTPS-only cookies,
        # OAuth apps, public URL), otherwise the http://testserver client never keeps its session cookie.
        cookie_secure=False,
        db_null_pool=True,
        premium_job_minutes=0,  # the Premium reminder job is called directly in test_premium_lifecycle.py
        public_base_url="http://localhost:3100",
        google_client_id=None,
        google_client_secret=None,
        github_client_id=None,
        github_client_secret=None,
    )


@pytest.fixture(scope="session")
def app(settings: Settings, seeded: dict[str, Any]) -> Any:
    from app.main import create_app
    from app.services.storage import LocalPublicStorage, get_public_storage

    application = create_app(settings)
    application.dependency_overrides[get_settings] = lambda: settings
    application.dependency_overrides[get_public_storage] = lambda: LocalPublicStorage(Path(settings.public_data_dir))
    return application


@pytest.fixture(scope="session")
def anon(app: Any) -> Iterator[Any]:
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        yield client


@pytest.fixture
def client(app: Any) -> Iterator[Any]:
    """Client signed in as the student (fresh cookie jar per test)."""
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        r = c.post("/api/auth/login", json={"email": "student@example.com", "password": PASSWORD})
        assert r.status_code == 200, r.text
        yield c
