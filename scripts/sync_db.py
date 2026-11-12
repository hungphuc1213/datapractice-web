# scripts/sync_db.py
"""Upsert build/manifest.json into the app database (architecture §4.1 step 6-7).

Used by `scripts/sync_problems.py --db` and by the API test suite. Depends only on psycopg (no
FastAPI), so CI can run it. Everything happens in ONE transaction: either the whole catalog is
updated or nothing is.

  topics         upsert by slug (title, description, ord); topics missing from the manifest -> unpublished
  problems       upsert by slug (version, topic, statement, starter, checker_config, ...);
                 entries marked is_published=false, or missing from the manifest -> unpublished
  problem_tests  insert the tests of each problem's current version (older versions are kept so
                 old submissions still resolve their tests)

Rows are never deleted (submission history references them).
"""

from __future__ import annotations

import os
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

UPSERT_TOPIC_SQL = """
INSERT INTO topics (slug, title, description, ord, is_published, synced_at)
VALUES (%(slug)s, %(title)s, %(description)s, %(order)s, true, now())
ON CONFLICT (slug) DO UPDATE SET
    title = EXCLUDED.title,
    description = EXCLUDED.description,
    ord = EXCLUDED.ord,
    is_published = true,
    synced_at = now()
RETURNING id
"""

UNPUBLISH_MISSING_TOPICS_SQL = """
UPDATE topics SET is_published = false, synced_at = now()
WHERE is_published AND NOT (slug = ANY(%(slugs)s))
RETURNING slug
"""

UPSERT_PROBLEM_SQL = """
INSERT INTO problems (slug, version, topic_id, type, title, difficulty, tags, statement_md, starter,
                      checker_config, tables_schema, visible_data_key, timeout_s, is_published, synced_at)
VALUES (%(slug)s, %(version)s, %(topic_id)s, %(type)s, %(title)s, %(difficulty)s, %(tags)s, %(statement_md)s,
        %(starter)s, %(checker_config)s, %(tables_schema)s, %(visible_data_key)s, %(timeout_s)s, true, now())
ON CONFLICT (slug) DO UPDATE SET
    version = EXCLUDED.version,
    topic_id = EXCLUDED.topic_id,
    type = EXCLUDED.type,
    title = EXCLUDED.title,
    difficulty = EXCLUDED.difficulty,
    tags = EXCLUDED.tags,
    statement_md = EXCLUDED.statement_md,
    starter = EXCLUDED.starter,
    checker_config = EXCLUDED.checker_config,
    tables_schema = EXCLUDED.tables_schema,
    visible_data_key = EXCLUDED.visible_data_key,
    timeout_s = EXCLUDED.timeout_s,
    is_published = true,
    synced_at = now()
RETURNING id, (xmax = 0) AS inserted
"""

UPSERT_TEST_SQL = """
INSERT INTO problem_tests (problem_id, problem_version, test_id, hidden, weight, ord, data_key, expected_key)
VALUES (%(problem_id)s, %(problem_version)s, %(test_id)s, %(hidden)s, %(weight)s, %(ord)s,
        %(data_key)s, %(expected_key)s)
ON CONFLICT (problem_id, problem_version, test_id) DO UPDATE SET
    hidden = EXCLUDED.hidden,
    weight = EXCLUDED.weight,
    ord = EXCLUDED.ord,
    data_key = EXCLUDED.data_key,
    expected_key = EXCLUDED.expected_key
"""

UNPUBLISH_PROBLEMS_SQL = """
UPDATE problems SET is_published = false, synced_at = now()
WHERE is_published AND slug = ANY(%(slugs)s)
RETURNING slug
"""

UNPUBLISH_MISSING_PROBLEMS_SQL = """
UPDATE problems SET is_published = false, synced_at = now()
WHERE is_published AND NOT (slug = ANY(%(slugs)s))
RETURNING slug
"""


class SyncDbError(Exception):
    """The manifest cannot be applied (nothing was written)."""


@dataclass
class SyncDbReport:
    topics: int = 0
    inserted: list[str] = field(default_factory=list)
    updated: list[str] = field(default_factory=list)
    tests: int = 0
    unpublished_topics: list[str] = field(default_factory=list)
    unpublished_problems: list[str] = field(default_factory=list)

    def summary(self) -> str:
        return (
            f"db: {self.topics} topic(s), {len(self.inserted)} problem(s) inserted, {len(self.updated)} updated, "
            f"{self.tests} test row(s); unpublished topics: {', '.join(self.unpublished_topics) or '-'}; "
            f"unpublished problems: {', '.join(self.unpublished_problems) or '-'}"
        )


