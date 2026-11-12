# packages/grader/grader/sql/preprocess.py
"""Dialect hook (architecture §7, decision: learners write PostgreSQL).

`preprocess(sql, source_dialect)` returns PostgreSQL SQL:
  - 'postgres' -> identity (the default: problems, solutions and the engine are PostgreSQL)
  - 'bigquery' -> sqlglot.transpile(read='bigquery', write='postgres'); any failure => CE
The source dialect defaults to env SQL_SOURCE_DIALECT, else 'postgres'.
"""

from __future__ import annotations

import os

from grader.runners import UserCompileError

DEFAULT_DIALECT = "postgres"
SUPPORTED_SOURCE_DIALECTS: frozenset[str] = frozenset({"postgres", "bigquery"})
ENV_VAR = "SQL_SOURCE_DIALECT"
# Accepted spellings for the default dialect (env values, CLI flags).
_ALIASES: dict[str, str] = {"postgresql": "postgres", "pg": "postgres"}


class SqlPreprocessError(UserCompileError):
    """Transpiling the learner's SQL failed => CE."""


def default_source_dialect() -> str:
    """Source dialect from env SQL_SOURCE_DIALECT (case-insensitive), default 'postgres'."""
    value = os.environ.get(ENV_VAR, "").strip().lower()
    return _ALIASES.get(value, value) or DEFAULT_DIALECT


def resolve_source_dialect(source_dialect: str | None) -> str:
    """Return a supported dialect name; raise ValueError (configuration error, not CE) otherwise."""
    dialect = (source_dialect or default_source_dialect()).strip().lower()
    dialect = _ALIASES.get(dialect, dialect)
    if dialect not in SUPPORTED_SOURCE_DIALECTS:
        raise ValueError(
            f"unsupported SQL source dialect {dialect!r}; expected one of {sorted(SUPPORTED_SOURCE_DIALECTS)}"
        )
    return dialect


def preprocess(sql: str, source_dialect: str | None = None) -> str:
    """Convert learner SQL written in `source_dialect` to PostgreSQL."""
    dialect = resolve_source_dialect(source_dialect)
    if dialect == DEFAULT_DIALECT:
        return sql

    import sqlglot
    from sqlglot.errors import ErrorLevel, SqlglotError

    try:
        out = sqlglot.transpile(sql, read=dialect, write=DEFAULT_DIALECT, unsupported_level=ErrorLevel.RAISE)
    except SqlglotError as exc:
        message = str(exc).strip().splitlines()[0] if str(exc).strip() else type(exc).__name__
        raise SqlPreprocessError(f"Could not convert {dialect} SQL to PostgreSQL: {message}") from exc
    statements = [s for s in out if s.strip()]
    if len(statements) != 1:
        raise SqlPreprocessError(f"Write exactly one statement (found {len(statements)}).")
    return str(statements[0])
