# packages/grader/tests/test_preprocess.py
from __future__ import annotations

import pytest

from grader.runners import UserCompileError
from grader.sql.preprocess import (
    ENV_VAR,
    SqlPreprocessError,
    default_source_dialect,
    preprocess,
    resolve_source_dialect,
)


def test_postgres_is_identity_without_sqlglot() -> None:
    sql = "SELECT  date_trunc('month', d)::date AS m FROM t  -- keep me"
    assert preprocess(sql, "postgres") == sql


def test_default_dialect_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(ENV_VAR, raising=False)
    assert default_source_dialect() == "postgres"
    monkeypatch.setenv(ENV_VAR, " BigQuery ")
    assert default_source_dialect() == "bigquery"
    monkeypatch.setenv(ENV_VAR, "PostgreSQL")
    assert default_source_dialect() == "postgres"
    monkeypatch.setenv(ENV_VAR, "")
    assert default_source_dialect() == "postgres"


def test_none_uses_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(ENV_VAR, "postgres")
    assert preprocess("SELECT 1", None) == "SELECT 1"


def test_unsupported_dialect_is_config_error_not_ce() -> None:
    with pytest.raises(ValueError, match="unsupported SQL source dialect") as info:
        resolve_source_dialect("duckdb")
    assert not isinstance(info.value, UserCompileError)


def test_preprocess_error_is_compile_error() -> None:
    assert issubclass(SqlPreprocessError, UserCompileError)


# ---------------------------------------------------------------- bigquery (needs sqlglot)


@pytest.fixture
def sqlglot_available() -> None:
    pytest.importorskip("sqlglot")


@pytest.mark.usefixtures("sqlglot_available")
@pytest.mark.parametrize(
    ("bigquery_sql", "must_contain", "must_not_contain"),
    [
        ("SELECT SAFE_DIVIDE(a, b) AS r FROM t", "/", "SAFE_DIVIDE"),
        ("SELECT DATE_TRUNC(d, MONTH) AS m FROM t", "DATE_TRUNC", "DATE_TRUNC(D, MONTH)"),
        ("SELECT FORMAT_DATE('%Y-%m', d) AS m FROM t", "TO_CHAR", "FORMAT_DATE"),
    ],
)
def test_bigquery_transpiles_to_postgres(bigquery_sql: str, must_contain: str, must_not_contain: str) -> None:
    # Exact output depends on the sqlglot version; assert only the essential rewrite.
    out = preprocess(bigquery_sql, "bigquery").upper()
    assert must_contain in out
    assert must_not_contain not in out


@pytest.mark.usefixtures("sqlglot_available")
def test_bigquery_syntax_error_is_ce() -> None:
    with pytest.raises(SqlPreprocessError):
        preprocess("SELECT FROM WHERE (", "bigquery")


@pytest.mark.usefixtures("sqlglot_available")
def test_bigquery_multi_statement_is_ce() -> None:
    with pytest.raises(SqlPreprocessError):
        preprocess("SELECT 1; SELECT 2", "bigquery")
