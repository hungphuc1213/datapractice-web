# packages/grader/grader/runners/sql.py
"""SQL runner: PostgreSQL (architecture §7).

Sequence for one run:
  1. guard(source dialect) -> preprocess(sql, source_dialect) -> guard(postgres) if transpiled
     (cheap static checks first: a CE never touches the database)
  2. on the server from grader.sql.pg_server: CREATE DATABASE <scratch> + CREATE ROLE <learner>
     (LOGIN, no privileges), both random names
  3. as admin in the scratch database: CREATE TABLE per declared schema, COPY the test's CSV rows
     (values validated by grader.io first), GRANT SELECT on those tables to the learner role only
  4. connect as the learner role with statement_timeout + default_transaction_read_only=on, run the
     query once as a prepared statement (a single statement is enforced by the server too), fetch
     at most MAX_OUTPUT_ROWS + 1 rows -> normalized DataFrame
  5. DROP DATABASE ... WITH (FORCE) + DROP ROLE, always

Guard/parse/transpile errors and PostgreSQL syntax errors => UserCompileError (CE); other
PostgreSQL errors raised by the query (unknown column, division by zero, bad cast...) =>
UserRuntimeError (RE), including temp_file_limit (too much spill to disk); statement_timeout /
cancel => UserTimeoutError (TLE). Server or data-loading
failures are infrastructure/author errors and raise RuntimeError (=> SE).
"""

from __future__ import annotations

import secrets
import threading
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd

from grader.io import read_csv_rows
from grader.normalize import normalize_frame
from grader.runners import (
    MAX_OUTPUT_ROWS,
    OutputTooLargeError,
    UserCompileError,
    UserRuntimeError,
    UserTimeoutError,
)
from grader.spec import validate_tables_schema
from grader.sql.guard import check_sql
from grader.sql.pg_server import PgServer, default_server
from grader.sql.preprocess import DEFAULT_DIALECT, preprocess, resolve_source_dialect

DEFAULT_TIMEOUT_S = 10.0
# Per-session limits for the learner connection (all user-settable parameters).
_LEARNER_SETTINGS: dict[str, str] = {
    "default_transaction_read_only": "on",
    "search_path": "public",
    "lock_timeout": "1000",
    "work_mem": "16MB",
    "client_min_messages": "error",
}
# Superuser-only limits applied with ALTER ROLE (skipped when the admin is not a superuser).
_TEMP_FILE_LIMIT = "64MB"
_ROLE_SETTINGS: dict[str, str] = {"temp_file_limit": f"'{_TEMP_FILE_LIMIT}'"}


@dataclass(frozen=True)
class _Scratch:
    server: PgServer
    database: str
    role: str
    password: str


def _first_line(text: str) -> str:
    stripped = text.strip()
    return stripped.splitlines()[0] if stripped else text


def _error_message(exc: Any) -> str:
    diag = getattr(exc, "diag", None)
    primary = getattr(diag, "message_primary", None) if diag is not None else None
    return _first_line(primary or str(exc))


@contextmanager
def _scratch(server: PgServer) -> Iterator[_Scratch]:
    """Create a throwaway database + learner role; drop both afterwards (even on failure)."""
    from psycopg import sql

    token = secrets.token_hex(6)
    scratch = _Scratch(server, f"grader_{token}", f"grader_learner_{token}", secrets.token_urlsafe(24))
    db, role = sql.Identifier(scratch.database), sql.Identifier(scratch.role)
    with server.connect(autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE DATABASE {} TEMPLATE template0 ENCODING 'UTF8'").format(db))
        admin.execute(
            sql.SQL(
                "CREATE ROLE {} LOGIN PASSWORD {} NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT "
                "NOREPLICATION CONNECTION LIMIT 2"
            ).format(role, sql.Literal(scratch.password))
        )
    try:
        yield scratch
    finally:
        with server.connect(autocommit=True) as admin:
            admin.execute(sql.SQL("DROP DATABASE IF EXISTS {} WITH (FORCE)").format(db))
            admin.execute(sql.SQL("DROP ROLE IF EXISTS {}").format(role))


def _load_tables(scratch: _Scratch, tables: Mapping[str, Mapping[str, str]], input_dir: Path) -> None:
    """As admin: lock the database down, create + fill the declared tables, grant SELECT."""
    import psycopg
    from psycopg import sql

    db, role = sql.Identifier(scratch.database), sql.Identifier(scratch.role)
    with scratch.server.connect(dbname=scratch.database) as con:
        with con.cursor() as cur:
            cur.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(db))
            cur.execute("REVOKE ALL ON SCHEMA public FROM PUBLIC")
            cur.execute(sql.SQL("GRANT CONNECT ON DATABASE {} TO {}").format(db, role))
            cur.execute(sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(role))
            for table, columns in tables.items():
                # Column types are canonical names from grader.spec (whitelisted), safe to inline.
                col_defs = sql.SQL(", ").join(
                    sql.SQL("{} {}").format(sql.Identifier(c), sql.SQL(t)) for c, t in columns.items()
                )
                cur.execute(sql.SQL("CREATE TABLE public.{} ({})").format(sql.Identifier(table), col_defs))
                rows = read_csv_rows(input_dir / f"{table}.csv", columns)
                copy_sql = sql.SQL("COPY public.{} ({}) FROM STDIN").format(
                    sql.Identifier(table), sql.SQL(", ").join(sql.Identifier(c) for c in columns)
                )
                with cur.copy(copy_sql) as copy:
                    for row in rows:
                        copy.write_row(row)  # text values, None -> NULL; PostgreSQL casts per column type
                cur.execute(sql.SQL("GRANT SELECT ON public.{} TO {}").format(sql.Identifier(table), role))
        con.commit()
        for name, value in _ROLE_SETTINGS.items():
            try:
                con.execute(sql.SQL("ALTER ROLE {} SET {} = {}").format(role, sql.Identifier(name), sql.SQL(value)))
                con.commit()
            except psycopg.errors.InsufficientPrivilege:
                con.rollback()  # admin from GRADER_PG_DSN is not a superuser: limit not applied


