# packages/grader/tests/test_verdict.py
from __future__ import annotations

import pytest

from grader.verdict import TestResult, Verdict, aggregate


def _r(test_id: str, verdict: Verdict, weight: float = 1, hidden: bool = True) -> TestResult:
    return TestResult(test_id=test_id, hidden=hidden, weight=weight, verdict=verdict)


def test_all_ac_gives_ac_and_full_score() -> None:
    agg = aggregate([_r("visible", Verdict.AC, 1, False), _r("hidden_1", Verdict.AC, 2), _r("hidden_2", Verdict.AC, 2)])
    assert agg.verdict is Verdict.AC
    assert agg.score == 100.0


def test_first_failing_verdict_in_order_wins() -> None:
    agg = aggregate(
        [_r("visible", Verdict.AC, 1, False), _r("hidden_1", Verdict.TLE, 2), _r("hidden_2", Verdict.WA, 2)]
    )
    assert agg.verdict is Verdict.TLE
    assert agg.score == 33.0  # 1 of 3 tests (weights are ignored)


def test_wa_then_re() -> None:
    agg = aggregate([_r("visible", Verdict.WA, 1, False), _r("hidden_1", Verdict.RE, 2)])
    assert agg.verdict is Verdict.WA
    assert agg.score == 0.0


def test_ce_beats_earlier_failures() -> None:
    agg = aggregate([_r("visible", Verdict.WA, 1, False), _r("hidden_1", Verdict.CE, 2), _r("hidden_2", Verdict.AC, 2)])
    assert agg.verdict is Verdict.CE
    assert agg.score == 33.0


def test_se_beats_everything() -> None:
    agg = aggregate([_r("visible", Verdict.CE, 1, False), _r("hidden_1", Verdict.SE, 2), _r("hidden_2", Verdict.AC, 2)])
    assert agg.verdict is Verdict.SE


def test_score_counts_tests_and_rounds_down() -> None:
    agg = aggregate([_r("visible", Verdict.AC, 1, False), _r("hidden_1", Verdict.WA, 2), _r("hidden_2", Verdict.WA, 2)])
    assert agg.score == 33.0
    agg = aggregate([_r("visible", Verdict.AC, 1, False), _r("hidden_1", Verdict.AC, 2), _r("hidden_2", Verdict.WA, 2)])
    assert agg.score == 66.0  # 2 of 3, floor (not 66.67, not weighted 60)
    agg = aggregate([_r("visible", Verdict.WA, 1, False), _r("hidden_1", Verdict.RE, 2), _r("hidden_2", Verdict.TLE, 2)])
    assert agg.score == 0.0


def test_mle_is_a_normal_failure() -> None:
    agg = aggregate([_r("visible", Verdict.AC, 1, False), _r("hidden_1", Verdict.MLE, 1)])
    assert agg.verdict is Verdict.MLE


def test_empty_results_rejected() -> None:
    with pytest.raises(ValueError):
        aggregate([])


def test_verdict_values_are_plain_strings() -> None:
    assert [v.value for v in Verdict] == ["AC", "WA", "RE", "TLE", "MLE", "CE", "SE"]
    assert Verdict("WA") is Verdict.WA
    assert f"{Verdict.AC}" == "AC"
