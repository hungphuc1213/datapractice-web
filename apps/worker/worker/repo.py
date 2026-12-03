# apps/worker/worker/repo.py
"""Database access of the worker (plain SQL, psycopg, synchronous: runs in a worker thread).

The worker is the only writer of submission results and user_problem_progress (architecture §5).
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Any

from psycopg.types.json import Jsonb

CLAIM_SQL = """
UPDATE submissions s
SET status = 'running', started_at = now()
FROM problems p
WHERE s.id = %(id)s AND s.status = 'queued' AND p.id = s.problem_id
RETURNING s.id, s.user_id, s.problem_id, s.problem_version, s.mode, s.code,
          p.slug, p.type, p.checker_config, p.tables_schema, p.timeout_s, p.starter
"""

TESTS_SQL = """
SELECT test_id, hidden, weight, data_key, expected_key
FROM problem_tests
WHERE problem_id = %(problem_id)s AND problem_version = %(version)s
  AND (%(all_tests)s OR NOT hidden)
ORDER BY ord, test_id
"""

INSERT_RESULT_SQL = """
INSERT INTO submission_test_results (submission_id, test_id, hidden, verdict, runtime_ms, output, error, reason)
VALUES (%(submission_id)s, %(test_id)s, %(hidden)s, %(verdict)s, %(runtime_ms)s, %(output)s, %(error)s, %(reason)s)
ON CONFLICT (submission_id, test_id) DO UPDATE SET
    hidden = EXCLUDED.hidden, verdict = EXCLUDED.verdict, runtime_ms = EXCLUDED.runtime_ms,
    output = EXCLUDED.output, error = EXCLUDED.error, reason = EXCLUDED.reason
"""

FINISH_SQL = """
UPDATE submissions
SET status = %(status)s, verdict = %(verdict)s, score = %(score)s, runtime_ms = %(runtime_ms)s,
    error = %(error)s, diagnosis = %(diagnosis)s, finished_at = now()
WHERE id = %(id)s
"""

# Solve timer (decision 2026-11-17): the first Accepted submit freezes the active time into solve_ms.
FREEZE_TIMER_SQL = """
UPDATE problem_timers SET solve_ms = active_ms, solved_at = now(), updated_at = now()
WHERE user_id = %(user_id)s AND problem_id = %(problem_id)s AND solve_ms IS NULL
"""

# Known wrong solutions of this version (wrong-answer diagnosis, visible test only).
MISTAKES_SQL = """
SELECT name, bug, bug_vi, output_key FROM problem_mistakes
WHERE problem_id = %(problem_id)s AND problem_version = %(version)s
ORDER BY name
"""

# Submit only, never for SE (architecture §4.3 step 5). best_score only goes up; once solved,
# always solved; first_solved_at is set by the first AC.
PROGRESS_SQL = """
INSERT INTO user_problem_progress
    (user_id, problem_id, status, best_score, attempts, first_solved_at, last_submission_id, updated_at)
VALUES (%(user_id)s, %(problem_id)s,
        CASE WHEN %(solved)s THEN 'solved' ELSE 'attempted' END,
        %(score)s, 1, CASE WHEN %(solved)s THEN now() END, %(submission_id)s, now())
ON CONFLICT (user_id, problem_id) DO UPDATE SET
    status = CASE WHEN user_problem_progress.status = 'solved' OR %(solved)s THEN 'solved' ELSE 'attempted' END,
    best_score = GREATEST(user_problem_progress.best_score, EXCLUDED.best_score),
    attempts = user_problem_progress.attempts + 1,
    first_solved_at = COALESCE(user_problem_progress.first_solved_at, EXCLUDED.first_solved_at),
    last_submission_id = EXCLUDED.last_submission_id,
    updated_at = now()
