# packages/grader/grader/sql/guard.py
"""Static SQL guard (architecture §3, §7): exactly one read-only query, PostgreSQL dialect.

Rules, checked on the sqlglot AST:
  - exactly one statement (a trailing semicolon is fine)
  - root is SELECT (incl. WITH ... SELECT) or a set operation (UNION / INTERSECT / EXCEPT),
    optionally wrapped in parentheses
  - no DDL / DML / COPY / SET / CALL / DO / LISTEN / VACUUM ... anywhere in the tree
  - no functions that touch files, large objects, other databases, server settings or that
    execute SQL strings (pg_read_file, lo_import, dblink, set_config, query_to_xml, ...)
  - no file paths used as table names

This is defense in depth: in the sandbox the query also runs as an unprivileged role, inside a
READ ONLY transaction with statement_timeout, on a throwaway database with no network.
Messages are learner-facing (English UI text).
"""

from __future__ import annotations

import re
from typing import Any

from grader.runners import UserCompileError

# Functions that read server files / large objects, reach other databases, change server or
# session settings, signal other backends, sleep, or execute SQL text. Lowercase.
BLOCKED_FUNCTIONS: frozenset[str] = frozenset(
    {
        # server files
        "pg_read_file",
        "pg_read_binary_file",
        "pg_stat_file",
        "pg_ls_dir",
        "pg_ls_logdir",
        "pg_ls_waldir",
        "pg_ls_tmpdir",
        "pg_ls_archive_statusdir",
        "pg_ls_logicalmapdir",
        "pg_ls_logicalsnapdir",
        "pg_ls_replslotdir",
        # large objects
        "lo_import",
        "lo_export",
        "lo_get",
        "lo_put",
        "lo_open",
        "lo_create",
        "lo_creat",
        "lo_unlink",
        "lo_from_bytea",
        # other databases
        "dblink",
        "dblink_exec",
        "dblink_connect",
        "dblink_connect_u",
        "dblink_send_query",
        "dblink_get_result",
        # settings / server control / other backends
        "set_config",
        "pg_reload_conf",
        "pg_rotate_logfile",
        "pg_terminate_backend",
        "pg_cancel_backend",
        "pg_switch_wal",
        "pg_create_restore_point",
        "pg_promote",
        "pg_backup_start",
        "pg_backup_stop",
        "pg_advisory_lock",
        "pg_advisory_xact_lock",
        "pg_advisory_lock_shared",
        "pg_advisory_xact_lock_shared",
        # sleeping
        "pg_sleep",
        "pg_sleep_for",
        "pg_sleep_until",
        # execute SQL text
        "query_to_xml",
        "query_to_xmlschema",
        "query_to_xml_and_xmlschema",
        "cursor_to_xml",
        "cursor_to_xmlschema",
    }
)

# sqlglot node classes that must never appear. Looked up by name so the guard keeps working
# across sqlglot versions that add/rename classes (e.g. AlterTable -> Alter, Union -> SetOperation).
_FORBIDDEN_NODE_NAMES: tuple[str, ...] = (
    "Insert",
    "Update",
    "Delete",
    "Merge",
    "Create",
    "Drop",
    "Alter",
    "AlterTable",
    "TruncateTable",
    "Command",
    "Copy",
    "Set",
    "SetItem",
    "Pragma",
    "Use",
    "Attach",
    "Detach",
    "Install",
    "LoadData",
    "Export",
    "Transaction",
    "Commit",
    "Rollback",
    "Into",
    "Grant",
    "Revoke",
    "Analyze",
)
_ALLOWED_ROOT_NAMES: tuple[str, ...] = ("Select", "Union", "Intersect", "Except", "SetOperation")
_WRAPPER_NAMES: tuple[str, ...] = ("Subquery", "Paren")

# Characters that never appear in a plain table name but do in file paths / URLs.
_PATH_LIKE = re.compile(r"[./\\:]")


class SqlGuardError(UserCompileError):
    """The query violates the guard => CE."""


def _classes(exp_module: Any, names: tuple[str, ...]) -> tuple[type[Any], ...]:
    return tuple(cls for name in names if (cls := getattr(exp_module, name, None)) is not None)


def _function_name(node: Any) -> str:
    # Anonymous / AnonymousAggFunc: unknown functions, the name is stored as a plain string.
    if type(node).__name__.startswith("Anonymous") and isinstance(node.this, str):
        return node.this.lower()
    try:
        return str(node.sql_name()).lower()
    except Exception:  # pragma: no cover - defensive against exotic Func subclasses
        return type(node).__name__.lower()


def check_sql(sql: str, dialect: str = "postgres") -> Any:
    """Validate `sql`; return the parsed sqlglot expression or raise SqlGuardError."""
    import sqlglot
    from sqlglot import exp
    from sqlglot.errors import SqlglotError

    if not sql or not sql.strip():
        raise SqlGuardError("The query is empty.")
    try:
        statements = [s for s in sqlglot.parse(sql, read=dialect) if s is not None]
    except SqlglotError as exc:
        raise SqlGuardError(f"SQL syntax error: {_first_line(str(exc))}") from exc
    if not statements:
        raise SqlGuardError("The query is empty.")
    if len(statements) != 1:
        raise SqlGuardError(f"Write exactly one statement (found {len(statements)}).")

    root = statements[0]
    forbidden = _classes(exp, _FORBIDDEN_NODE_NAMES)
    allowed_roots = _classes(exp, _ALLOWED_ROOT_NAMES)
    wrappers = _classes(exp, _WRAPPER_NAMES)

    inner: Any = root
    while isinstance(inner, wrappers) and isinstance(inner.this, exp.Expression):
        inner = inner.this
    if not isinstance(inner, allowed_roots):
        raise SqlGuardError("Only SELECT / WITH queries are allowed (UNION included).")

    for node in root.find_all(exp.Expression):
        if forbidden and isinstance(node, forbidden):
            raise SqlGuardError(f"{type(node).__name__.upper()} is not allowed in this problem.")
        if isinstance(node, exp.Func):
            name = _function_name(node)
            if name in BLOCKED_FUNCTIONS:
                raise SqlGuardError(f"Function {name}() is not allowed in this problem.")
        if isinstance(node, exp.Table):
            target = node.this
            if isinstance(target, exp.Literal):
                raise SqlGuardError("Reading files directly in FROM is not allowed.")
            if isinstance(target, exp.Identifier) and _PATH_LIKE.search(str(target.this)):
                raise SqlGuardError("Reading files directly in FROM is not allowed.")
    return root


def _first_line(text: str) -> str:
    return text.strip().splitlines()[0] if text.strip() else text
