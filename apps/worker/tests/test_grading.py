# apps/worker/tests/test_grading.py
"""grade_submission end to end against PostgreSQL, with a fake sandbox and a local grading store."""

from __future__ import annotations

import uuid
from typing import Any

import pytest

from worker import grading
from worker.grading import SE_MESSAGE, grade_submission, output_payload


def fetch(connect: Any, sql: str, *params: Any) -> list[tuple[Any, ...]]:
    with connect() as conn:
        return conn.execute(sql, params).fetchall()


def submission(connect: Any, sid: uuid.UUID) -> dict[str, Any]:
    row = fetch(
        connect,
        "SELECT status, verdict, score, runtime_ms, error, started_at, finished_at FROM submissions WHERE id = %s",
        sid,
    )[0]
    return dict(
        zip(("status", "verdict", "score", "runtime_ms", "error", "started_at", "finished_at"), row, strict=True)
    )


def results(connect: Any, sid: uuid.UUID) -> dict[str, dict[str, Any]]:
    rows = fetch(
        connect,
        "SELECT test_id, hidden, verdict, output, error FROM submission_test_results "
        "WHERE submission_id = %s ORDER BY id",
        sid,
    )
    return {r[0]: {"hidden": r[1], "verdict": r[2], "output": r[3], "error": r[4]} for r in rows}


def progress(connect: Any, user_id: uuid.UUID) -> tuple[Any, ...] | None:
    rows = fetch(
        connect,
        "SELECT status, best_score, attempts, first_solved_at IS NOT NULL, last_submission_id "
        "FROM user_problem_progress WHERE user_id = %s",
        user_id,
    )
    return rows[0] if rows else None


def test_submit_all_accepted(deps: Any, connect: Any, submit: Any, user_id: uuid.UUID, sandbox: Any) -> None:
    sid = submit("CORRECT")
    assert grade_submission(deps, sid) == "AC"

    sub = submission(connect, sid)
    assert sub["status"] == "done" and sub["verdict"] == "AC" and sub["score"] == 100.0
    assert sub["error"] is None and sub["runtime_ms"] == 30 and sub["finished_at"] is not None
    res = results(connect, sid)
    assert list(res) == ["visible", "hidden_1", "hidden_2"]  # yaml order
    assert all(r["verdict"] == "AC" for r in res.values())
    assert res["visible"]["output"] == {
        "columns": ["category", "total"],
        "rows": [["Books", 10], ["F&B", 20], ["Toys", 30]],
        "truncated": False,
    }
    assert res["hidden_1"]["output"] is None and res["hidden_2"]["output"] is None
    assert progress(connect, user_id) == ("solved", 100.0, 1, True, sid)
    assert sandbox.limits[0].timeout_s == 3.0  # problem timeout_s reaches the sandbox


def test_hidden_wrong_answer_keeps_no_details(deps: Any, connect: Any, submit: Any, user_id: uuid.UUID) -> None:
    sid = submit("HIDDEN_WRONG")
    assert grade_submission(deps, sid) == "WA"

    sub = submission(connect, sid)
    assert sub["score"] == pytest.approx(16.67)  # weight 1 of 6
    assert sub["error"] is None
    res = results(connect, sid)
    assert res["visible"]["verdict"] == "AC"
    assert res["hidden_1"] == {"hidden": True, "verdict": "WA", "output": None, "error": None}
    assert progress(connect, user_id)[:4] == ("attempted", pytest.approx(16.67), 1, False)


def test_run_mode_grades_visible_only_without_progress(
    deps: Any, connect: Any, submit: Any, user_id: uuid.UUID, sandbox: Any
) -> None:
    sid = submit("CORRECT", mode="run")
    assert grade_submission(deps, sid) == "AC"
    assert sandbox.calls == ["visible"]
    assert list(results(connect, sid)) == ["visible"]
    assert progress(connect, user_id) is None


def test_progress_is_monotonic(deps: Any, connect: Any, submit: Any, user_id: uuid.UUID) -> None:
    grade_submission(deps, submit("CORRECT"))
    last = submit("WRONG")
    assert grade_submission(deps, last) == "WA"
    assert progress(connect, user_id) == ("solved", 100.0, 2, True, last)  # solved stays solved, best kept


