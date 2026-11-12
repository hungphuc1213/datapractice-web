# packages/grader/grader/normalize.py
"""Turn raw query/solve() results into a canonical frame before comparing (architecture §3).

Canonical cell values are exactly one of: None, bool, int, float, str.
  - NULL / NaN / pd.NA / NaT                -> None
  - any integer (Python, numpy)             -> int (columns become pandas Int64 when in range)
  - Decimal (PostgreSQL NUMERIC, e.g. SUM(bigint), AVG, ROUND(x, 2)) -> float
  - float / numpy floating                  -> float (NaN -> None)
  - date                                    -> 'YYYY-MM-DD'
  - datetime / pd.Timestamp                 -> 'YYYY-MM-DD' at midnight, else ISO 'YYYY-MM-DD HH:MM:SS[.ffffff]'
  - str                                     -> stripped of leading/trailing whitespace
  - anything else (time, interval, list...) -> str(value)

Canonical column kinds (pandas dtype): Int64, Float64, boolean, or object (str/None).
A column whose non-null values mix kinds (e.g. int and str) becomes a string column.
The same function runs in the sandbox (before writing result.arrow) and in the worker/scripts
(after reading it), so it must be idempotent.
"""

from __future__ import annotations

import datetime as dt
import math
from decimal import Decimal
from typing import Any

import numpy as np
import pandas as pd

Cell = None | bool | int | float | str

_INT64_MIN = -(2**63)
_INT64_MAX = 2**63 - 1


def normalize_column_name(name: object) -> str:
    """Column names are compared case-insensitively and without surrounding whitespace."""
    return str(name).strip().lower()


def _format_datetime(value: dt.datetime) -> str:
    if value.tzinfo is not None:
        value = value.astimezone(dt.UTC).replace(tzinfo=None)
    if value.time() == dt.time(0, 0):
        # DATE vs TIMESTAMP-at-midnight (e.g. date_trunc results) are treated as equal.
        return value.date().isoformat()
    return value.isoformat(sep=" ")


def normalize_value(value: Any) -> Cell:
    """Map one raw cell to its canonical value (see module docstring)."""
    if value is None or value is pd.NA or value is pd.NaT:
        return None
    if isinstance(value, bool | np.bool_):
        return bool(value)
    if isinstance(value, int | np.integer):
        return int(value)
    if isinstance(value, Decimal):
        if value.is_nan():
            return None
        return float(value)
    if isinstance(value, float | np.floating):
        f = float(value)
        return None if math.isnan(f) else f
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, pd.Timestamp):
        if pd.isna(value):
            return None
        return _format_datetime(value.to_pydatetime())
    if isinstance(value, np.datetime64):
        if np.isnat(value):
            return None
        return _format_datetime(pd.Timestamp(value).to_pydatetime())
    if isinstance(value, dt.datetime):
        return _format_datetime(value)
    if isinstance(value, dt.date):
        return value.isoformat()
    if isinstance(value, bytes):
        return value.hex()
    return str(value).strip()


def column_kind(values: list[Cell]) -> str:
    """Kind of a canonical column: 'int', 'float', 'bool', 'str' or 'null' (all None)."""
    non_null = [v for v in values if v is not None]
    if not non_null:
        return "null"
    if all(isinstance(v, bool) for v in non_null):
        return "bool"
    if all(isinstance(v, int) and not isinstance(v, bool) for v in non_null):
        if all(_INT64_MIN <= v <= _INT64_MAX for v in non_null):  # type: ignore[operator]
            return "int"
        return "float"  # out of int64 range: keep magnitude, lose exactness
    if all(isinstance(v, int | float) and not isinstance(v, bool) for v in non_null):
        return "float"
    return "str"


def _build_series(values: list[Cell], kind: str) -> pd.Series:
    if kind == "int":
        return pd.Series(values, dtype="Int64")
    if kind == "float":
        return pd.Series([None if v is None else float(v) for v in values], dtype="Float64")
    if kind == "bool":
        return pd.Series(values, dtype="boolean")
    if kind == "str":
        text = [None if v is None else (v if isinstance(v, str) else _cell_to_str(v)) for v in values]
        return pd.Series(text, dtype=object)
    return pd.Series(values, dtype=object)  # all-null column


def _cell_to_str(value: Cell) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def normalize_frame(df: pd.DataFrame) -> pd.DataFrame:
    """Return a new frame with canonical values and dtypes.

    Column labels are kept as given (stringified) so they can be shown to learners; compare
    normalizes them with `normalize_column_name`. Duplicate labels are preserved. The index is
    dropped (results are compared by rows, not by index).
    """
    names = [str(c) for c in df.columns]
    series: list[pd.Series] = []
    for i in range(df.shape[1]):
        values = [normalize_value(v) for v in df.iloc[:, i].tolist()]
        series.append(_build_series(values, column_kind(values)))
    if not series:
        return pd.DataFrame(index=pd.RangeIndex(len(df)))
    out = pd.concat(series, axis=1, ignore_index=True)
    out.columns = pd.Index(names, dtype=object)
    return out


def frame_rows(df: pd.DataFrame) -> list[tuple[Cell, ...]]:
    """Rows of a (normalized) frame as tuples of canonical cells."""
    columns = [[normalize_value(v) for v in df.iloc[:, i].tolist()] for i in range(df.shape[1])]
    if not columns:
        return [() for _ in range(len(df))]
    return list(zip(*columns, strict=True))
