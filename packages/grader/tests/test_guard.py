# packages/grader/tests/test_guard.py
"""SQL guard tests (PostgreSQL dialect). Need sqlglot (skipped cleanly without it)."""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("sqlglot")

from grader.loader import load_problem_dir
from grader.runners import UserCompileError
from grader.sql.guard import SqlGuardError, check_sql

from .conftest import problem_params

ALLOWED = [
    "SELECT 1",
    "SELECT 1;",
    "select a, b from t where a > 1 order by b limit 5",
    "WITH x AS (SELECT * FROM t) SELECT * FROM x",
    "WITH x AS (SELECT 1 AS a), y AS (SELECT a FROM x) SELECT * FROM y",
    "SELECT a FROM t UNION ALL SELECT a FROM u",
    "SELECT a FROM t UNION SELECT a FROM u",
    "SELECT a FROM t INTERSECT SELECT a FROM u",
    "SELECT a FROM t EXCEPT SELECT a FROM u",
    "WITH x AS (SELECT 1 AS a) SELECT a FROM x UNION ALL SELECT 2",
    "(SELECT 1)",
    "SELECT * FROM t -- trailing comment",
    "/* header */ SELECT COALESCE(SUM(amount), 0) AS s FROM t",
    "SELECT user_id, RANK() OVER (ORDER BY s DESC) AS r FROM t",
    "SELECT TO_CHAR(d, 'YYYY-MM') FROM t",
    "SELECT CAST(DATE_TRUNC('month', d) AS DATE) FROM t",
    "SELECT MAX(d) + 1 FROM t",
    "SELECT d - DATE '2026-01-01' FROM t",
    "SELECT d + INTERVAL '1 day' FROM t",
    "SELECT EXTRACT(YEAR FROM d) FROM t",
    "SELECT amount::numeric FROM t",
    "SELECT * FROM t WHERE name ILIKE '%basic%'",
    "SELECT COUNT(*) FILTER (WHERE a > 1) FROM t",
    "SELECT STRING_AGG(name, ', ') FROM t",
    "SELECT * FROM public.t",
]

BLOCKED = [
    "INSERT INTO t VALUES (1)",
    "UPDATE t SET a = 1",
    "DELETE FROM t",
    "DROP TABLE t",
    "TRUNCATE t",
    "CREATE TABLE x AS SELECT 1",
    "CREATE VIEW v AS SELECT 1",
    "ALTER TABLE t ADD COLUMN z INT",
    "SELECT * INTO new_table FROM t",
    "COPY t TO '/tmp/out.csv'",
    "COPY t FROM '/etc/passwd'",
    "SET statement_timeout = 0",
    "GRANT SELECT ON t TO PUBLIC",
    "SELECT 1; DROP TABLE t",
    "SELECT 1; SELECT 2",
    "SELECT pg_read_file('/etc/passwd')",
    "SELECT pg_catalog.pg_read_file('/etc/passwd')",
    "SELECT lo_import('/etc/passwd')",
    "SELECT set_config('statement_timeout', '0', false)",
    "SELECT pg_sleep(10)",
    "SELECT pg_terminate_backend(1)",
    "SELECT * FROM dblink('host=x', 'SELECT 1') AS r(a INT)",
    "SELECT query_to_xml('DROP TABLE t', true, false, '')",
    "WITH x AS (SELECT pg_read_file('/etc/passwd') AS f) SELECT * FROM x",
    "SELECT * FROM t WHERE a IN (SELECT pg_ls_dir('/'))",
    'SELECT * FROM "/etc/passwd"',
    "",
    "   -- only a comment",
    "SELEC 1",
]


@pytest.mark.parametrize("sql", ALLOWED)
def test_allowed(sql: str) -> None:
    check_sql(sql)


@pytest.mark.parametrize("sql", BLOCKED)
def test_blocked(sql: str) -> None:
    with pytest.raises(SqlGuardError):
        check_sql(sql)


def test_guard_error_is_compile_error() -> None:
    assert issubclass(SqlGuardError, UserCompileError)
    with pytest.raises(UserCompileError) as info:
        check_sql("SELECT 1; SELECT 2")
    assert info.value.status == "ce"
    assert "exactly one statement" in info.value.message


@pytest.mark.parametrize("problem_dir", problem_params("sql"))
def test_repo_solutions_and_wrong_solutions_pass_guard(problem_dir: Path) -> None:
    prob = load_problem_dir(problem_dir)
    check_sql(prob.read_solution())
    for path in prob.wrong_solution_paths:
        check_sql(path.read_text(encoding="utf-8"))