"""

FAIL_SQL = """
UPDATE submissions
SET status = 'failed', verdict = 'SE', error = %(error)s, finished_at = now()
WHERE id = %(id)s AND status IN ('queued', 'running')
"""

STALE_SQL = """
UPDATE submissions SET status = 'queued', started_at = NULL
WHERE status = 'running' AND started_at < now() - make_interval(secs => %(older_than_s)s::double precision)
RETURNING id
"""

QUEUED_SQL = "SELECT id FROM submissions WHERE status = 'queued' ORDER BY created_at"


@dataclass(frozen=True)
class ClaimedSubmission:
    id: uuid.UUID
    user_id: uuid.UUID
    problem_id: int
    problem_version: str
    mode: str
    code: str
    slug: str
    type: str
    checker_config: dict[str, Any]
    tables_schema: dict[str, dict[str, str]]
    timeout_s: int
    starter: str = ""  # excel: template.json of the Answer sheet (sandbox input); unused otherwise


@dataclass(frozen=True)
class TestRow:
    __test__ = False

    test_id: str
    hidden: bool
    weight: int
    data_key: str
    expected_key: str


@dataclass(frozen=True)
class StoredResult:
    test_id: str
    hidden: bool
    verdict: str
    runtime_ms: int | None
    output: dict[str, Any] | None
    error: str | None
    reason: dict[str, Any] | None = None  # grader.explain {code, params}: no test data, kept for hidden tests


def claim(conn: Any, submission_id: uuid.UUID) -> ClaimedSubmission | None:
    """queued -> running. None when the submission does not exist or was already taken (idempotent)."""
    with conn.transaction():
        row = conn.execute(CLAIM_SQL, {"id": submission_id}).fetchone()
    if row is None:
        return None
    return ClaimedSubmission(*row)


@dataclass(frozen=True)
class MistakeRow:
    name: str
    bug: str
    bug_vi: str  # "" when the author wrote no Vietnamese note
    output_key: str


def load_mistakes(conn: Any, sub: ClaimedSubmission) -> list[MistakeRow]:
    rows = conn.execute(MISTAKES_SQL, {"problem_id": sub.problem_id, "version": sub.problem_version}).fetchall()
    return [MistakeRow(*r) for r in rows]


def load_tests(conn: Any, sub: ClaimedSubmission) -> list[TestRow]:
    params = {"problem_id": sub.problem_id, "version": sub.problem_version, "all_tests": sub.mode == "submit"}
    return [TestRow(*r) for r in conn.execute(TESTS_SQL, params).fetchall()]


def save(
    conn: Any,
    sub: ClaimedSubmission,
    results: list[StoredResult],
    *,
    verdict: str,
    score: float,
    runtime_ms: int,
    error: str | None,
    diagnosis: dict[str, Any] | None = None,
) -> None:
    """Store per-test results + the submission verdict (+ progress for submit) in one transaction."""
    with conn.transaction():
        for r in results:
            hidden = r.hidden
            conn.execute(
                INSERT_RESULT_SQL,
                {
                    "submission_id": sub.id,
                    "test_id": r.test_id,
                    "hidden": hidden,
                    "verdict": r.verdict,
                    "runtime_ms": r.runtime_ms,
                    # Hidden tests: never output or error text (also enforced by a CHECK constraint).
                    "output": None if hidden or r.output is None else Jsonb(r.output),
                    "error": None if hidden else r.error,
                    "reason": None if r.reason is None else Jsonb(r.reason),
                },
            )
        conn.execute(
            FINISH_SQL,
            {
                "id": sub.id,
                "status": "done",
                "verdict": verdict,
                "score": score,
                "runtime_ms": runtime_ms,
                "error": error,
                "diagnosis": None if diagnosis is None else Jsonb(diagnosis),
            },
        )
        if sub.mode == "submit" and verdict != "SE":
            conn.execute(
                PROGRESS_SQL,
                {
                    "user_id": sub.user_id,
                    "problem_id": sub.problem_id,
                    "solved": verdict == "AC",
                    "score": score,
                    "submission_id": sub.id,
                },
            )
            if verdict == "AC":
                conn.execute(FREEZE_TIMER_SQL, {"user_id": sub.user_id, "problem_id": sub.problem_id})


def mark_failed(conn: Any, submission_id: uuid.UUID, error: str) -> None:
    with conn.transaction():
        conn.execute(FAIL_SQL, {"id": submission_id, "error": error})


def requeue_stale(conn: Any, older_than_s: int) -> list[uuid.UUID]:
    """Submissions left 'running' by a crashed worker go back to 'queued'."""
    with conn.transaction():
        stale = [r[0] for r in conn.execute(STALE_SQL, {"older_than_s": older_than_s}).fetchall()]
    return stale


def queued_ids(conn: Any) -> list[uuid.UUID]:
    return [r[0] for r in conn.execute(QUEUED_SQL).fetchall()]
