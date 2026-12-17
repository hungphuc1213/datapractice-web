# packages/grader/grader/local.py
"""In-process grading for scripts and tests (validate_problems.py, sync_problems.py, pytest).

NOT used by the worker: the worker runs learner code in the sandbox and only calls
`grader.compare`. Here runners execute in the current process, which is acceptable only for
trusted code (author solutions / wrong_solutions in the repo).
"""

from __future__ import annotations

import time
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pandas as pd

from grader.compare import compare_frames
from grader.excel.compare import missing_functions, required_functions_explanation
from grader.explain import explain
from grader.loader import ProblemDir, load_problem_dir
from grader.runners import UserCodeError, UserCompileError, UserTimeoutError
from grader.spec import VISIBLE_TEST_ID, ProblemType, TestSpec
from grader.verdict import TestResult, Verdict

# Author solutions are always written in PostgreSQL, whatever SQL_SOURCE_DIALECT learners use.
SOLUTION_SQL_DIALECT = "postgres"


class SolutionError(RuntimeError):
    """The reference solution failed on a test (problem authoring error)."""


def _as_problem(problem: ProblemDir | str | Path) -> ProblemDir:
    return problem if isinstance(problem, ProblemDir) else load_problem_dir(problem)


def _select_tests(problem: ProblemDir, tests: Sequence[str] | None) -> list[TestSpec]:
    if tests is None:
        return list(problem.spec.tests)
    wanted = set(tests)
    unknown = wanted - {t.id for t in problem.spec.tests}
    if unknown:
        raise KeyError(f"{problem.slug}: unknown test ids {sorted(unknown)}")
    return [t for t in problem.spec.tests if t.id in wanted]  # keep yaml order


def run_code(
    problem: ProblemDir,
    code: str,
    test_id: str,
    *,
    source_dialect: str | None = None,
) -> pd.DataFrame:
    """Run `code` on one test's input in-process and return the normalized output."""
    spec = problem.spec
    input_dir = problem.data_dir(test_id)
    if spec.type is ProblemType.PBI:  # DAX measures / Power Query steps, interpreted (no learner code runs)
        from grader.runners.pbi import run_pbi

        assert spec.checker.pbi is not None  # ProblemSpec guarantees it
        return run_pbi(code, spec.tables, input_dir, spec.checker.pbi, timeout_s=spec.timeout_s)
    if spec.type is ProblemType.SQL:
        from grader.runners.sql import run_sql

        return run_sql(code, spec.tables, input_dir, source_dialect=source_dialect, timeout_s=spec.timeout_s)
    if spec.type is ProblemType.PYTHON and spec.checker.function is not None:
        from grader.runners.function import run_function

        return run_function(code, spec.tables, input_dir, spec.checker.function, timeout_s=spec.timeout_s)
    if spec.type is ProblemType.GIT:
        from grader.runners.git import run_git

        assert spec.checker.git is not None  # ProblemSpec guarantees it
        return run_git(code, spec.tables, input_dir, spec.checker.git, timeout_s=spec.timeout_s)
    if spec.type is ProblemType.PYTHON:
        from grader.runners.python import run_solve

        return run_solve(code, spec.tables, input_dir, timeout_s=spec.timeout_s)
    from grader.runners.excel import run_excel

    return run_excel(
        code, spec.tables, input_dir, problem.read_starter(), list(spec.checker.target_cells), timeout_s=spec.timeout_s
    )


def missing_required(problem: ProblemDir, code: str) -> list[str]:
    """Excel: functions of checker.required_functions the answer never calls ([] for other types)."""
    if problem.spec.type is not ProblemType.EXCEL or not problem.spec.checker.required_functions:
        return []
    return missing_functions(code, problem.spec.checker.required_functions)


def compute_expected(problem: ProblemDir | str | Path, tests: Sequence[str] | None = None) -> dict[str, pd.DataFrame]:
    """Run the reference solution on each test and return {test_id: expected frame}."""
    prob = _as_problem(problem)
    solution = prob.read_solution()
    dialect = SOLUTION_SQL_DIALECT if prob.spec.type is ProblemType.SQL else None
    expected: dict[str, pd.DataFrame] = {}
    for test in _select_tests(prob, tests):
        try:
            expected[test.id] = run_code(prob, solution, test.id, source_dialect=dialect)
        except UserCodeError as exc:
            raise SolutionError(
                f"{prob.slug}: reference solution failed on test {test.id!r} ({exc.status}): {exc.message}"
            ) from exc
    return expected


