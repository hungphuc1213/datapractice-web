# apps/api/tests/test_sync_db.py
"""scripts/sync_db.py against a real database (uses its own throwaway schema state)."""

from __future__ import annotations

import copy
from typing import Any

import pytest

from app.core.config import libpq_url

from .conftest import make_manifest, run_alembic


@pytest.fixture
def conn(database_url: str, seeded: Any) -> Any:
    """Connection to the test DB inside a transaction that is rolled back after the test."""
    import psycopg

    with psycopg.connect(libpq_url(database_url)) as c:
        c.execute("BEGIN")
        yield c
        c.rollback()


def _published(conn: Any) -> list[str]:
    return [r[0] for r in conn.execute("SELECT slug FROM problems WHERE is_published ORDER BY slug").fetchall()]


def test_second_sync_updates_in_place(conn: Any) -> None:
    import sync_db

    report = sync_db.apply_manifest(conn, make_manifest())
    assert report.inserted == []
    assert sorted(report.updated) == ["sql-001-revenue", "sql-002-anti-join", "sql-004-self-join", "sql-008-subquery"]
    assert conn.execute("SELECT count(*) FROM problems").fetchone()[0] == 5
    assert conn.execute("SELECT count(*) FROM problem_tests").fetchone()[0] == 10


def test_new_version_keeps_old_tests_and_moves_topic(conn: Any) -> None:
    import sync_db

    manifest = make_manifest()
    entry = manifest["problems"]["sql-004-self-join"]
    entry["version"] = "v2"
    entry["topic"] = "subqueries-and-ctes"
    sync_db.apply_manifest(conn, manifest)
    versions = conn.execute(
        "SELECT DISTINCT problem_version FROM problem_tests t JOIN problems p ON p.id = t.problem_id "
        "WHERE p.slug = 'sql-004-self-join' ORDER BY 1"
    ).fetchall()
    assert [v[0] for v in versions] == ["v1", "v2"]
    topic = conn.execute(
        "SELECT t.slug FROM problems p JOIN topics t ON t.id = p.topic_id WHERE p.slug = 'sql-004-self-join'"
    ).fetchone()[0]
    assert topic == "subqueries-and-ctes"


def test_missing_problem_and_topic_are_unpublished(conn: Any) -> None:
    import sync_db

    manifest = make_manifest()
    del manifest["problems"]["sql-008-subquery"]
    del manifest["topics"]["subqueries-and-ctes"]
    report = sync_db.apply_manifest(conn, manifest)
    assert report.unpublished_problems == ["sql-008-subquery"]
    assert report.unpublished_topics == ["subqueries-and-ctes"]
    assert "sql-008-subquery" not in _published(conn)


def test_only_mode_never_unpublishes(conn: Any) -> None:
    import sync_db

    manifest = make_manifest()
    del manifest["problems"]["sql-008-subquery"]
    report = sync_db.apply_manifest(conn, manifest, only=["sql-001-revenue"])
    assert report.updated == ["sql-001-revenue"] and report.unpublished_problems == []
    assert "sql-008-subquery" in _published(conn)


def test_unknown_topic_aborts_without_writing(conn: Any) -> None:
    import sync_db

    manifest = copy.deepcopy(make_manifest())
    manifest["problems"]["sql-001-revenue"]["topic"] = "no-such-topic"
    manifest["problems"]["sql-001-revenue"]["title"] = "SHOULD NOT BE WRITTEN"
    with pytest.raises(sync_db.SyncDbError, match="no-such-topic"):
        sync_db.apply_manifest(conn, manifest)
    title = conn.execute("SELECT title FROM problems WHERE slug = 'sql-001-revenue'").fetchone()[0]
    assert title != "SHOULD NOT BE WRITTEN"


def test_hidden_test_output_is_rejected_by_db(conn: Any, seeded: Any) -> None:
    import psycopg

    sub_id = conn.execute(
        "INSERT INTO submissions (user_id, problem_id, problem_version, mode, code) "
        "SELECT %s, id, 'v1', 'submit', 'SELECT 1' FROM problems WHERE slug = 'sql-001-revenue' RETURNING id",
        (seeded["student@example.com"],),
    ).fetchone()[0]
    with pytest.raises(psycopg.errors.CheckViolation):
        conn.execute(
            "INSERT INTO submission_test_results (submission_id, test_id, hidden, verdict, output) "
            "VALUES (%s, 'hidden_1', true, 'WA', '{\"rows\": []}')",
            (sub_id,),
        )


def test_libpq_url_accepts_api_url() -> None:
    import sync_db

    assert sync_db.libpq_url("postgresql+asyncpg://u:p@h:5432/db") == "postgresql://u:p@h:5432/db"
    assert sync_db.libpq_url("postgresql://u:p@h/db") == "postgresql://u:p@h/db"


def test_migration_downgrade_and_upgrade(database_url: str, seeded: Any) -> None:
    """Upgrade -> downgrade -> upgrade on a separate database (independent of the seeded one)."""
    import psycopg

    from .conftest import _admin_url

    other = database_url.rsplit("/", 1)[0] + "/practice_test_migrations"
    with psycopg.connect(_admin_url(database_url), autocommit=True) as admin:
        admin.execute("DROP DATABASE IF EXISTS practice_test_migrations WITH (FORCE)")
        admin.execute("CREATE DATABASE practice_test_migrations")
    try:
        run_alembic(other, "upgrade", "head")
        run_alembic(other, "downgrade", "base")
        run_alembic(other, "upgrade", "head")
        with psycopg.connect(libpq_url(other)) as c:
            tables = {
                r[0]
                for r in c.execute(
                    "SELECT tablename FROM pg_tables WHERE schemaname = 'public' AND tablename <> 'alembic_version'"
                ).fetchall()
            }
        assert tables == {
            "users",
            "topics",
            "problems",
            "problem_tests",
            "submissions",
            "submission_test_results",
            "user_problem_progress",
            "bookmarks",
        }
    finally:
        with psycopg.connect(_admin_url(database_url), autocommit=True) as admin:
            admin.execute("DROP DATABASE IF EXISTS practice_test_migrations WITH (FORCE)")


def test_table_column_order_is_preserved(conn: Any) -> None:
    """jsonb would sort keys (shorter first): the sandbox needs the declared column order (migration 0002)."""
    import sync_db

    manifest = make_manifest()
    manifest["problems"]["sql-001-revenue"]["tables_schema"] = {
        "merchants": {"merchant_id": "INTEGER", "merchant_name": "TEXT", "category": "TEXT"},
        "t": {"id": "INTEGER", "name": "TEXT"},
    }
    sync_db.apply_manifest(conn, manifest)
    raw = conn.execute("SELECT tables_schema::text FROM problems WHERE slug = 'sql-001-revenue'").fetchone()[0]
    assert raw.index("merchant_id") < raw.index("merchant_name") < raw.index("category")
