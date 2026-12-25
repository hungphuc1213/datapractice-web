# apps/worker/worker/grading.py
"""Grade one submission (architecture §4.2 Run, §4.3 Submit). Synchronous; runs in a worker thread.

  claim (queued -> running) -> tests of the submission's version (run: visible only)
  -> for each test: sandbox(code, input) -> judge(output vs expected) -> TestResult
  -> SE tests are retried once -> aggregate -> save results / verdict / progress

The expected output never enters the sandbox: judging happens here with grader.compare.
"""

from __future__ import annotations

import json
import logging
import math
import os
import shutil
import tempfile
import uuid
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from grader.compare import compare_frames
from grader.diagnose import hidden_hints, hint, matches_output, visible_hints
from grader.excel.compare import missing_functions, required_functions_explanation
from grader.explain import explain
from grader.io import read_result_arrow
from grader.normalize import frame_rows
from grader.spec import CheckerConfig, with_arg_order
from grader.testcases import AI_DRAFT
from grader.verdict import TestResult, Verdict, aggregate
from worker import repo
from worker.config import WorkerSettings
from worker.sandbox import SandboxLimits, SandboxResult, limits_for
from worker.storage import GradingDataMissing, GradingStore

log = logging.getLogger(__name__)

SE_MESSAGE = "System error while grading. Please try again."
_STATUS_TO_VERDICT = {"ce": Verdict.CE, "re": Verdict.RE, "tle": Verdict.TLE, "mle": Verdict.MLE, "se": Verdict.SE}


def _killed_by_wall_clock(problem_type: str, result: TestResult, lim: SandboxLimits) -> bool:
    """SQL only: PostgreSQL cancels a slow query itself; a wall-clock kill is a slow container start."""
    return (
        problem_type == "sql"
        and result.verdict is Verdict.TLE
        and (result.runtime_ms or 0) >= (lim.timeout_s + lim.overhead_s) * 1000
    )


@dataclass
class Deps:
    settings: WorkerSettings
    connect: Callable[[], Any]  # -> psycopg.Connection (autocommit)
    store: GradingStore
    sandbox: Any  # .run(problem_type, job_dir, data_dir, out_dir, limits) -> SandboxResult (DockerSandbox)


def _json_cell(value: Any) -> Any:
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)  # jsonb has no NaN/Infinity
    return value


def output_payload(df: Any, limit: int) -> dict[str, Any]:
    """Learner output for a visible test, as stored in submission_test_results.output (JSON)."""
    rows = frame_rows(df)  # canonical cells: None | bool | int | float | str
    return {
        "columns": [str(c) for c in df.columns],
        "rows": [[_json_cell(c) for c in row] for row in rows[:limit]],
        "truncated": len(rows) > limit,
    }


def judge(
    test: repo.TestRow,
    outcome: SandboxResult,
    expected_path: Path,
    cfg: CheckerConfig,
    store_rows: int,
    missing_required: list[str] | None = None,
) -> tuple[TestResult, dict[str, Any] | None]:
    """Verdict for one test + the learner output to store (visible tests only).

    `missing_required` (excel): required functions the answer never calls; right values without them
    are still WA, with the reason `required_functions` (function names only, safe for hidden tests).
    """
    if outcome.status != "ok" or outcome.result_path is None:
        verdict = _STATUS_TO_VERDICT.get(outcome.status, Verdict.SE)
        error = None if verdict is Verdict.SE else outcome.error
        return TestResult(
            test.test_id, test.hidden, test.weight, verdict, outcome.runtime_ms, reason=outcome.status, error=error
        ), None
    actual = read_result_arrow(outcome.result_path)
    expected = read_result_arrow(expected_path)
    verdict, reason = compare_frames(actual, expected, cfg, include_details=not test.hidden)
    payload = None if test.hidden else output_payload(actual, store_rows)
    # Learner-facing reason (column names / direction only, never data): shown for hidden tests too.
    explanation = explain(actual, expected, cfg)
    if missing_required and verdict is Verdict.AC:
        verdict = Verdict.WA
        reason = f"required functions not used: {', '.join(missing_required)}"
        explanation = required_functions_explanation(missing_required)
    return (
        TestResult(
            test.test_id, test.hidden, test.weight, verdict, outcome.runtime_ms, reason=reason, explanation=explanation
        ),
        payload,
    )


