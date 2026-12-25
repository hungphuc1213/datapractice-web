# packages/grader/tests/test_problems_regression.py
"""Regression on problems/ (architecture §9): every solution is AC on every test and every
wrong_solutions/* is WA. Needs psycopg + sqlglot + PostgreSQL (skipped cleanly without them)."""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest

pytest.importorskip("psycopg")
pytest.importorskip("sqlglot")

from grader.loader import load_problem_dir
from grader.local import compute_expected, grade_local
from grader.runners.excel import engine_available
from grader.spec import ProblemType
from grader.verdict import Verdict, aggregate

from .conftest import problem_params, require_postgres


@pytest.mark.parametrize("problem_dir", problem_params())
def test_solution_ac_and_wrong_solutions_wa(problem_dir: Path) -> None:
    require_postgres()
    prob = load_problem_dir(problem_dir)
    if prob.spec.type is ProblemType.EXCEL and not engine_available()[0]:
        pytest.skip("Excel engine not installed: run `npm install` in sandboxes/excel")
    if prob.spec.type is ProblemType.GIT:
        # A git problem starts dozens of processes, which is slow on Windows. This test checks the answers,
        # not the speed, so it gives them more time than a learner gets in the sandbox.
        prob = dataclasses.replace(prob, spec=prob.spec.model_copy(update={"timeout_s": 60}))
    expected = compute_expected(prob)

    for test_id, frame in expected.items():
        assert len(frame.columns) > 0, f"{prob.slug}/{test_id}: solution returned no columns"

    results = grade_local(prob, prob.read_solution(), expected=expected)
    failing = [(r.test_id, r.verdict.value, r.reason) for r in results if r.verdict is not Verdict.AC]
    assert not failing, f"{prob.slug}: solution not AC: {failing}"

    for path in prob.wrong_solution_paths:
        results = grade_local(prob, path.read_text(encoding="utf-8"), expected=expected)
        overall = aggregate(results).verdict
        per_test = [(r.test_id, r.verdict.value) for r in results]
        assert overall is Verdict.WA, f"{prob.slug}/{path.name}: expected WA, got {overall.value} {per_test}"
