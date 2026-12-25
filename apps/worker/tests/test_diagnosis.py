# apps/worker/tests/test_diagnosis.py
"""Diagnosis assembled by the worker: hidden-only failures never reveal hidden data."""

from __future__ import annotations

from types import SimpleNamespace

import pandas as pd
import pytest
from grader.spec import CheckerConfig
from grader.verdict import TestResult, Verdict
from worker import grading, repo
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


def test_unchanged_ai_draft_does_not_reveal_its_bug(monkeypatch: pytest.MonkeyPatch) -> None:
    """AI for Data Analyst: the learner has to find the bug of the draft; other known mistakes are still named."""
    exp = pd.DataFrame({"team": ["A", "B"], "cost": [10.0, 5.0]})
    draft = pd.DataFrame({"team": ["B", "A"], "cost": [4.0, 3.0]})
    frames = {"e": exp, "a": draft, "m": draft}
    monkeypatch.setattr(grading, "read_result_arrow", lambda p: frames[str(p)])
    deps = SimpleNamespace(store=SimpleNamespace(expected_path=lambda key: key))
    cfg = CheckerConfig(order_matters=True)
    d = grading.diagnose_visible(deps, "a", "e", cfg, [repo.MistakeRow("ai_draft", "secret", "bí mật", "m")])  # type: ignore[arg-type]
    assert d["kind"] == "visible" and d["mistake"] is None and d["mistake_vi"] is None
    assert [h["code"] for h in d["hints"]] == ["draft_same", "column_number"]
    d = grading.diagnose_visible(deps, "a", "e", cfg, [repo.MistakeRow("other", "note", "ghi chú", "m")])  # type: ignore[arg-type]
    assert d["kind"] == "mistake" and d["mistake"] == "note"
