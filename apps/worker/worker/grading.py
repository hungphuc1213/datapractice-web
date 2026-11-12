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
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from grader.compare import compare_frames
from grader.io import read_result_arrow
from grader.normalize import frame_rows
from grader.spec import CheckerConfig
from grader.verdict import TestResult, Verdict, aggregate
from worker import repo
from worker.config import WorkerSettings
from worker.sandbox import SandboxLimits, SandboxResult, limits_for
from worker.storage import GradingDataMissing, GradingStore

log = logging.getLogger(__name__)

SE_MESSAGE = "System error while grading. Please try again."
_STATUS_TO_VERDICT = {"ce": Verdict.CE, "re": Verdict.RE, "tle": Verdict.TLE, "mle": Verdict.MLE, "se": Verdict.SE}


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
    test: repo.TestRow, outcome: SandboxResult, expected_path: Path, cfg: CheckerConfig, store_rows: int
) -> tuple[TestResult, dict[str, Any] | None]:
    """Verdict for one test + the learner output to store (visible tests only)."""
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
    return TestResult(test.test_id, test.hidden, test.weight, verdict, outcome.runtime_ms, reason=reason), payload


def _run_one(
    deps: Deps,
    sub: repo.ClaimedSubmission,
    test: repo.TestRow,
    job_dir: Path,
    work: Path,
    lim: SandboxLimits,
    cfg: CheckerConfig,
) -> tuple[TestResult, dict[str, Any] | None]:
    try:
        data_dir = deps.store.test_input_dir(test.data_key, sub.tables_schema.keys())
        expected_path = deps.store.expected_path(test.expected_key)
    except GradingDataMissing:
        log.exception("grading data missing for %s/%s test %s", sub.slug, sub.problem_version, test.test_id)
        return TestResult(test.test_id, test.hidden, test.weight, Verdict.SE, None, reason="data missing"), None
    out_dir = work / f"out-{test.test_id}-{uuid.uuid4().hex[:8]}"
    outcome = deps.sandbox.run(sub.type, job_dir, data_dir, out_dir, lim)
    try:
        return judge(test, outcome, expected_path, cfg, deps.settings.stored_output_rows)
    except Exception:
        log.exception("judging failed for %s test %s", sub.slug, test.test_id)
        return TestResult(
            test.test_id, test.hidden, test.weight, Verdict.SE, outcome.runtime_ms, reason="judge error"
        ), None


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
    cfg = CheckerConfig.model_validate(sub.checker_config)
    lim = limits_for(sub.type, sub.timeout_s, deps.settings)

    work = Path(tempfile.mkdtemp(prefix="grade-"))
    try:
        job_dir = work / "job"
        job_dir.mkdir()
        (job_dir / "code").write_text(sub.code, encoding="utf-8")
        (job_dir / "tables.json").write_text(json.dumps(sub.tables_schema), encoding="utf-8")
        _make_readable(work, job_dir, *job_dir.iterdir())

        results: list[TestResult] = []
        outputs: dict[str, dict[str, Any] | None] = {}
        for test in tests:  # yaml order, no early stop (score uses every weight)
            result, payload = _run_one(deps, sub, test, job_dir, work, lim, cfg)
            if result.verdict is Verdict.SE:  # infrastructure hiccup: retry this test once
                log.warning("SE on %s test %s, retrying once", sub.slug, test.test_id)
                result, payload = _run_one(deps, sub, test, job_dir, work, lim, cfg)
            results.append(result)
            outputs[test.test_id] = payload
            log.info("submission %s test %s: %s (%s)", sub.id, test.test_id, result.verdict, result.reason)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    agg = aggregate(results)
    visible_errors = [r.error for r in results if not r.hidden and r.error]
    error = SE_MESSAGE if agg.verdict is Verdict.SE else (visible_errors[0] if visible_errors else None)
    stored = [
        repo.StoredResult(r.test_id, r.hidden, r.verdict.value, r.runtime_ms, outputs.get(r.test_id), r.error)
        for r in results
    ]
    runtime_ms = sum(r.runtime_ms or 0 for r in results)
    repo.save(conn, sub, stored, verdict=agg.verdict.value, score=agg.score, runtime_ms=runtime_ms, error=error)
    return agg.verdict.value
