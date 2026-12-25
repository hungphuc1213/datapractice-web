# packages/grader/tests/conftest.py
"""Shared fixtures for grader tests."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]
PROBLEMS_DIR = REPO_ROOT / "problems"

# Real defects found in problems/ that must be fixed by the problem author (we do not edit
# problems/ from checker work). Tests for these slugs are strict xfail: once the problem is
# fixed they XPASS -> fail, reminding us to delete the entry.
KNOWN_PROBLEM_ISSUES: dict[str, str] = {}


def problem_params(*types: str) -> list[object]:
    """One pytest param per problem dir (problems/<topic>/<slug>/), strict xfail for known broken ones.

    `types` keeps only those kinds of problems ("sql", "excel"...): slugs start with their type."""
    from grader.loader import discover_problem_dirs

    params: list[object] = []
    for d in discover_problem_dirs(PROBLEMS_DIR):
        if types and d.name.split("-")[0] not in types:
            continue
        marks = []
        if d.name in KNOWN_PROBLEM_ISSUES:
            marks.append(pytest.mark.xfail(reason=KNOWN_PROBLEM_ISSUES[d.name], strict=True))
        params.append(pytest.param(d, id=d.name, marks=marks))
    return params


PY_PROBLEM_YAML = """\
slug: {slug}
title: "Total Sales by Region"
type: python
difficulty: easy
tags: [groupby]
timeout_s: 5
tables:
  sales:
    sale_id: INTEGER
    region: TEXT
    sale_date: DATE
    amount: BIGINT
checker:
  order_matters: false
  check_column_names: true
  float_tolerance: 1e-6
  null_equals_zero: false
tests:
  - {{id: visible, hidden: false, weight: 1}}
  - {{id: hidden_1, hidden: true, weight: 3}}
"""

PY_SOLUTION = """\
import pandas as pd


def solve(df: pd.DataFrame) -> pd.DataFrame:
    out = df.dropna(subset=["region"]).groupby("region", as_index=False)["amount"].sum()
    return out.rename(columns={"amount": "total_amount"})
"""

PY_WRONG_KEEPS_NULL_REGION = """\
import pandas as pd


def solve(df):
    out = df.groupby("region", as_index=False, dropna=False)["amount"].sum()
    return out.rename(columns={"amount": "total_amount"})
"""

VISIBLE_CSV = """\
sale_id,region,sale_date,amount
1,North,2026-01-01,100
2,South,2026-01-02,250
3,North,2026-01-03,50
"""

# hidden_1 has a NULL region: the wrong solution keeps it as an extra group.
HIDDEN_CSV = """\
sale_id,region,sale_date,amount
1,North,2026-01-01,10
2,,2026-01-02,999
3,East,2026-01-03,
4,East,2026-01-04,5
"""


@pytest.fixture
def make_python_problem(tmp_path: Path) -> Callable[..., Path]:
    """Create a small valid python problem directory and return its path."""

    def _make(slug: str = "python-001-sales-by-region", yaml_text: str | None = None) -> Path:
        root = tmp_path / slug
        (root / "data" / "visible").mkdir(parents=True)
        (root / "data" / "hidden_1").mkdir(parents=True)
        (root / "wrong_solutions").mkdir()
        (root / "problem.yaml").write_text(yaml_text or PY_PROBLEM_YAML.format(slug=slug), encoding="utf-8")
        (root / "statement.md").write_text("# Demo\n", encoding="utf-8")
        (root / "starter.py").write_text("def solve(df):\n    return df\n", encoding="utf-8")
        (root / "solution.py").write_text(PY_SOLUTION, encoding="utf-8")
        (root / "wrong_solutions" / "keeps_null_region.py").write_text(PY_WRONG_KEEPS_NULL_REGION, encoding="utf-8")
        (root / "data" / "visible" / "sales.csv").write_text(VISIBLE_CSV, encoding="utf-8")
        (root / "data" / "hidden_1" / "sales.csv").write_text(HIDDEN_CSV, encoding="utf-8")
        return root

    return _make


def require_postgres() -> None:
    """Skip the calling test unless psycopg + a PostgreSQL server are usable here.

    A server is either GRADER_PG_DSN (e.g. `docker compose up -d postgres`) or local PostgreSQL
    binaries for a throwaway cluster (Linux/macOS, not as root). See grader.sql.pg_server.
    """
    from grader.sql.pg_server import server_unavailable_reason

    reason = server_unavailable_reason()
    if reason is not None:
        pytest.skip(f"PostgreSQL not available: {reason}")