def test_claim_is_idempotent(deps: Any, connect: Any, submit: Any, sandbox: Any) -> None:
    sid = submit("CORRECT")
    assert grade_submission(deps, sid) == "AC"
    assert grade_submission(deps, sid) is None  # duplicate delivery of the job
    assert grade_submission(deps, uuid.uuid4()) is None  # unknown id
    assert len(sandbox.calls) == 3


def test_system_error_is_retried_once(deps: Any, connect: Any, submit: Any, sandbox: Any) -> None:
    sid = submit("SE_ONCE")
    assert grade_submission(deps, sid) == "AC"
    assert sandbox.calls == ["visible", "visible", "hidden_1", "hidden_1", "hidden_2", "hidden_2"]


def test_persistent_system_error_is_not_an_attempt(deps: Any, connect: Any, submit: Any, user_id: uuid.UUID) -> None:
    sid = submit("SE")
    assert grade_submission(deps, sid) == "SE"
    sub = submission(connect, sid)
    assert sub["status"] == "done" and sub["verdict"] == "SE" and sub["error"] == SE_MESSAGE
    assert progress(connect, user_id) is None


def test_runtime_error_message_only_for_visible_test(deps: Any, connect: Any, submit: Any) -> None:
    sid = submit("RE")
    assert grade_submission(deps, sid) == "RE"
    assert submission(connect, sid)["error"] == "division by zero"
    res = results(connect, sid)
    assert res["visible"]["error"] == "division by zero"
    assert res["hidden_1"]["error"] is None and res["hidden_2"]["error"] is None


@pytest.mark.parametrize(("code", "verdict"), [("CE", "CE"), ("TLE", "TLE"), ("MLE", "MLE")])
def test_sandbox_statuses_map_to_verdicts(deps: Any, connect: Any, submit: Any, code: str, verdict: str) -> None:
    sid = submit(code)
    assert grade_submission(deps, sid) == verdict
    assert {r["verdict"] for r in results(connect, sid).values()} == {verdict}


def test_visible_output_is_truncated(deps: Any, connect: Any, submit: Any) -> None:
    sid = submit("MANY_ROWS", mode="run")
    assert grade_submission(deps, sid) == "WA"
    output = results(connect, sid)["visible"]["output"]
    assert len(output["rows"]) == 3 and output["truncated"] is True


def test_missing_grading_data_is_system_error(deps: Any, connect: Any, submit: Any, tmp_path: Any) -> None:
    from worker.storage import LocalGradingStore

    deps.store = LocalGradingStore(tmp_path)  # empty bucket
    sid = submit("CORRECT")
    assert grade_submission(deps, sid) == "SE"
    assert submission(connect, sid)["verdict"] == "SE"


def test_crash_marks_submission_failed(deps: Any, connect: Any, submit: Any, monkeypatch: Any) -> None:
    def boom(*_args: Any, **_kwargs: Any) -> Any:
        raise RuntimeError("bug")

    monkeypatch.setattr(grading.repo, "load_tests", boom)
    sid = submit("CORRECT")
    assert grade_submission(deps, sid) == "SE"
    sub = submission(connect, sid)
    assert sub["status"] == "failed" and sub["verdict"] == "SE" and sub["error"] == SE_MESSAGE


def test_stale_running_submissions_are_requeued(deps: Any, connect: Any, submit: Any) -> None:
    from worker import repo

    sid = submit("CORRECT")
    with connect() as conn:
        conn.execute(
            "UPDATE submissions SET status = 'running', started_at = now() - interval '1 hour' WHERE id = %s", (sid,)
        )
        assert sid in repo.requeue_stale(conn, 900)
        assert sid in repo.queued_ids(conn)
    assert grade_submission(deps, sid) == "AC"


def test_output_payload_handles_non_finite_floats() -> None:
    import pandas as pd

    payload = output_payload(pd.DataFrame({"x": [1.5, float("nan"), float("inf")]}), 10)
    assert payload["columns"] == ["x"]
    assert payload["rows"][0] == [1.5]
    assert all(isinstance(row[0], (float, str)) or row[0] is None for row in payload["rows"])
