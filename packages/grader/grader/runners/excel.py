# packages/grader/grader/runners/excel.py
"""Excel runner (architecture §7): learner formulas -> Univer formula engine -> answer table.

  1. parse the answer `{"B2": "=...", ...}`; only template-editable cells (else CE)
  2. load every table of the test by its declared schema (grader.io), DATE/TIMESTAMP -> Excel serial
  3. send sheets + Answer sheet to `run.mjs` (Node, Univer headless) on stdin, read values on stdout
  4. formula that does not parse => CE; the target range becomes a DataFrame
     (row 1 = header labels, trailing blank rows dropped, "" -> NULL, errors -> "#DIV/0!" text)

The Node process is the engine; this module is the contract. In the sandbox image and the
worker/tools image the script lives at /opt/excel/run.mjs next to its node_modules; elsewhere
(dev, CI) `sandboxes/excel/run.mjs` after `npm install` in that folder. Override: GRADER_EXCEL_SCRIPT,
GRADER_NODE.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
from collections.abc import Mapping
from decimal import Decimal
from pathlib import Path
from typing import Any

import pandas as pd

from grader.excel.template import ExcelTemplate, cell_ref, parse_formulas, parse_template, target_range
from grader.io import parse_cell, read_csv_rows
from grader.normalize import normalize_frame
from grader.runners import MAX_OUTPUT_ROWS, OutputTooLargeError, UserCompileError, UserTimeoutError
from grader.spec import validate_tables_schema

EXCEL_EPOCH = dt.datetime(1899, 12, 30)
_DEFAULT_SCRIPT = Path("/opt/excel/run.mjs")
_REPO_SCRIPT = Path(__file__).resolve().parents[4] / "sandboxes" / "excel" / "run.mjs"


class ExcelEngineError(RuntimeError):
    """The Node / Univer process failed (infrastructure => SE, never the learner's fault)."""


def engine_script() -> Path:
    env = os.environ.get("GRADER_EXCEL_SCRIPT")
    if env:
        return Path(env)
    return _DEFAULT_SCRIPT if _DEFAULT_SCRIPT.is_file() else _REPO_SCRIPT


def engine_available() -> tuple[bool, str]:
    """(available, reason) — used by validate_problems.py to SKIP instead of FAIL without Node."""
    script = engine_script()
    if not script.is_file():
        return False, f"{script} not found"
    if not (script.parent / "node_modules" / "@univerjs" / "core").is_dir():
        return False, f"the Univer engine is not installed next to {script} (npm install in {script.parent})"
    try:
        subprocess.run(
            [os.environ.get("GRADER_NODE", "node"), "--version"], capture_output=True, check=True, timeout=10
        )
    except (OSError, subprocess.SubprocessError):
        return False, "node is not installed"
    return True, ""


def to_sheet_value(value: Any) -> Any:
    """Python cell -> JSON value Univer understands (dates become Excel serial numbers)."""
    if value is None:
        return None
    if isinstance(value, bool | int | float | str):
        return value
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, dt.datetime):
        delta = value - EXCEL_EPOCH
        return delta.days + delta.seconds / 86400 + delta.microseconds / 86_400_000_000
    if isinstance(value, dt.date):
        return (value - EXCEL_EPOCH.date()).days
    return str(value)


def load_sheets(tables: Mapping[str, Mapping[str, str]], input_dir: Path) -> list[dict[str, Any]]:
    """[{name, rows}] with the header as row 1, typed values from row 2."""
    sheets = []
    for table, columns in tables.items():
        raw = read_csv_rows(input_dir / f"{table}.csv", columns)
        types = list(columns.values())
        rows: list[list[Any]] = [list(columns)]
        for record in raw:
            rows.append(
                [None if t is None else to_sheet_value(parse_cell(t, ty)) for t, ty in zip(record, types, strict=True)]
            )
        sheets.append({"name": table, "rows": rows})
    return sheets


