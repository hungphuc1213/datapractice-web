# packages/grader/tests/test_compare.py
from __future__ import annotations

import pandas as pd
import pytest

from grader.compare import ReasonCode, compare_frames
from grader.spec import CheckerConfig
from grader.verdict import Verdict

UNORDERED = CheckerConfig(order_matters=False, check_column_names=True, float_tolerance=1e-6)
ORDERED = CheckerConfig(order_matters=True, check_column_names=True, float_tolerance=1e-6)


def df(rows: list[tuple[object, ...]], columns: list[str]) -> pd.DataFrame:
    return pd.DataFrame({i: pd.Series([r[i] for r in rows], dtype=object) for i in range(len(columns))}).set_axis(
        columns, axis=1
    )


EXP = df([("F&B", 817000, 10), ("Grocery", 1620000, 5), ("Electronics", 7490000, 2)], ["category", "rev", "cnt"])


# ---------------------------------------------------------------- must be AC


def test_ac_identical() -> None:
    assert compare_frames(EXP, EXP, UNORDERED) == (Verdict.AC, "ok")


def test_ac_different_row_order_when_order_does_not_matter() -> None:
    shuffled = EXP.iloc[[2, 0, 1]].reset_index(drop=True)
    assert compare_frames(shuffled, EXP, UNORDERED)[0] is Verdict.AC


def test_ac_int_vs_float_same_value() -> None:
    actual = df(
        [("F&B", 817000.0, 10.0), ("Grocery", 1620000.0, 5), ("Electronics", 7490000, 2.0)], EXP.columns.tolist()
    )
    assert compare_frames(actual, EXP, UNORDERED)[0] is Verdict.AC


def test_ac_column_alias_case_and_spaces() -> None:
    actual = EXP.set_axis(["Category", " REV", "Cnt "], axis=1)
    assert compare_frames(actual, EXP, UNORDERED)[0] is Verdict.AC


def test_ac_hugeint_python_int_vs_int64() -> None:
    expected = pd.DataFrame({"total": pd.Series([10**12, 5], dtype="int64")})
    actual = df([(10**12,), (5,)], ["total"])  # Python ints, as psycopg returns BIGINT
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.AC


def test_ac_float_within_tolerance() -> None:
    expected = df([(1, 33.333333)], ["k", "pct"])
    actual = df([(1, 33.3333334)], ["k", "pct"])
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.AC


def test_ac_nan_and_none_are_both_null() -> None:
    expected = df([(1, None)], ["k", "v"])
    actual = pd.DataFrame({"k": [1], "v": [float("nan")]})
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.AC


def test_ac_multiset_with_duplicates_same_counts() -> None:
    expected = df([("a", 1), ("a", 1), ("b", 2)], ["k", "v"])
    actual = df([("b", 2), ("a", 1), ("a", 1)], ["k", "v"])
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.AC


def test_ac_tolerance_does_not_break_multiset_sorting() -> None:
    # Same exact key, floats within tolerance but in crossed order: greedy fallback must match.
    expected = df([("a", 1.0, "x"), ("a", 1.0000000001, "y")], ["k", "f", "tag"])
    actual = df([("a", 1.0000000001, "x"), ("a", 1.0, "y")], ["k", "f", "tag"])
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.AC


def test_ac_null_equals_zero_when_enabled() -> None:
    cfg = CheckerConfig(null_equals_zero=True)
    expected = df([(1, 0), (2, 5)], ["k", "v"])
    actual = df([(1, None), (2, 5)], ["k", "v"])
    assert compare_frames(actual, expected, cfg)[0] is Verdict.AC


def test_ac_names_ignored_when_check_column_names_false() -> None:
    cfg = CheckerConfig(check_column_names=False)
    actual = EXP.set_axis(["a", "b", "c"], axis=1)
    assert compare_frames(actual, EXP, cfg)[0] is Verdict.AC


def test_ac_empty_result_both_sides() -> None:
    empty = df([], ["user_id", "full_name"])
    assert compare_frames(empty, empty, UNORDERED)[0] is Verdict.AC


def test_ac_ordered_same_order() -> None:
    assert compare_frames(EXP, EXP, ORDERED)[0] is Verdict.AC


# ---------------------------------------------------------------- must be WA


def test_wa_null_vs_zero_by_default() -> None:
    expected = df([(1, 0)], ["k", "v"])
    actual = df([(1, None)], ["k", "v"])
    verdict, reason = compare_frames(actual, expected, UNORDERED)
    assert verdict is Verdict.WA
    assert reason == ReasonCode.VALUE_MISMATCH.value


def test_wa_null_equals_zero_does_not_touch_string_columns() -> None:
    cfg = CheckerConfig(null_equals_zero=True)
    expected = df([("0",)], ["s"])
    actual = df([(None,)], ["s"])
    assert compare_frames(actual, expected, cfg)[0] is Verdict.WA


