# packages/grader/tests/test_runner_python.py
"""Python runner + grade_local end to end on a temporary python problem (pandas only)."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from grader.loader import load_problem_dir
from grader.local import SolutionError, compute_expected, grade_local
from grader.normalize import frame_rows
from grader.runners import OutputTooLargeError, UserCompileError, UserRuntimeError, UserTimeoutError
from grader.runners.python import check_python_source, run_solve
from grader.verdict import Verdict, aggregate

from .conftest import PY_SOLUTION

TABLES = {"sales": {"sale_id": "INTEGER", "region": "VARCHAR", "sale_date": "DATE", "amount": "BIGINT"}}


@pytest.fixture
def visible_dir(make_python_problem: Callable[..., Path]) -> Path:
    return make_python_problem() / "data" / "visible"


def test_run_solve_returns_normalized_frame(visible_dir: Path) -> None:
    out = run_solve(PY_SOLUTION, TABLES, visible_dir)
    assert list(out.columns) == ["region", "total_amount"]
    assert sorted(frame_rows(out)) == [("North", 150), ("South", 250)]


def test_input_dtypes_seen_by_solve(visible_dir: Path) -> None:
    code = """
import pandas as pd
def solve(df):
    return pd.DataFrame({"dtypes": [str(t) for t in df.dtypes]})