def diagnose_visible(
    deps: Deps,
    actual_path: Path,
    expected_path: Path,
    cfg: CheckerConfig,
    mistakes: list[repo.MistakeRow],
    problem_type: str = "sql",
) -> dict[str, Any]:
    """Explain a WA on the VISIBLE test: known mistake (author's bug note) + plain-language hints.

    Hints are SQL- or pandas-flavoured (problem_type). Author notes are stored in both languages.
    """
    actual = read_result_arrow(actual_path)
    expected = read_result_arrow(expected_path)
    matched: repo.MistakeRow | None = None
    for m in mistakes:
        try:
            if matches_output(actual, read_result_arrow(deps.store.expected_path(m.output_key)), cfg):
                matched = m
                break
        except Exception:  # a missing / unreadable mistake output must never break grading
            log.warning("mistake output %s unavailable", m.output_key)
    hints = [h.as_dict() for h in visible_hints(actual, expected, cfg, problem_type)]
    if matched is not None and matched.name == AI_DRAFT:  # the exercise is to find this bug: do not name it
        hints.insert(0, hint("draft_same", problem_type).as_dict())
        matched = None
    return {
        "kind": "mistake" if matched else "visible",
        "mistake": matched.bug if matched else None,
        "mistake_vi": (matched.bug_vi or None) if matched else None,
        "hints": hints,
        "pitfalls": [],
    }


def _run_one(
    deps: Deps,
    sub: repo.ClaimedSubmission,
    test: repo.TestRow,
    job_dir: Path,
    work: Path,
    lim: SandboxLimits,
    cfg: CheckerConfig,
    mistakes: list[repo.MistakeRow] | None = None,
) -> tuple[TestResult, dict[str, Any] | None, dict[str, Any] | None]:
    try:
        data_dir = deps.store.test_input_dir(test.data_key, sub.tables_schema.keys())
        expected_path = deps.store.expected_path(test.expected_key)
    except GradingDataMissing:
        log.exception("grading data missing for %s/%s test %s", sub.slug, sub.problem_version, test.test_id)
        return TestResult(test.test_id, test.hidden, test.weight, Verdict.SE, None, reason="data missing"), None, None
    out_dir = work / f"out-{test.test_id}-{uuid.uuid4().hex[:8]}"
    outcome = deps.sandbox.run(sub.type, job_dir, data_dir, out_dir, lim)
    try:
        missing = missing_functions(sub.code, cfg.required_functions) if cfg.required_functions else None
        result, payload = judge(test, outcome, expected_path, cfg, deps.settings.stored_output_rows, missing)
    except Exception:
        log.exception("judging failed for %s test %s", sub.slug, test.test_id)
        return (
            TestResult(test.test_id, test.hidden, test.weight, Verdict.SE, outcome.runtime_ms, reason="judge error"),
            None,
            None,
        )
    diagnosis = None
    # Diagnosis: submit mode, Test 1 only (the mistake outputs were computed on it), wrong answer.
    if (
        mistakes is not None
        and test.test_id == "visible"
        and result.verdict is Verdict.WA
        and outcome.result_path is not None
    ):
        try:
            flavor = hint_flavor(sub.type, cfg)
            diagnosis = diagnose_visible(deps, outcome.result_path, expected_path, cfg, mistakes, flavor)
        except Exception:
            log.exception("diagnosis failed for %s", sub.slug)
    return result, payload, diagnosis


def hint_flavor(problem_type: str, cfg: CheckerConfig) -> str:
    """Diagnosis wording: "pyfunc" for python problems graded by calling a plain function."""
    return "pyfunc" if problem_type == "python" and cfg.function is not None else problem_type


def hidden_only_diagnosis(
    results: list[TestResult], mistakes: list[repo.MistakeRow], problem_type: str = "sql"
) -> dict[str, Any] | None:
    """Visible test passed but a hidden one did not: a generic edge-case checklist + this problem's
    common pitfalls (author notes). Nothing about the hidden data itself."""
    visible_ok = all(r.verdict is Verdict.AC for r in results if not r.hidden)
    hidden_bad = [r for r in results if r.hidden and r.verdict not in (Verdict.AC, Verdict.SE)]
    if not visible_ok or not hidden_bad:
        return None
    return {
        "kind": "hidden",
        "mistake": None,
        "hints": [h.as_dict() for h in hidden_hints(problem_type)],
        "pitfalls": [m.bug for m in mistakes],
        "pitfalls_vi": [m.bug_vi for m in mistakes],
    }


def grade_submission(deps: Deps, submission_id: uuid.UUID) -> str | None:
    """Grade one submission. Returns the verdict, or None when there was nothing to do."""
    with deps.connect() as conn:
        sub = repo.claim(conn, submission_id)
        if sub is None:
            log.info("submission %s is not queued (already graded or unknown): skipped", submission_id)
            return None
        try:
            return _grade(deps, conn, sub)
        except Exception:
            log.exception("grading crashed for submission %s", submission_id)
            repo.mark_failed(conn, submission_id, SE_MESSAGE)
            return Verdict.SE.value


def _make_readable(*paths: Path) -> None:
    """mkdtemp is 0700; the sandbox runs as uid 10001 and must read /job (no-op on Windows)."""
    if os.name != "posix":
        return
    for path in paths:
        path.chmod(0o755 if path.is_dir() else 0o644)