def _rows_to_frame(names: list[str], rows: list[tuple[Any, ...]]) -> pd.DataFrame:
    if not names:
        return pd.DataFrame(index=pd.RangeIndex(len(rows)))
    df = pd.DataFrame({i: pd.Series([r[i] for r in rows], dtype=object) for i in range(len(names))})
    df.columns = pd.Index(names, dtype=object)
    return normalize_frame(df)


def _run_learner_query(scratch: _Scratch, sql_text: str, timeout_s: float, max_rows: int) -> pd.DataFrame:
    import psycopg

    timeout_ms = max(1, int(timeout_s * 1000))
    settings = {**_LEARNER_SETTINGS, "statement_timeout": str(timeout_ms)}
    options = " ".join(f"-c {k}={v}" for k, v in settings.items())
    con = scratch.server.connect(
        dbname=scratch.database, user=scratch.role, password=scratch.password, options=options
    )
    # Client-side cancel as a second line of defense (e.g. if statement_timeout were bypassed).
    cancel = getattr(con, "cancel_safe", None) or con.cancel
    timer = threading.Timer(timeout_s + 1.0, cancel)
    timer.daemon = True
    try:
        with con.cursor() as cur:
            timer.start()
            try:
                # prepare=True forces the extended protocol: PostgreSQL rejects multiple statements.
                cur.execute(sql_text, prepare=True)
                description = cur.description
                names = [str(d.name) for d in description] if description else []
                rows = cur.fetchmany(max_rows + 1) if description else []
            except psycopg.errors.QueryCanceled as exc:
                raise UserTimeoutError("Time limit exceeded.") from exc
            except psycopg.errors.SyntaxError as exc:
                raise UserCompileError(f"SQL syntax error: {_error_message(exc)}") from exc
            except psycopg.errors.InsufficientPrivilege as exc:
                raise UserRuntimeError(f"Permission denied: {_error_message(exc)}") from exc
            except psycopg.errors.ConfigurationLimitExceeded as exc:
                # temp_file_limit: the query spilled too much to disk (e.g. a huge cross join over
                # generate_series). Often hit before statement_timeout, so report it clearly.
                raise UserRuntimeError(
                    "Resource limit exceeded: the query needs too much temporary disk space "
                    f"(limit {_TEMP_FILE_LIMIT}). Check for an accidental cross join or a missing join "
                    "condition."
                ) from exc
            except psycopg.Error as exc:
                if isinstance(exc, psycopg.OperationalError) and not getattr(exc, "sqlstate", None):
                    raise RuntimeError(f"database connection lost: {_first_line(str(exc))}") from exc
                raise UserRuntimeError(_error_message(exc)) from exc
            finally:
                timer.cancel()
        con.rollback()
    finally:
        con.close()

    if len(rows) > max_rows:
        raise OutputTooLargeError(f"output_too_large: the result has more than {max_rows} rows.")
    return _rows_to_frame(names, rows)


def run_sql(
    code: str,
    tables: Mapping[str, Mapping[str, str]],
    input_dir: Path,
    *,
    source_dialect: str | None = None,
    timeout_s: float | None = None,
    max_rows: int = MAX_OUTPUT_ROWS,
    server: PgServer | None = None,
) -> pd.DataFrame:
    """Run one SQL query against the tables of one test and return the normalized result."""
    schema = validate_tables_schema({k: dict(v) for k, v in tables.items()})
    dialect = resolve_source_dialect(source_dialect)

    check_sql(code, dialect)
    sql_text = preprocess(code, dialect)
    if dialect != DEFAULT_DIALECT:
        check_sql(sql_text, DEFAULT_DIALECT)

    srv = server or default_server()
    import psycopg

    try:
        with _scratch(srv) as scratch:
            try:
                _load_tables(scratch, schema, Path(input_dir))
            except psycopg.Error as exc:
                raise RuntimeError(f"failed to load test data: {_error_message(exc)}") from exc
            return _run_learner_query(scratch, sql_text, timeout_s or DEFAULT_TIMEOUT_S, max_rows)
    except psycopg.OperationalError as exc:
        raise RuntimeError(f"PostgreSQL server error: {_first_line(str(exc))}") from exc
