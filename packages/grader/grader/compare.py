# packages/grader/grader/compare.py
"""Compare a learner's result frame with the expected frame (architecture §3).

Order of checks (stops at the first failure):
  1. column count; if check_column_names: column names (case-insensitive, stripped, in order)
  2. row count
  3. cell values: positional when order_matters, otherwise as a multiset (duplicates counted)

Numbers: int and float are both "numeric"; int vs int compares exactly, anything involving a
float uses math.isclose(rel_tol=float_tolerance, abs_tol=float_tolerance).
NULL equals only NULL, unless null_equals_zero is set (then NULL == 0 in numeric columns).

Returned reasons start with a stable code (`ReasonCode`). With include_details=False (always the
case for hidden tests) the reason is the bare code: no values, counts or column names, so it can
never leak hidden data even if it ends up in the wrong place.
"""

from __future__ import annotations

import math
from collections import defaultdict
from enum import StrEnum

import pandas as pd

from grader.normalize import Cell, frame_rows, normalize_column_name, normalize_frame
from grader.spec import CheckerConfig
from grader.verdict import Verdict

# Greedy tolerance matching inside one group is O(n^2); only attempted for groups this small.
_GREEDY_MATCH_LIMIT = 500


class ReasonCode(StrEnum):
    OK = "ok"
    COLUMN_COUNT_MISMATCH = "column count mismatch"
    COLUMN_NAMES_MISMATCH = "column names mismatch"
    COLUMN_ORDER_MISMATCH = "column order mismatch"
    ROW_COUNT_MISMATCH = "row count mismatch"
    VALUE_MISMATCH = "value mismatch"
    ROW_ORDER_MISMATCH = "row order mismatch"


def _reason(code: ReasonCode, detail: str | None, include_details: bool) -> str:
    if include_details and detail:
        return f"{code.value}: {detail}"
    return code.value


def _is_number(value: Cell) -> bool:
    return isinstance(value, int | float) and not isinstance(value, bool)


def cells_equal(a: Cell, b: Cell, tol: float) -> bool:
    """Equality of two canonical cells under the numeric tolerance."""
    if a is None or b is None:
        return a is None and b is None
    if _is_number(a) and _is_number(b):
        if isinstance(a, int) and isinstance(b, int):
            return a == b
        fa, fb = float(a), float(b)
        if math.isinf(fa) or math.isinf(fb):
            return fa == fb
        return math.isclose(fa, fb, rel_tol=tol, abs_tol=tol)
    if isinstance(a, bool) and isinstance(b, bool):
        return a == b
    if isinstance(a, str) and isinstance(b, str):
        return a == b
    return False


def _sort_key(value: Cell) -> tuple[int, float | str]:
    """Total order over mixed canonical cells: NULL < bool < number < str."""
    if value is None:
        return (0, 0.0)
    if isinstance(value, bool):
        return (1, float(value))
    if _is_number(value):
        return (2, float(value))
    return (3, str(value))


def _numeric_columns(actual: list[tuple[Cell, ...]], expected: list[tuple[Cell, ...]], width: int) -> set[int]:
    """Columns whose non-null cells are numbers on both sides (and that have at least one)."""
    numeric: set[int] = set()
    for i in range(width):
        values = [r[i] for r in actual if r[i] is not None] + [r[i] for r in expected if r[i] is not None]
        if values and all(_is_number(v) for v in values):
            numeric.add(i)
    return numeric


def _null_to_zero(rows: list[tuple[Cell, ...]], columns: set[int]) -> list[tuple[Cell, ...]]:
    return [tuple(0 if (i in columns and v is None) else v for i, v in enumerate(r)) for r in rows]


def _rows_equal(a: tuple[Cell, ...], b: tuple[Cell, ...], tol: float) -> bool:
    return all(cells_equal(x, y, tol) for x, y in zip(a, b, strict=True))


def _greedy_match(actual: list[tuple[Cell, ...]], expected: list[tuple[Cell, ...]], tol: float) -> bool:
    remaining = list(actual)
    for exp_row in expected:
        for j, act_row in enumerate(remaining):
            if _rows_equal(act_row, exp_row, tol):
                del remaining[j]
                break
        else:
            return False
    return not remaining


def _first_unmatched(
    actual: list[tuple[Cell, ...]], expected: list[tuple[Cell, ...]], tol: float
) -> tuple[Cell, ...] | None:
    """An expected row with no tolerant match in actual (for visible-test details only)."""
    remaining = list(actual)
    for exp_row in sorted(expected, key=lambda r: tuple(_sort_key(v) for v in r)):
        for j, act_row in enumerate(remaining):
            if _rows_equal(act_row, exp_row, tol):
                del remaining[j]
                break
        else:
            return exp_row
    return None


