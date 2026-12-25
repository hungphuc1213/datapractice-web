# packages/grader/grader/explain.py
"""Learner-facing explanation of why ONE test passed or failed, safe for hidden tests.

`explain()` returns {"code": ..., "params": {...}} that the web renders in EN/VI. It may name
columns (they are part of the public statement) and say in which direction something is off,
but it never contains a cell value, a row count, a row number or anything else read from the
test data (architecture §8; decision 2026-11-17 "show every test, hide its data").

Codes (first failing check wins, same order as grader.compare):
  ok             output matches: same columns, same number of rows, same values
  column_count   params: expected, got (column counts are public: listed in the statement)
  column_names   params: missing [names], extra [names]
  column_order   right columns, wrong order
  row_count      params: direction "fewer" | "more"
  row_order      right rows, wrong order (order is checked for this problem)
  values         params: columns [names whose values differ], hint "null_vs_zero" | "rounding" | ""
  row_mix        every column holds the right values, but they are combined into the wrong rows
"""

from __future__ import annotations

from collections import Counter
from typing import Any

import pandas as pd

from grader.compare import _multiset_equal, _numeric_columns, _sort_key, cells_equal
from grader.normalize import Cell, frame_rows, normalize_column_name, normalize_frame
from grader.spec import CheckerConfig


def _r(code: str, **params: Any) -> dict[str, Any]:
    return {"code": code, "params": params}


def align_rows(actual: list[tuple[Cell, ...]], expected: list[tuple[Cell, ...]]) -> list[tuple[Cell, ...]]:
    """`actual` in the row order of `expected`, for explanations only (never for the verdict).

    One wrong number in the ORDER BY column moves whole rows. Compared by position, every column then looks wrong,
    although the learner has a single mistake. When a column (or the first columns together) identifies the rows on
    both sides, rows are paired by it. Returns `actual` unchanged when no such key exists.
    """
    if not expected or len(actual) != len(expected):
        return actual
    width = len(expected[0])
    text = [i for i in range(width) if all(isinstance(r[i], str) for r in expected)]
    candidates = [(i,) for i in text] + [(0,)] + [tuple(range(k)) for k in range(2, width)]
    for idx in candidates:
        by_key = {tuple(_sort_key(r[i]) for i in idx): r for r in actual}
        wanted = [tuple(_sort_key(r[i]) for i in idx) for r in expected]
        if len(by_key) == len(actual) and set(wanted) == set(by_key):
            return [by_key[k] for k in wanted]
    return actual


def _column_equal(a: list[Cell], e: list[Cell], numeric: bool, tol: float, ordered: bool) -> bool:
    if ordered:
        return all(cells_equal(x, y, tol) for x, y in zip(a, e, strict=True))
    if not numeric:
        return Counter(map(repr, a)) == Counter(map(repr, e))
    rows_a = [(v,) for v in a]
    rows_e = [(v,) for v in e]
    return _multiset_equal(rows_a, rows_e, {0}, tol)


def _hint(a: list[Cell], e: list[Cell], numeric: bool, tol: float, ordered: bool) -> str:
    """A safe nudge for one differing column; derived from the data, but reveals none of it."""
    if not numeric:
        return ""
    a_null, e_null = sum(v is None for v in a), sum(v is None for v in e)
    a_zero, e_zero = sum(v == 0 for v in a if v is not None), sum(v == 0 for v in e if v is not None)
    if (e_null > a_null and a_zero > e_zero) or (a_null > e_null and e_zero > a_zero):
        return "null_vs_zero"
    for digits in (0, 1):
        ra = [None if v is None else round(float(v), digits) for v in a]
        re_ = [None if v is None else round(float(v), digits) for v in e]
        if _column_equal(ra, re_, True, 1e-9, ordered):  # equal once both sides are rounded the same way
            return "rounding"
    return ""


def explain(actual: pd.DataFrame, expected: pd.DataFrame, cfg: CheckerConfig) -> dict[str, Any]:
    """Why `actual` matches `expected` or not, without any test data (see module docstring)."""
    actual = normalize_frame(actual)
    expected = normalize_frame(expected)
    act_names = [normalize_column_name(c) for c in actual.columns]
    exp_names = [normalize_column_name(c) for c in expected.columns]
    if len(act_names) != len(exp_names):
        extra = {}
        if cfg.check_column_names:
            extra = {
                "missing": [c for c in exp_names if c not in act_names],
                "extra": [c for c in act_names if c not in exp_names],
            }
        return _r("column_count", expected=len(exp_names), got=len(act_names), **extra)
    if cfg.check_column_names and act_names != exp_names:
        if sorted(act_names) == sorted(exp_names):
            return _r("column_order")
        return _r(
            "column_names",
            missing=[c for c in exp_names if c not in act_names],
            extra=[c for c in act_names if c not in exp_names],
        )
    if len(actual) != len(expected):
        return _r("row_count", direction="fewer" if len(actual) < len(expected) else "more")

    act_rows, exp_rows = frame_rows(actual), frame_rows(expected)
    width = expected.shape[1]
    numeric = _numeric_columns(act_rows, exp_rows, width)
    if cfg.null_equals_zero and numeric:
        act_rows = [tuple(0 if (i in numeric and v is None) else v for i, v in enumerate(r)) for r in act_rows]
        exp_rows = [tuple(0 if (i in numeric and v is None) else v for i, v in enumerate(r)) for r in exp_rows]
    tol = cfg.float_tolerance
    multiset_ok = _multiset_equal(act_rows, exp_rows, numeric, tol)
    if cfg.order_matters:
        if all(all(cells_equal(x, y, tol) for x, y in zip(a, e, strict=True)) for a, e in zip(act_rows, exp_rows, strict=True)):
            return _r("ok")
        if multiset_ok:
            return _r("row_order")
    elif multiset_ok:
        return _r("ok")

    if cfg.order_matters:  # a wrong sort value moves whole rows: name the wrong columns, not every column
        act_rows = align_rows(act_rows, exp_rows)
    names = [str(c) for c in expected.columns]
    bad: list[str] = []
    hints: list[str] = []
    for i in range(width):
        a = [r[i] for r in act_rows]
        e = [r[i] for r in exp_rows]
        if not _column_equal(a, e, i in numeric, tol, cfg.order_matters):
            bad.append(names[i])
            hints.append(_hint(a, e, i in numeric, tol, cfg.order_matters))
    if not bad:
        return _r("row_mix")
    hint = next((h for h in hints if h), "")
    return _r("values", columns=bad, hint=hint)
