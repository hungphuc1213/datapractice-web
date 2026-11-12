# packages/grader/tests/test_normalize.py
from __future__ import annotations

import datetime as dt
from decimal import Decimal

import numpy as np
import pandas as pd

from grader.normalize import column_kind, frame_rows, normalize_column_name, normalize_frame, normalize_value


def test_nulls_collapse_to_none() -> None:
    for value in (
        None,
        float("nan"),
        np.nan,
        pd.NA,
        pd.NaT,
        np.float64("nan"),
        Decimal("NaN"),
        np.datetime64("NaT", "ns"),
    ):
        assert normalize_value(value) is None


def test_hugeint_python_int_stays_exact() -> None:
    # Large Python ints (e.g. from NUMERIC with scale 0 cast to int) stay exact.
    assert normalize_value(12345678901234567890) == 12345678901234567890
    assert normalize_value(np.int64(7)) == 7
    assert type(normalize_value(np.int32(7))) is int


def test_decimal_becomes_float() -> None:
    value = normalize_value(Decimal("12.50"))
    assert isinstance(value, float)
    assert value == 12.5


def test_bool_is_not_int() -> None:
    assert normalize_value(True) is True
    assert normalize_value(np.bool_(False)) is False


def test_strings_are_stripped_case_kept() -> None:
    assert normalize_value("  Hà Nội ") == "Hà Nội"


def test_dates_and_timestamps_to_iso() -> None:
    assert normalize_value(dt.date(2026, 1, 31)) == "2026-01-31"
    assert normalize_value(dt.datetime(2026, 1, 31, 0, 0)) == "2026-01-31"
    assert normalize_value(dt.datetime(2026, 1, 31, 8, 5, 1)) == "2026-01-31 08:05:01"
    assert normalize_value(pd.Timestamp("2026-02-01")) == "2026-02-01"
    assert normalize_value(np.datetime64("2026-02-01T10:00:00")) == "2026-02-01 10:00:00"


def test_column_name_normalization() -> None:
    assert normalize_column_name("  Total_Revenue ") == "total_revenue"


def test_column_kind() -> None:
    assert column_kind([1, 2, None]) == "int"
    assert column_kind([1, 2.5]) == "float"
    assert column_kind([True, None]) == "bool"
    assert column_kind([1, "a"]) == "str"
    assert column_kind([None, None]) == "null"
    assert column_kind([2**70]) == "float"


def test_normalize_frame_dtypes_and_values() -> None:
    raw = pd.DataFrame(
        {
            "cnt": pd.Series([1, None, 3], dtype=object),
            "amt": [Decimal("1.5"), Decimal("2"), None],
            "name": [" a", "b ", None],
            "d": [dt.date(2026, 1, 1), None, dt.date(2026, 1, 3)],
        }
    )
    out = normalize_frame(raw)
    assert str(out["cnt"].dtype) == "Int64"
    assert str(out["amt"].dtype) == "Float64"
    assert frame_rows(out) == [(1, 1.5, "a", "2026-01-01"), (None, 2.0, "b", None), (3, None, None, "2026-01-03")]


def test_normalize_frame_keeps_duplicate_column_names_and_drops_index() -> None:
    raw = pd.DataFrame([[1, 2]], columns=["x", "x"], index=[42])
    out = normalize_frame(raw)
    assert list(out.columns) == ["x", "x"]
    assert list(out.index) == [0]


def test_normalize_frame_is_idempotent() -> None:
    raw = pd.DataFrame({"a": [1, None], "b": [0.1, float("nan")], "c": ["x", None]})
    once = normalize_frame(raw)
    twice = normalize_frame(once)
    assert frame_rows(once) == frame_rows(twice)
    assert list(once.dtypes.astype(str)) == list(twice.dtypes.astype(str))


def test_empty_frame() -> None:
    out = normalize_frame(pd.DataFrame({"a": [], "b": []}))
    assert list(out.columns) == ["a", "b"]
    assert len(out) == 0
    assert frame_rows(out) == []