def _grade(deps: Deps, conn: Any, sub: repo.ClaimedSubmission) -> str:
    tests = repo.load_tests(conn, sub)
    if not tests:
        raise RuntimeError(f"no tests for {sub.slug}@{sub.problem_version} (mode={sub.mode})")
    # with_arg_order: JSONB re-sorts function.args, the positional order comes back from tables_schema.
    cfg = CheckerConfig.model_validate(with_arg_order(sub.checker_config, sub.tables_schema))
    lim = limits_for(sub.type, sub.timeout_s, deps.settings)

    # In the worker container the job files must live in the shared sandbox volume (see config.py).
    tmp_root = deps.settings.sandbox_volume_root if deps.settings.sandbox_volume else None
    if tmp_root:
        Path(tmp_root).mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="grade-", dir=tmp_root))
    try:
        job_dir = work / "job"
        job_dir.mkdir()
        (job_dir / "code").write_text(sub.code, encoding="utf-8")
        (job_dir / "tables.json").write_text(json.dumps(sub.tables_schema), encoding="utf-8")
        if cfg.function is not None:  # python "pyfunc" mode: entry function + argument kinds
            (job_dir / "function.json").write_text(cfg.function.model_dump_json(), encoding="utf-8")
        if cfg.pbi is not None:  # Power BI: DAX visual / Power Query (model, visual; never expected output)
            (job_dir / "pbi.json").write_text(cfg.pbi.model_dump_json(), encoding="utf-8")
        if cfg.git is not None:  # git: repository checks (the starting repository comes from /data/setup.csv)
            (job_dir / "git.json").write_text(cfg.git.model_dump_json(), encoding="utf-8")
        if sub.type == "excel":  # Answer sheet layout + answer range (never expected output)
            excel_job = {"template": json.loads(sub.starter or "{}"), "target_cells": list(cfg.target_cells)}
            (job_dir / "excel.json").write_text(json.dumps(excel_job), encoding="utf-8")
        _make_readable(work, job_dir, *job_dir.iterdir())

        mistakes = repo.load_mistakes(conn, sub) if sub.mode == "submit" else None
        diagnosis: dict[str, Any] | None = None
        results: list[TestResult] = []
        outputs: dict[str, dict[str, Any] | None] = {}
        def run_test(test: repo.TestRow) -> tuple[TestResult, dict[str, Any] | None, dict[str, Any] | None]:
            result, payload, diag = _run_one(deps, sub, test, job_dir, work, lim, cfg, mistakes)
            # A SQL query is cancelled by PostgreSQL itself at timeout_s. Only when the whole container was killed by
            # the wall clock was the machine slow to start it (first run after a restart): not the learner's fault.
            slow_start = _killed_by_wall_clock(sub.type, result, lim)
            if result.verdict is Verdict.SE or slow_start:  # infrastructure hiccup: retry this test once
                log.warning("%s on %s test %s, retrying once", result.verdict.value, sub.slug, test.test_id)
                # A busy machine: leave the second try more time to start; the query keeps its own limit.
                again = replace(lim, overhead_s=lim.overhead_s * 4) if slow_start else lim
                result, payload, diag = _run_one(deps, sub, test, job_dir, work, again, cfg, mistakes)
                if _killed_by_wall_clock(sub.type, result, again):  # never blame the query for a slow machine
                    result, payload, diag = replace(result, verdict=Verdict.SE), None, None
            return result, payload, diag

        # Speed (owner request 2026-12-16): the tests of one submission run at the same time, each in its own
        # sandbox container, so a Submit takes about as long as its slowest test instead of the sum of all.
        # Results keep the yaml order; no early stop (score = share of passed tests).
        parallel = max(1, min(len(tests), deps.settings.test_parallelism))
        if parallel == 1:
            done = [run_test(t) for t in tests]
        else:
            with ThreadPoolExecutor(max_workers=parallel, thread_name_prefix="test") as pool:
                done = list(pool.map(run_test, tests))
        for test, (result, payload, diag) in zip(tests, done):
            diagnosis = diagnosis or diag
            results.append(result)
            outputs[test.test_id] = payload
            log.info("submission %s test %s: %s (%s)", sub.id, test.test_id, result.verdict, result.reason)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    agg = aggregate(results)
    visible_errors = [r.error for r in results if not r.hidden and r.error]
    error = SE_MESSAGE if agg.verdict is Verdict.SE else (visible_errors[0] if visible_errors else None)
    stored = [
        repo.StoredResult(
            r.test_id, r.hidden, r.verdict.value, r.runtime_ms, outputs.get(r.test_id), r.error, r.explanation
        )
        for r in results
    ]
    runtime_ms = sum(r.runtime_ms or 0 for r in results)
    if diagnosis is None and mistakes is not None:
        diagnosis = hidden_only_diagnosis(results, mistakes, hint_flavor(sub.type, cfg))
    repo.save(
        conn,
        sub,
        stored,
        verdict=agg.verdict.value,
        score=agg.score,
        runtime_ms=runtime_ms,
        error=error,
        diagnosis=diagnosis,
    )
    return agg.verdict.value