def answer_rows(
    template: ExcelTemplate, formulas: Mapping[tuple[int, int], str], target: tuple[int, int, int, int]
) -> list[list[Any]]:
    """2-D content of the Answer sheet: template fixed cells + the answer's cells."""
    cells: dict[tuple[int, int], Any] = dict(template.fixed_cells())
    cells.update(formulas)
    n_rows = max([target[2] + 1, *(r + 1 for r, _ in cells)])
    n_cols = max([target[3] + 1, *(c + 1 for _, c in cells)])
    grid: list[list[Any]] = [[None] * n_cols for _ in range(n_rows)]
    for (r, c), v in cells.items():
        grid[r][c] = v
    return grid


def _call_engine(payload: dict[str, Any], timeout_s: float | None) -> dict[str, Any]:
    cmd = [os.environ.get("GRADER_NODE", "node"), str(engine_script())]
    try:
        proc = subprocess.run(
            cmd,
            input=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            capture_output=True,
            timeout=timeout_s,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise UserTimeoutError("Time limit exceeded while calculating the sheet.") from exc
    except OSError as exc:
        raise ExcelEngineError(f"cannot start the Excel engine: {exc}") from exc
    if proc.returncode != 0:
        raise ExcelEngineError(
            f"Excel engine exited with {proc.returncode}: {proc.stderr.decode('utf-8', 'replace')[-2000:]}"
        )
    try:
        result = json.loads(proc.stdout.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ExcelEngineError("Excel engine returned invalid JSON") from exc
    if not isinstance(result, dict):
        raise ExcelEngineError("Excel engine returned an unexpected payload")
    return result


def _cell_value(value: Any) -> Any:
    if isinstance(value, dict):  # {"error": "#N/A"}
        return str(value.get("error") or "#ERROR!")
    if isinstance(value, str) and value == "":
        return None
    if isinstance(value, float) and value.is_integer() and abs(value) < 2**53:
        return int(value)
    return value


def frame_from_values(values: list[list[Any]], max_rows: int = MAX_OUTPUT_ROWS) -> pd.DataFrame:
    """Target range values (header row first) -> normalized DataFrame."""
    if not values:
        raise ExcelEngineError("Excel engine returned no values")
    header = [str(_cell_value(v) if _cell_value(v) is not None else "") for v in values[0]]
    body = [[_cell_value(v) for v in row] for row in values[1:]]
    while body and all(v is None for v in body[-1]):
        body.pop()
    if len(body) > max_rows:
        raise OutputTooLargeError()
    df = pd.DataFrame(body, columns=pd.Index(header, dtype=object)) if body else pd.DataFrame(columns=header)
    return normalize_frame(df)


def run_excel(
    code: str,
    tables: Mapping[str, Mapping[str, str]],
    input_dir: str | Path,
    template: ExcelTemplate | str,
    target_cells: list[str],
    *,
    max_rows: int = MAX_OUTPUT_ROWS,
    timeout_s: float | None = None,
) -> pd.DataFrame:
    """Evaluate the answer on one test's input and return the answer table (see module docstring)."""
    tables = validate_tables_schema(dict(tables))  # type: ignore[arg-type]
    tpl = parse_template(template) if isinstance(template, str) else template
    target = target_range(target_cells)
    try:
        formulas = parse_formulas(code, tpl)
    except ValueError as exc:
        raise UserCompileError(str(exc)) from exc

    sheets = load_sheets(tables, Path(input_dir))
    sheets.append({"name": tpl.answer_sheet, "rows": answer_rows(tpl, formulas, target)})
    payload = {
        "sheets": sheets,
        "answer_sheet": tpl.answer_sheet,
        "target": list(target),
        "formula_cells": [[r, c] for (r, c), v in formulas.items() if v.startswith("=")],
    }
    result = _call_engine(payload, timeout_s)
    invalid = result.get("invalid") or []
    if invalid:
        first = invalid[0]
        ref = cell_ref(int(first[0]), int(first[1]))
        raise UserCompileError(f"Cell {ref}: the formula cannot be parsed. Check brackets, commas and quotes.")
    values = result.get("values")
    if not isinstance(values, list):
        raise ExcelEngineError("Excel engine returned no values")
    return frame_from_values(values, max_rows=max_rows)


__all__ = ["ExcelEngineError", "engine_available", "engine_script", "frame_from_values", "run_excel", "to_sheet_value"]