def compute_mistake_outputs(problem: ProblemDir | str | Path) -> dict[str, tuple[str, pd.DataFrame]]:
    """{wrong-solution name: (bug note, its output on the VISIBLE test)} for wrong-answer diagnosis.

    Only the visible test is used: these outputs may be described to learners. A wrong solution
    that errors on the visible test is skipped (it cannot match a learner's output anyway).
    """
    from grader.diagnose import bug_note_from_file

    prob = _as_problem(problem)
    dialect = SOLUTION_SQL_DIALECT if prob.spec.type is ProblemType.SQL else None
    out: dict[str, tuple[str, pd.DataFrame]] = {}
    for path in prob.wrong_solution_paths:
        note = bug_note_from_file(path)
        if not note:
            continue
        try:
            frame = run_code(prob, path.read_text(encoding="utf-8"), VISIBLE_TEST_ID, source_dialect=dialect)
        except UserCodeError:
            continue
        out[path.stem] = (note, frame)
    return out


def compute_test_checks(
    problem: ProblemDir | str | Path, expected: dict[str, pd.DataFrame] | None = None
) -> list[dict[str, Any]]:
    """What each test case checks, for learners: the author's wrong solutions it catches.

    [{"test_id", "hidden", "catches": [wrong-solution name, ...]}] in yaml order. A test "catches" a
    wrong solution when that solution is not accepted on it. Only names are returned (the bug notes
    are attached by grader.testcases); nothing about the test data, so this is safe for hidden tests.
    """
    prob = _as_problem(problem)
    if expected is None:
        expected = compute_expected(prob)
    catches: dict[str, list[str]] = {t.id: [] for t in prob.spec.tests}
    for path in prob.wrong_solution_paths:
        for r in grade_local(prob, path.read_text(encoding="utf-8"), expected=expected):
            if r.verdict is not Verdict.AC:
                catches[r.test_id].append(path.stem)
    return [{"test_id": t.id, "hidden": t.hidden, "catches": catches[t.id]} for t in prob.spec.tests]


def grade_local(
    problem_dir: ProblemDir | str | Path,
    code: str,
    tests: Sequence[str] | None = None,
    *,
    expected: dict[str, pd.DataFrame] | None = None,
    source_dialect: str | None = None,
) -> list[TestResult]:
    """Grade `code` on the selected tests (all by default, yaml order) in-process.

    Expected output is computed by running the reference solution unless `expected` is given
    (pass the result of `compute_expected` to grade many submissions cheaply).
    Hidden tests follow the production rules: no output, no error message, generic reason.
    """
    prob = _as_problem(problem_dir)
    selected = _select_tests(prob, tests)
    if expected is None:
        expected = compute_expected(prob, [t.id for t in selected])
    cfg = prob.spec.checker

    results: list[TestResult] = []
    for test in selected:
        if test.id not in expected:
            raise KeyError(f"{prob.slug}: no expected output for test {test.id!r}")
        started = time.perf_counter()
        verdict: Verdict
        reason: str
        error: str | None = None
        output: pd.DataFrame | None = None
        explanation: dict[str, Any] | None = None
        try:
            actual = run_code(prob, code, test.id, source_dialect=source_dialect)
        except UserCompileError as exc:
            verdict, reason, error = Verdict.CE, "compile error", exc.message
        except UserTimeoutError as exc:
            verdict, reason, error = Verdict.TLE, "time limit exceeded", exc.message
        except UserCodeError as exc:
            verdict, reason, error = Verdict.RE, "runtime error", exc.message
        except NotImplementedError:
            raise
        except Exception as exc:  # infrastructure / bug, never the learner's fault
            verdict, reason = Verdict.SE, f"system error: {type(exc).__name__}"
        else:
            verdict, reason = compare_frames(actual, expected[test.id], cfg, include_details=not test.hidden)
            explanation = explain(actual, expected[test.id], cfg)
            output = actual
            missing = missing_required(prob, code) if verdict is Verdict.AC else []
            if missing:  # right values, but without the function this problem practises
                verdict, reason = Verdict.WA, f"required functions not used: {', '.join(missing)}"
                explanation = required_functions_explanation(missing)
        runtime_ms = int((time.perf_counter() - started) * 1000)

        if test.hidden:
            error, output = None, None
        elif error is not None and verdict in (Verdict.CE, Verdict.RE):
            reason = f"{reason}: {error}"
        results.append(
            TestResult(
                test_id=test.id,
                hidden=test.hidden,
                weight=test.weight,
                verdict=verdict,
                runtime_ms=runtime_ms,
                reason=reason,
                error=error,
                output=output,
                explanation=explanation,
            )
        )
    return results