def libpq_url(database_url: str) -> str:
    """Accept the API's SQLAlchemy URL (postgresql+asyncpg://...) or a plain libpq URL."""
    for prefix in ("postgresql+asyncpg://", "postgresql+psycopg://", "postgres://"):
        if database_url.startswith(prefix):
            return "postgresql://" + database_url[len(prefix) :]
    return database_url


def database_url_from_env(repo_root: Path) -> str | None:
    """DATABASE_URL from the environment, else from <repo>/.env (simple KEY=VALUE lines)."""
    value = os.environ.get("DATABASE_URL")
    if value:
        return value
    env_file = repo_root / ".env"
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            key, sep, val = line.strip().partition("=")
            if sep and key.strip() == "DATABASE_URL" and not line.lstrip().startswith("#"):
                return val.strip().strip('"').strip("'")
    return None


def _validate(manifest: Mapping[str, Any], only: set[str] | None) -> None:
    topics = manifest.get("topics") or {}
    if not topics:
        raise SyncDbError("manifest has no topics; rebuild it with scripts/sync_problems.py")
    for slug, entry in (manifest.get("problems") or {}).items():
        if only is not None and slug not in only:
            continue
        if entry.get("is_published", True) and entry.get("topic") not in topics:
            raise SyncDbError(f"{slug}: topic {entry.get('topic')!r} is not in the manifest's topics")


def apply_manifest(conn: Any, manifest: Mapping[str, Any], *, only: Iterable[str] | None = None) -> SyncDbReport:
    """Apply the manifest on an open psycopg connection, in one transaction.

    `only`: restrict problem upserts to these slugs; then nothing is unpublished (partial sync).
    """
    from psycopg.types.json import Jsonb

    only_set = set(only) if only is not None else None
    _validate(manifest, only_set)
    report = SyncDbReport()
    topics: Mapping[str, Mapping[str, Any]] = manifest["topics"]
    problems: Mapping[str, Mapping[str, Any]] = manifest.get("problems") or {}

    with conn.transaction(), conn.cursor() as cur:
        topic_ids: dict[str, int] = {}
        for slug, topic in topics.items():
            cur.execute(UPSERT_TOPIC_SQL, {**topic, "slug": slug, "description": topic.get("description", "")})
            topic_ids[slug] = cur.fetchone()[0]
        report.topics = len(topic_ids)

        removed: list[str] = []
        for slug, entry in problems.items():
            if only_set is not None and slug not in only_set:
                continue
            if not entry.get("is_published", True):
                removed.append(slug)
                continue
            params = {
                key: entry[key]
                for key in (
                    "version", "type", "title", "difficulty", "statement_md", "starter", "visible_data_key", "timeout_s",
                )
            }
            params.update(
                slug=slug,
                topic_id=topic_ids[entry["topic"]],
                tags=list(entry.get("tags") or []),
                checker_config=Jsonb(entry["checker_config"]),
                tables_schema=Jsonb(entry.get("tables_schema") or {}),
            )
            cur.execute(UPSERT_PROBLEM_SQL, params)
            problem_id, inserted = cur.fetchone()
            (report.inserted if inserted else report.updated).append(slug)
            for test in entry.get("tests") or []:
                cur.execute(UPSERT_TEST_SQL, {**test, "problem_id": problem_id, "problem_version": entry["version"]})
                report.tests += 1

        if removed:
            cur.execute(UNPUBLISH_PROBLEMS_SQL, {"slugs": removed})
            report.unpublished_problems += [r[0] for r in cur.fetchall()]
        if only_set is None:
            published = [s for s, e in problems.items() if e.get("is_published", True)]
            cur.execute(UNPUBLISH_MISSING_PROBLEMS_SQL, {"slugs": published})
            report.unpublished_problems += [r[0] for r in cur.fetchall()]
            cur.execute(UNPUBLISH_MISSING_TOPICS_SQL, {"slugs": list(topics)})
            report.unpublished_topics = [r[0] for r in cur.fetchall()]
    return report


def sync_database(manifest: Mapping[str, Any], database_url: str, *, only: Iterable[str] | None = None) -> SyncDbReport:
    import psycopg

    try:
        with psycopg.connect(libpq_url(database_url)) as conn:
            return apply_manifest(conn, manifest, only=only)
    except psycopg.errors.UndefinedTable as exc:
        raise SyncDbError(
            "tables are missing: run the migrations first (cd apps/api && alembic upgrade head)"
        ) from exc
    except psycopg.OperationalError as exc:
        raise SyncDbError(f"cannot connect to the database: {str(exc).strip().splitlines()[0]}") from exc
