# packages/grader/tests/test_runner_sql.py
"""SQL runner tests on PostgreSQL. Need psycopg + sqlglot + a PostgreSQL server: GRADER_PG_DSN or
local PostgreSQL binaries (see conftest.require_postgres). Skipped cleanly otherwise."""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("psycopg")
pytest.importorskip("sqlglot")

from grader.normalize import frame_rows
from grader.runners import (
    OutputTooLargeError,
    UserCompileError,
    UserRuntimeError,
    UserTimeoutError,
)
from grader.runners.sql import run_sql

from .conftest import require_postgres

TABLES = {
    "t": {"id": "INTEGER", "name": "TEXT", "d": "DATE", "amount": "BIGINT", "rate": "NUMERIC(10,2)"},
    "u": {"id": "INTEGER", "flag": "BOOLEAN"},
}


@pytest.fixture(autouse=True)
def _postgres() -> None:
    require_postgres()


@pytest.fixture
def data_dir(tmp_path: Path) -> Path:
    (tmp_path / "t.csv").write_text(
        "id,name,d,amount,rate\n"
        "1,An,2026-01-31,9000000000000000000,1.50\n"
        "2,,2026-02-01,9000000000000000000,\n"
        "3,O'Brien,,,2.25\n",
        encoding="utf-8",
    )
    (tmp_path / "u.csv").write_text("id,flag\n1,true\n2,\n", encoding="utf-8")
    return tmp_path


def test_basic_select_and_types(data_dir: Path) -> None:
    out = run_sql("SELECT id, name, d FROM t ORDER BY id", TABLES, data_dir)
    assert list(out.columns) == ["id", "name", "d"]
    assert frame_rows(out) == [(1, "An", "2026-01-31"), (2, None, "2026-02-01"), (3, "O'Brien", None)]


def test_declared_types_are_used(data_dir: Path) -> None:
    sql = (
        "SELECT pg_typeof(id)::text, pg_typeof(d)::text, pg_typeof(amount)::text, pg_typeof(name)::text FROM t LIMIT 1"
    )
    assert frame_rows(run_sql(sql, TABLES, data_dir)) == [("integer", "date", "bigint", "text")]


def test_numeric_results_become_floats(data_dir: Path) -> None:
    # SUM(bigint) is NUMERIC in PostgreSQL -> Decimal -> float after normalize; 2 * 9e18 overflows int64.
    out = run_sql("SELECT SUM(amount) AS s FROM t", TABLES, data_dir)
    assert frame_rows(out) == [(18000000000000000000.0,)]
    out = run_sql("SELECT ROUND(AVG(rate), 2) AS r, COUNT(*) AS n FROM t", TABLES, data_dir)
    assert frame_rows(out) == [(1.88, 3)]


def test_with_union_and_postgres_syntax(data_dir: Path) -> None:
    sql = "WITH a AS (SELECT id FROM t) SELECT id FROM a UNION ALL SELECT id FROM u"
    assert len(run_sql(sql, TABLES, data_dir)) == 5
    sql = "SELECT TO_CHAR(d, 'YYYY-MM') AS m, d + 1 AS next_day FROM t WHERE name ILIKE 'a%'"
    assert frame_rows(run_sql(sql, TABLES, data_dir)) == [("2026-01", "2026-02-01")]


def test_empty_result_keeps_columns(data_dir: Path) -> None:
    out = run_sql("SELECT id, name FROM t WHERE 1 = 0", TABLES, data_dir)
    assert list(out.columns) == ["id", "name"]
    assert len(out) == 0


@pytest.mark.parametrize(
    "sql",
    [
        "DROP TABLE t",
        "INSERT INTO t VALUES (9, 'x', NULL, 1, NULL)",
        "SELECT 1; SELECT 2",
        "SELECT pg_read_file('/etc/passwd')",
        "COPY t TO '/tmp/x.csv'",
        "SELEC 1",
    ],
)
def test_compile_errors(data_dir: Path, sql: str) -> None:
    with pytest.raises(UserCompileError):
        run_sql(sql, TABLES, data_dir)


@pytest.mark.parametrize(
    "sql",
    [
        "SELECT missing_column FROM t",
        "SELECT * FROM missing_table",
        "SELECT CAST(name AS INTEGER) FROM t",
        "SELECT 1 / 0",
    ],
)
def test_runtime_errors(data_dir: Path, sql: str) -> None:
    with pytest.raises(UserRuntimeError):
        run_sql(sql, TABLES, data_dir)


def test_database_refuses_writes_even_if_guard_bypassed(data_dir: Path) -> None:
    from grader.runners import sql as sql_runner

    # Simulate a guard bypass: the read-only transaction + unprivileged role must still refuse.
    original = sql_runner.check_sql
    sql_runner.check_sql = lambda *_a, **_k: None  # type: ignore[assignment]
    try:
        for sql in ("DELETE FROM t", "CREATE TABLE x (a int)", "SELECT pg_read_file('/etc/passwd')"):
            with pytest.raises(UserRuntimeError):  # read-only transaction / permission denied
                run_sql(sql, TABLES, data_dir)
        with pytest.raises(UserCompileError):  # server rejects multiple statements (prepared)
            run_sql("SELECT 1; DELETE FROM t", TABLES, data_dir)
    finally:
        sql_runner.check_sql = original  # type: ignore[assignment]


def test_each_run_gets_fresh_data(data_dir: Path) -> None:
    first = run_sql("SELECT current_database() AS db, COUNT(*) AS n FROM t", TABLES, data_dir)
    second = run_sql("SELECT current_database() AS db, COUNT(*) AS n FROM t", TABLES, data_dir)
    assert frame_rows(first)[0][1] == frame_rows(second)[0][1] == 3
    assert frame_rows(first)[0][0] != frame_rows(second)[0][0]


def test_output_too_large(data_dir: Path) -> None:
    with pytest.raises(OutputTooLargeError):
        run_sql("SELECT * FROM generate_series(1, 11)", TABLES, data_dir, max_rows=10)


def test_timeout_cancels_query(data_dir: Path) -> None:
    # CPU-bound and spill-free: a 20-way cross join of a 3-row table (3^20 rows) runs as nested
    # loops in memory, so statement_timeout fires (generate_series would spill to temp files first).
    sql = "SELECT COUNT(*) FROM " + ", ".join(f"t t{i}" for i in range(20))
    with pytest.raises(UserTimeoutError):
        run_sql(sql, TABLES, data_dir, timeout_s=0.5)


def test_temp_file_limit_is_runtime_error(data_dir: Path) -> None:
    # generate_series materializes its output; this spills > 64 MB within a second. With a superuser
    # admin the role's temp_file_limit stops it (RE); otherwise statement_timeout does (TLE).
    sql = "SELECT COUNT(*) FROM generate_series(1, 100000000) a, generate_series(1, 100000000) b"
    with pytest.raises((UserRuntimeError, UserTimeoutError)) as info:
        run_sql(sql, TABLES, data_dir, timeout_s=3)
    if isinstance(info.value, UserRuntimeError):
        assert "temporary disk space" in info.value.message


def test_bigquery_source_dialect(data_dir: Path) -> None:
    out = run_sql("SELECT SAFE_DIVIDE(10, 4) AS r", TABLES, data_dir, source_dialect="bigquery")
    assert frame_rows(out) == [(2.5,)]
