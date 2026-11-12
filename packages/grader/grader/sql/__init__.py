# packages/grader/grader/sql/__init__.py
"""SQL static checks (guard) and dialect preprocessing. sqlglot is imported lazily."""

from grader.sql.guard import BLOCKED_FUNCTIONS, SqlGuardError, check_sql
from grader.sql.preprocess import SqlPreprocessError, default_source_dialect, preprocess

__all__ = [
    "BLOCKED_FUNCTIONS",
    "SqlGuardError",
    "SqlPreprocessError",
    "check_sql",
    "default_source_dialect",
    "preprocess",
]