def test_wa_multiset_duplicate_counts_differ() -> None:
    # Same set of distinct rows, different multiplicities: must be WA (multiset, not set).
    expected = df([("a", 1), ("a", 1), ("b", 2)], ["k", "v"])
    actual = df([("a", 1), ("b", 2), ("b", 2)], ["k", "v"])
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.WA


def test_wa_float_outside_tolerance() -> None:
    expected = df([(1, 33.33)], ["k", "pct"])
    actual = df([(1, 33.34)], ["k", "pct"])
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.WA


def test_wa_value_off_by_one() -> None:
    actual = df([("F&B", 817001, 10), ("Grocery", 1620000, 5), ("Electronics", 7490000, 2)], EXP.columns.tolist())
    assert compare_frames(actual, EXP, UNORDERED)[0] is Verdict.WA


def test_wa_wrong_column_name() -> None:
    actual = EXP.set_axis(["category", "revenue", "cnt"], axis=1)
    verdict, reason = compare_frames(actual, EXP, UNORDERED)
    assert verdict is Verdict.WA
    assert reason == ReasonCode.COLUMN_NAMES_MISMATCH.value


def test_wa_wrong_column_order_with_names_checked() -> None:
    actual = EXP[["rev", "category", "cnt"]]
    verdict, reason = compare_frames(actual, EXP, UNORDERED)
    assert verdict is Verdict.WA
    assert reason == ReasonCode.COLUMN_ORDER_MISMATCH.value


@pytest.mark.parametrize("check_names", [True, False])
def test_wa_extra_column(check_names: bool) -> None:
    actual = EXP.assign(extra=1)
    cfg = CheckerConfig(check_column_names=check_names)
    verdict, reason = compare_frames(actual, EXP, cfg)
    assert verdict is Verdict.WA
    assert reason == ReasonCode.COLUMN_COUNT_MISMATCH.value


def test_wa_missing_column() -> None:
    verdict, reason = compare_frames(EXP[["category", "rev"]], EXP, UNORDERED)
    assert (verdict, reason) == (Verdict.WA, ReasonCode.COLUMN_COUNT_MISMATCH.value)


def test_wa_extra_row() -> None:
    actual = pd.concat([EXP, EXP.iloc[[0]]], ignore_index=True)
    verdict, reason = compare_frames(actual, EXP, UNORDERED)
    assert (verdict, reason) == (Verdict.WA, ReasonCode.ROW_COUNT_MISMATCH.value)


def test_wa_row_order_when_order_matters() -> None:
    shuffled = EXP.iloc[[2, 0, 1]].reset_index(drop=True)
    verdict, reason = compare_frames(shuffled, EXP, ORDERED)
    assert (verdict, reason) == (Verdict.WA, ReasonCode.ROW_ORDER_MISMATCH.value)


def test_wa_string_vs_number() -> None:
    expected = df([(1,)], ["v"])
    actual = df([("1",)], ["v"])
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.WA


def test_wa_string_case_matters() -> None:
    expected = df([("F&B",)], ["category"])
    actual = df([("f&b",)], ["category"])
    assert compare_frames(actual, expected, UNORDERED)[0] is Verdict.WA


# ---------------------------------------------------------------- reasons / hidden safety


def test_hidden_reasons_never_contain_values_or_counts() -> None:
    secret = df([("SECRET_VALUE_123", 987654)], ["name", "amount"])
    cases = [
        df([("other", 1)], ["name", "amount"]),  # value mismatch
        df([("SECRET_VALUE_123", 987654)] * 2, ["name", "amount"]),  # row count
        df([("x", 1)], ["nm", "amount"]),  # column names
    ]
    for actual in cases:
        verdict, reason = compare_frames(actual, secret, UNORDERED, include_details=False)
        assert verdict is Verdict.WA
        assert reason in {c.value for c in ReasonCode}
        for leaked in ("SECRET", "987654", "2", "amount", "nm"):
            assert leaked not in reason


def test_visible_reasons_have_details() -> None:
    actual = pd.concat([EXP, EXP.iloc[[0]]], ignore_index=True)
    _, reason = compare_frames(actual, EXP, UNORDERED, include_details=True)
    assert reason.startswith(ReasonCode.ROW_COUNT_MISMATCH.value)
    assert "expected 3 rows, got 4" in reason

    off = df([("F&B", 1, 10), ("Grocery", 1620000, 5), ("Electronics", 7490000, 2)], EXP.columns.tolist())
    _, reason = compare_frames(off, EXP, UNORDERED, include_details=True)
    assert "F&B" in reason

    _, reason = compare_frames(EXP.iloc[[1, 0, 2]].reset_index(drop=True), EXP, ORDERED, include_details=True)
    assert "row 1" in reason
