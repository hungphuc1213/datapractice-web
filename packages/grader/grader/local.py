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

import pandas as pd

from grader.compare import compare_frames
from grader.loader import ProblemDir, load_problem_dir
from grader.runners import UserCodeError, UserCompileError, UserTimeoutError
from grader.spec import ProblemType, TestSpec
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
    if spec.type is ProblemType.SQL:
        from grader.runners.sql import run_sql

        return run_sql(code, spec.tables, input_dir, source_dialect=source_dialect, timeout_s=spec.timeout_s)
    if spec.type is ProblemType.PYTHON:
        from grader.runners.python import run_solve

        return run_solve(code, spec.tables, input_dir, timeout_s=spec.timeout_s)
    raise NotImplementedError("Excel grading is not implemented yet (Open decision #4).")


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
            output = actual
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
            )
        )
    return results