def _multiset_equal(
    actual: list[tuple[Cell, ...]], expected: list[tuple[Cell, ...]], numeric: set[int], tol: float
) -> bool:
    """Multiset equality with tolerance on numeric columns.

    Rows are grouped by their exact (non-numeric) cells; inside a group, rows are sorted by the
    numeric cells and compared pairwise, falling back to greedy matching for small groups when
    tolerance makes sort order ambiguous.
    """
    width = len(expected[0]) if expected else 0
    exact_idx = [i for i in range(width) if i not in numeric]
    num_idx = sorted(numeric)

    def group(rows: list[tuple[Cell, ...]]) -> dict[tuple[tuple[int, float | str], ...], list[tuple[Cell, ...]]]:
        groups: dict[tuple[tuple[int, float | str], ...], list[tuple[Cell, ...]]] = defaultdict(list)
        for r in rows:
            groups[tuple(_sort_key(r[i]) for i in exact_idx)].append(r)
        return groups

    act_groups, exp_groups = group(actual), group(expected)
    if act_groups.keys() != exp_groups.keys():
        return False
    for key, exp_rows in exp_groups.items():
        act_rows = act_groups[key]
        if len(act_rows) != len(exp_rows):
            return False
        if not num_idx:
            continue
        num_key = lambda r: tuple(_sort_key(r[i]) for i in num_idx)  # noqa: E731
        a_sorted, e_sorted = sorted(act_rows, key=num_key), sorted(exp_rows, key=num_key)
        if all(_rows_equal(a, e, tol) for a, e in zip(a_sorted, e_sorted, strict=True)):
            continue
        if len(exp_rows) <= _GREEDY_MATCH_LIMIT and _greedy_match(act_rows, exp_rows, tol):
            continue
        return False
    return True


def _check_columns(
    actual: pd.DataFrame, expected: pd.DataFrame, cfg: CheckerConfig, include_details: bool
) -> str | None:
    act_names = [normalize_column_name(c) for c in actual.columns]
    exp_names = [normalize_column_name(c) for c in expected.columns]
    if len(act_names) != len(exp_names):
        detail = f"expected {len(exp_names)} columns, got {len(act_names)}"
        if cfg.check_column_names:
            missing = [c for c in exp_names if c not in act_names]
            extra = [c for c in act_names if c not in exp_names]
            detail += f" (missing {missing}, extra {extra})"
        return _reason(ReasonCode.COLUMN_COUNT_MISMATCH, detail, include_details)
    if cfg.check_column_names and act_names != exp_names:
        if sorted(act_names) == sorted(exp_names):
            return _reason(ReasonCode.COLUMN_ORDER_MISMATCH, f"expected {exp_names}, got {act_names}", include_details)
        missing = [c for c in exp_names if c not in act_names]
        extra = [c for c in act_names if c not in exp_names]
        return _reason(ReasonCode.COLUMN_NAMES_MISMATCH, f"missing {missing}, unexpected {extra}", include_details)
    return None


def compare_frames(
    actual: pd.DataFrame,
    expected: pd.DataFrame,
    cfg: CheckerConfig,
    *,
    include_details: bool = False,
) -> tuple[Verdict, str]:
    """Judge `actual` against `expected`. Returns (AC|WA, reason).

    Pass include_details=True only for the visible test: details may contain values and counts.
    Both frames are normalized here, so raw PostgreSQL (psycopg) / pandas results are accepted.
    """
    actual = normalize_frame(actual)
    expected = normalize_frame(expected)

    column_problem = _check_columns(actual, expected, cfg, include_details)
    if column_problem is not None:
        return Verdict.WA, column_problem

    if len(actual) != len(expected):
        return Verdict.WA, _reason(
            ReasonCode.ROW_COUNT_MISMATCH, f"expected {len(expected)} rows, got {len(actual)}", include_details
        )

    act_rows, exp_rows = frame_rows(actual), frame_rows(expected)
    width = expected.shape[1]
    numeric = _numeric_columns(act_rows, exp_rows, width)
    if cfg.null_equals_zero and numeric:
        act_rows, exp_rows = _null_to_zero(act_rows, numeric), _null_to_zero(exp_rows, numeric)
    tol = cfg.float_tolerance
    names = [str(c) for c in expected.columns]

    if cfg.order_matters:
        for r, (a_row, e_row) in enumerate(zip(act_rows, exp_rows, strict=True)):
            for c, (a, e) in enumerate(zip(a_row, e_row, strict=True)):
                if not cells_equal(a, e, tol):
                    if _multiset_equal(act_rows, exp_rows, numeric, tol):
                        return Verdict.WA, _reason(
                            ReasonCode.ROW_ORDER_MISMATCH,
                            f"rows are correct but out of order (first at row {r + 1})",
                            include_details,
                        )
                    return Verdict.WA, _reason(
                        ReasonCode.VALUE_MISMATCH,
                        f"row {r + 1}, column {names[c]!r}: expected {e!r}, got {a!r}",
                        include_details,
                    )
        return Verdict.AC, ReasonCode.OK.value

    if _multiset_equal(act_rows, exp_rows, numeric, tol):
        return Verdict.AC, ReasonCode.OK.value
    detail: str | None = None
    if include_details:
        missing_row = _first_unmatched(act_rows, exp_rows, tol)
        if missing_row is not None:
            detail = f"expected row {dict(zip(names, missing_row, strict=True))} not found in output"
    return Verdict.WA, _reason(ReasonCode.VALUE_MISMATCH, detail, include_details)