"""
    out = run_solve(code, TABLES, visible_dir)
    assert [r[0] for r in frame_rows(out)] == ["int64", "object", "datetime64[ns]", "int64"]  # like pd.read_csv


def test_index_is_ignored(visible_dir: Path) -> None:
    code = "def solve(df):\n    return df.groupby('region')[['amount']].sum()\n"
    out = run_solve(code, TABLES, visible_dir)
    assert list(out.columns) == ["amount"]  # region lived in the index -> dropped


@pytest.mark.parametrize(
    "code",
    [
        "def solve(df)\n    return df",
        "import os\ndef solve(df):\n    return df",
        "from subprocess import run\ndef solve(df):\n    return df",
        "import socket\ndef solve(df):\n    return df",
        "def solve(df):\n    return eval('df')",
        "def solve(df):\n    open('/etc/passwd')\n    return df",
        "def solve(df):\n    return df.__class__.__bases__",
    ],
)
def test_compile_errors(visible_dir: Path, code: str) -> None:
    with pytest.raises(UserCompileError):
        run_solve(code, TABLES, visible_dir)


@pytest.mark.parametrize(
    ("code", "fragment"),
    [
        ("def solve(df):\n    return df['missing']\n", "KeyError"),
        ("def solve(df):\n    return df['amount']\n", "Return a DataFrame"),
        ("def solve(df):\n    return [1, 2]\n", "pandas.DataFrame"),
        ("x = 1 / 0\n", "ZeroDivisionError"),
        ("def other(df):\n    return df\n", "solve(sales)"),
        ("def solve(df):\n    raise SystemExit(1)\n", "SystemExit"),
    ],
)
def test_runtime_errors(visible_dir: Path, code: str, fragment: str) -> None:
    with pytest.raises(UserRuntimeError) as info:
        run_solve(code, TABLES, visible_dir)
    assert fragment in info.value.message


def test_runtime_error_message_has_line_number(visible_dir: Path) -> None:
    code = "def solve(df):\n    a = 1\n    return df['nope']\n"
    with pytest.raises(UserRuntimeError, match="line 3"):
        run_solve(code, TABLES, visible_dir)


def test_output_too_large(visible_dir: Path) -> None:
    code = "import pandas as pd\ndef solve(df):\n    return pd.DataFrame({'a': range(11)})\n"
    with pytest.raises(OutputTooLargeError):
        run_solve(code, TABLES, visible_dir, max_rows=10)


def test_timeout(visible_dir: Path) -> None:
    import signal

    if not hasattr(signal, "SIGALRM"):
        pytest.skip("SIGALRM not available on this platform")
    code = "def solve(df):\n    while True:\n        pass\n"
    with pytest.raises(UserTimeoutError):
        run_solve(code, TABLES, visible_dir, timeout_s=0.3)


def _two_tables(tmp_path: Path) -> tuple[dict[str, dict[str, str]], Path]:
    tables = {
        "users": {"user_id": "INTEGER", "country": "TEXT"},
        "orders": {"order_id": "INTEGER", "user_id": "INTEGER", "amount": "INTEGER"},
    }
    (tmp_path / "users.csv").write_text("user_id,country\n1,VN\n2,US\n", encoding="utf-8")
    (tmp_path / "orders.csv").write_text("order_id,user_id,amount\n10,1,5\n11,1,\n12,2,7\n", encoding="utf-8")
    return tables, tmp_path


def test_multi_table_parameters_named_after_tables(tmp_path: Path) -> None:
    tables, data = _two_tables(tmp_path)
    code = (
        "def solve(orders, users):\n"
        "    m = orders.merge(users, on='user_id')\n"
        "    return m.groupby('country', as_index=False)['amount'].sum()\n"
    )
    out = run_solve(code, tables, data)
    assert sorted(frame_rows(out)) == [("US", 7.0), ("VN", 5.0)]


def test_multi_table_may_ask_for_a_subset(tmp_path: Path) -> None:
    tables, data = _two_tables(tmp_path)
    out = run_solve("def solve(users):\n    return users\n", tables, data)
    assert len(out) == 2


def test_multi_table_unknown_parameter_is_explained(tmp_path: Path) -> None:
    tables, data = _two_tables(tmp_path)
    with pytest.raises(UserRuntimeError, match=r"def solve\(users, orders\)"):
        run_solve("def solve(df):\n    return df\n", tables, data)


def test_missing_integer_becomes_float_nan(tmp_path: Path) -> None:
    tables, data = _two_tables(tmp_path)
    code = "import pandas as pd\ndef solve(orders):\n    return pd.DataFrame({'t': [str(orders['amount'].dtype)]})\n"
    assert frame_rows(run_solve(code, tables, data)) == [("float64",)]


def test_series_result_is_rejected_with_hint(visible_dir: Path) -> None:
    with pytest.raises(UserRuntimeError, match="reset_index"):
        run_solve("def solve(df):\n    return df.groupby('region')['amount'].sum()\n", TABLES, visible_dir)


def test_multiindex_columns_are_flattened(visible_dir: Path) -> None:
    code = "def solve(df):\n    return df.groupby('region').agg({'amount': ['sum', 'max']}).reset_index()\n"
    out = run_solve(code, TABLES, visible_dir)
    assert list(out.columns) == ["region", "amount_sum", "amount_max"]


def test_check_python_source_allows_pandas_numpy() -> None:
    check_python_source("import pandas as pd\nimport numpy as np\nfrom math import floor\n")


# ---------------------------------------------------------------- grade_local


def test_grade_local_solution_is_ac(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    results = grade_local(root, PY_SOLUTION)
    assert [(r.test_id, r.verdict) for r in results] == [("visible", Verdict.AC), ("hidden_1", Verdict.AC)]
    assert results[0].output is not None
    assert results[1].output is None  # hidden: never keep output
    assert aggregate(results).score == 100.0


def test_grade_local_wrong_solution_is_wa_on_hidden_only(make_python_problem: Callable[..., Path]) -> None:
    prob = load_problem_dir(make_python_problem())
    expected = compute_expected(prob)
    wrong = prob.wrong_solution_paths[0].read_text(encoding="utf-8")
    results = grade_local(prob, wrong, expected=expected)
    assert [r.verdict for r in results] == [Verdict.AC, Verdict.WA]
    agg = aggregate(results)
    assert agg.verdict is Verdict.WA
    assert agg.score == 50.0  # 1 of 2 tests pass
    hidden = results[1]
    assert hidden.error is None
    assert hidden.reason == "row count mismatch"  # generic, no counts


def test_grade_local_compile_error(make_python_problem: Callable[..., Path]) -> None:
    results = grade_local(make_python_problem(), "def solve(df) return df")
    assert {r.verdict for r in results} == {Verdict.CE}
    assert results[0].error is not None and "SyntaxError" in results[0].error
    assert results[1].error is None
    assert results[1].reason == "compile error"
    assert aggregate(results).verdict is Verdict.CE


def test_grade_local_runtime_error_hidden_message_suppressed(make_python_problem: Callable[..., Path]) -> None:
    # Fails only on hidden_1 (it has a NULL amount): message would contain data -> must be dropped.
    code = "def solve(df):\n    if df['amount'].isna().any():\n        raise ValueError('SECRET 999')\n    return df\n"
    results = grade_local(make_python_problem(), code)
    hidden = results[1]
    assert hidden.verdict is Verdict.RE
    assert hidden.error is None
    assert "SECRET" not in hidden.reason


def test_grade_local_select_tests(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    results = grade_local(root, PY_SOLUTION, tests=["visible"])
    assert [r.test_id for r in results] == ["visible"]
    with pytest.raises(KeyError):
        grade_local(root, PY_SOLUTION, tests=["hidden_9"])


def test_broken_reference_solution_raises(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    (root / "solution.py").write_text("def solve(df):\n    return 1\n", encoding="utf-8")
    with pytest.raises(SolutionError, match="reference solution failed"):
        compute_expected(root)
