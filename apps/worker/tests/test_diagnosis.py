# apps/worker/tests/test_diagnosis.py
"""Diagnosis assembled by the worker: hidden-only failures never reveal hidden data."""

from __future__ import annotations

from grader.verdict import TestResult, Verdict
from worker import repo
from worker.grading import hidden_only_diagnosis

MISTAKES = [repo.MistakeRow("ignore_status", "Ignores the status filter", "Bỏ qua bộ lọc status", "k1")]


def _r(test_id: str, hidden: bool, verdict: Verdict) -> TestResult:
    return TestResult(test_id, hidden, 1, verdict, 5)


def test_hidden_failure_gives_checklist_and_pitfalls() -> None:
    d = hidden_only_diagnosis([_r("visible", False, Verdict.AC), _r("hidden_1", True, Verdict.WA)], MISTAKES)
    assert d is not None and d["kind"] == "hidden" and d["mistake"] is None
    assert d["pitfalls"] == ["Ignores the status filter"]
    assert all("hidden_1" not in h["message"] for h in d["hints"])


def test_no_hidden_diagnosis_when_visible_fails_or_all_pass() -> None:
    assert hidden_only_diagnosis([_r("visible", False, Verdict.WA), _r("hidden_1", True, Verdict.WA)], MISTAKES) is None
    assert hidden_only_diagnosis([_r("visible", False, Verdict.AC), _r("hidden_1", True, Verdict.AC)], MISTAKES) is None
    assert hidden_only_diagnosis([_r("visible", False, Verdict.AC), _r("hidden_1", True, Verdict.SE)], MISTAKES) is None


def test_hidden_only_diagnosis_python_and_vietnamese_notes() -> None:
    d = hidden_only_diagnosis([_r("visible", False, Verdict.AC), _r("hidden_1", True, Verdict.WA)], MISTAKES, "python")
    assert d is not None
    assert d["pitfalls_vi"] == ["Bỏ qua bộ lọc status"]
    assert all("COALESCE" not in h["message"] for h in d["hints"])  # pandas advice for Python problems
    assert all("params" in h for h in d["hints"])
