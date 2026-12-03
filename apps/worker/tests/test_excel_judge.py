# apps/worker/tests/test_excel_judge.py
"""Excel judging in the worker: required functions turn right values into WA with a data-free reason."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

from grader.spec import CheckerConfig
from worker import repo
from worker.grading import judge
from worker.sandbox import SandboxResult

pytest.importorskip("pyarrow")


def _arrow(path: Path, df: pd.DataFrame) -> Path:
    from grader.io import write_result_arrow

    write_result_arrow(df, path)
    return path


@pytest.mark.parametrize("hidden", [False, True])
def test_required_function_missing_is_wa(tmp_path: Path, hidden: bool) -> None:
    frame = pd.DataFrame({"category": ["Books", "Toys"], "revenue": [120.5, 80.0]})
    expected = _arrow(tmp_path / "expected.arrow", frame)
    actual = _arrow(tmp_path / "result.arrow", frame)
    test = repo.TestRow("hidden_1" if hidden else "visible", hidden, 1, "d", "e")
    cfg = CheckerConfig(target_cells=["A1:B3"], required_functions=["SUMIFS"])
    outcome = SandboxResult("ok", None, 12, actual)

    ok, _ = judge(test, outcome, expected, cfg, 200, missing_required=[])
    assert ok.verdict.value == "AC"

    bad, payload = judge(test, outcome, expected, cfg, 200, missing_required=["SUMIFS"])
    assert bad.verdict.value == "WA"
    assert bad.explanation == {"code": "required_functions", "params": {"missing": ["SUMIFS"]}}
    assert (payload is None) is hidden
    assert "Books" not in json.dumps(bad.explanation)
