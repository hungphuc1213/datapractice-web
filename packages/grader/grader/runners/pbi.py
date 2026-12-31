# packages/grader/grader/runners/pbi.py
"""Power BI problems (course "pbi", decision 2026-12-16): practised on the web, no Power BI Desktop.

  mode "dax"  the code defines measures / calculated columns; grader.dax evaluates the problem's visual on the star
              schema built from the problem tables (relationships + date table from checker.pbi).
  mode "pq"   the code is a JSON list of Power Query steps; grader.powerquery applies them to the problem tables.

Both are interpreters written in Python: the learner's text is parsed, never executed. Runs in the sandbox like the
other problem types (grader-run --type pbi), with a step budget so a heavy formula ends as TLE instead of hanging.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pandas as pd

from grader.io import load_table_raw, parse_cell
from grader.runners import MAX_OUTPUT_ROWS, OutputTooLargeError, UserCompileError, UserRuntimeError, UserTimeoutError
from grader.spec import canonical_type

# Interpreter steps allowed per second of the problem's time limit (a step is one node evaluation or ~50 rows).
STEPS_PER_SECOND = 600_000


def load_python_tables(data_dir: Path, tables: Mapping[str, Mapping[str, str]]) -> dict[str, pd.DataFrame]:
    """Every declared table as plain Python values: int / float / str / datetime.date / bool / None."""
    out: dict[str, pd.DataFrame] = {}
    for name, cols in tables.items():
        raw = load_table_raw(data_dir / f"{name}.csv", cols)
        data: dict[str, pd.Series] = {}
        for col, col_type in cols.items():
            t = canonical_type(col_type)
            values = [None if v is None else parse_cell(v, t) for v in raw[col]]
            if t.startswith("NUMERIC"):
                values = [None if v is None else float(v) for v in values]
            if t in ("SMALLINT", "INTEGER", "BIGINT") and None not in values:
                data[col] = pd.Series(values, dtype="int64")
            else:
                data[col] = pd.Series(values, dtype="object")
        out[name] = pd.DataFrame(data, index=pd.RangeIndex(len(raw)))
    return out


def run_pbi(
    code: str,
    tables: Mapping[str, Mapping[str, str]],
    data_dir: Path,
    spec: Any,
    *,
    max_rows: int = MAX_OUTPUT_ROWS,
    timeout_s: float | None = None,
) -> pd.DataFrame:
    data = load_python_tables(Path(data_dir), tables)
    budget = int(STEPS_PER_SECOND * (timeout_s or 5.0))
    if spec.mode == "dax":
        from grader.dax import DaxError, DaxTimeout, Model, Visual, evaluate_visual

        date_table = tuple(spec.date_table.split(".")) if spec.date_table else None
        try:
            model = Model(data, spec.relationship_tuples(), date_table,  # type: ignore[arg-type]
                          spec.relationship_tuples(inactive=True))
            visual = Visual(list(spec.visual.rows), list(spec.visual.values), dict(spec.visual.filters), spec.visual.total)
            result = evaluate_visual(model, code, visual, step_limit=budget)
        except DaxTimeout as exc:
            raise UserTimeoutError(str(exc)) from exc
        except DaxError as exc:
            raise UserCompileError(str(exc)) from exc
        except RecursionError as exc:
            raise UserCompileError("The formula is nested too deeply.") from exc
    else:
        from grader.powerquery import PqError, PqTimeout, run_steps

        try:
            result = run_steps(code, data, step_limit=budget)
        except PqTimeout as exc:
            raise UserTimeoutError(str(exc)) from exc
        except PqError as exc:
            raise UserRuntimeError(str(exc)) from exc
    if len(result) > max_rows:
        raise OutputTooLargeError()
    return result
