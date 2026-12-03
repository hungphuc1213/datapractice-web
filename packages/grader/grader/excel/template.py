# packages/grader/grader/excel/template.py
"""Excel problem format (architecture §3, §7; Open decision #4 closed 2026-11-18).

Files of an excel problem:
  template.json            layout of the `Answer` sheet (this module: ExcelTemplate)
  solution_formulas.json   {"B2": "=SUMIFS(orders!D:D, orders!C:C, A2)", ...}   (author, never sent to the web)
  wrong_solutions/*.json   same shape + optional "bug" / "bug_vi" notes
  problem.yaml             checker.target_cells: ["A1:B6"]  exactly ONE range on the Answer sheet

Sheets: every declared table becomes a read-only sheet named after the table, header in row 1,
data from row 2 (DATE/TIMESTAMP as Excel serial numbers). The Answer sheet holds the template's
fixed cells (labels / given inputs) and the learner's formulas in `editable` cells.

Result: the target range is read as a TABLE: row 1 = column names (fixed header labels), rows 2..
= values; trailing blank rows are dropped (dynamic arrays spill a variable number of rows). The
table then goes through the same compare / explain / samples pipeline as SQL and Python.
"""

from __future__ import annotations

import json
import re
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

ANSWER_SHEET: Literal["Answer"] = "Answer"
MAX_FORMULA_CHARS = 1000
MAX_LEARNER_CELLS = 2000
MAX_TEMPLATE_ROWS = 1000
MAX_TEMPLATE_COLS = 52  # A..AZ
NOTE_KEYS = frozenset({"bug", "bug_vi"})  # allowed non-cell keys in wrong_solutions/*.json

_CELL_RE = re.compile(r"^([A-Z]{1,3})([1-9][0-9]{0,6})$")
_RANGE_RE = re.compile(r"^([A-Z]{1,3}[1-9][0-9]{0,6})(?::([A-Z]{1,3}[1-9][0-9]{0,6}))?$")

Cell = tuple[int, int]  # (row, col), 0-based
Range = tuple[int, int, int, int]  # (row1, col1, row2, col2), 0-based, inclusive


def col_index(letters: str) -> int:
    """'A' -> 0, 'Z' -> 25, 'AA' -> 26."""
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def col_letters(index: int) -> str:
    """0 -> 'A', 26 -> 'AA'."""
    out = ""
    n = index + 1
    while n:
        n, rem = divmod(n - 1, 26)
        out = chr(65 + rem) + out
    return out


def parse_cell(ref: str) -> Cell:
    """'B2' -> (1, 1). Raises ValueError for anything that is not a plain A1 reference."""
    m = _CELL_RE.match(ref.strip().upper())
    if not m:
        raise ValueError(f"invalid cell reference {ref!r} (expected e.g. B2)")
    return int(m.group(2)) - 1, col_index(m.group(1))


def cell_ref(row: int, col: int) -> str:
    return f"{col_letters(col)}{row + 1}"


def parse_range(ref: str) -> Range:
    """'A1:B6' -> (0, 0, 5, 1); a single cell 'C3' is a 1x1 range."""
    m = _RANGE_RE.match(ref.strip().upper())
    if not m:
        raise ValueError(f"invalid range {ref!r} (expected e.g. A1:B6)")
    r1, c1 = parse_cell(m.group(1))
    r2, c2 = parse_cell(m.group(2) or m.group(1))
    if r2 < r1 or c2 < c1:
        raise ValueError(f"invalid range {ref!r}: the end must be below/right of the start")
    return r1, c1, r2, c2


def in_range(cell: Cell, rng: Range) -> bool:
    return rng[0] <= cell[0] <= rng[2] and rng[1] <= cell[1] <= rng[3]


class ColumnFormat(BaseModel):
    """Display hint for the web sheet (never used for grading)."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    format: Literal["general", "number", "percent", "date", "text", "boolean"] = "general"
    decimals: Annotated[int, Field(ge=0, le=6)] | None = None
    width: Annotated[int, Field(ge=40, le=400)] | None = None


FixedValue = str | int | float | bool


class ExcelTemplate(BaseModel):
    """template.json: what the learner sees on the Answer sheet before typing anything."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    version: Literal[1] = 1
    answer_sheet: Literal["Answer"] = ANSWER_SHEET
    # Fixed content: header labels, row labels, given inputs (e.g. a threshold). Constants only.
    cells: dict[str, FixedValue] = Field(default_factory=dict)
    # Cells the learner may fill (ranges). Must not overlap fixed cells.
    editable: Annotated[list[str], Field(min_length=1)]
    # Display hints per Answer column letter (web only).
    columns: dict[str, ColumnFormat] = Field(default_factory=dict)

    @field_validator("cells")
    @classmethod
    def _check_cells(cls, value: dict[str, FixedValue]) -> dict[str, FixedValue]:
        out: dict[str, FixedValue] = {}
        for ref, v in value.items():
            r, c = parse_cell(ref)
            if r >= MAX_TEMPLATE_ROWS or c >= MAX_TEMPLATE_COLS:
                raise ValueError(f"cell {ref} is outside the supported sheet size")
            if isinstance(v, str) and v.lstrip().startswith("="):
                raise ValueError(f"cell {ref}: fixed cells hold constants, not formulas")
            out[cell_ref(r, c)] = v
        return out

    @field_validator("editable")
    @classmethod
    def _check_editable(cls, value: list[str]) -> list[str]:
        out = []
        for ref in value:
            _, _, r2, c2 = parse_range(ref)
            if r2 >= MAX_TEMPLATE_ROWS or c2 >= MAX_TEMPLATE_COLS:
                raise ValueError(f"editable range {ref} is outside the supported sheet size")
            out.append(ref.strip().upper())
        return out

    @field_validator("columns")
    @classmethod
    def _check_columns(cls, value: dict[str, ColumnFormat]) -> dict[str, ColumnFormat]:
        for letters in value:
            if not re.fullmatch(r"[A-Z]{1,2}", letters):
                raise ValueError(f"columns: {letters!r} is not a column letter")
        return value

    @model_validator(mode="after")
    def _no_overlap(self) -> ExcelTemplate:
        ranges = self.editable_ranges
        for ref in self.cells:
            if any(in_range(parse_cell(ref), rng) for rng in ranges):
                raise ValueError(f"cell {ref} is both fixed and editable")
        return self

    @property
    def editable_ranges(self) -> list[Range]:
        return [parse_range(r) for r in self.editable]

    def is_editable(self, cell: Cell) -> bool:
        return any(in_range(cell, rng) for rng in self.editable_ranges)

    def fixed_cells(self) -> dict[Cell, FixedValue]:
        return {parse_cell(ref): v for ref, v in self.cells.items()}


def parse_template(text: str) -> ExcelTemplate:
    """Parse template.json (raises ValueError / pydantic.ValidationError)."""
    return ExcelTemplate.model_validate(json.loads(text))


def target_range(target_cells: list[str]) -> Range:
    """The single answer table of a problem (checker.target_cells)."""
    if len(target_cells) != 1:
        raise ValueError("excel problems declare exactly one checker.target_cells range (e.g. ['A1:B6'])")
    rng = parse_range(target_cells[0])
    if rng[2] - rng[0] < 1:
        raise ValueError("checker.target_cells needs a header row plus at least one value row")
    return rng


def template_errors(template: ExcelTemplate, target_cells: list[str]) -> list[str]:
    """Consistency between template.json and checker.target_cells (used by the loader)."""
    try:
        r1, c1, r2, c2 = target_range(target_cells)
    except ValueError as exc:
        return [str(exc)]
    errors: list[str] = []
    fixed = template.fixed_cells()
    header: list[str] = []
    for c in range(c1, c2 + 1):
        v = fixed.get((r1, c))
        if not isinstance(v, str) or not v.strip():
            errors.append(f"target header cell {cell_ref(r1, c)} must be a fixed text label in template.json")
        else:
            header.append(v.strip().lower())
    if len(set(header)) != len(header):
        errors.append("target header labels must be unique")
    if any(in_range((r1, c), rng) for rng in template.editable_ranges for c in range(c1, c2 + 1)):
        errors.append("the target header row cannot be editable")
    body = (r1 + 1, c1, r2, c2)
    if not any(
        rng[0] <= body[2] and rng[2] >= body[0] and rng[1] <= body[3] and rng[3] >= body[1]
        for rng in template.editable_ranges
    ):
        errors.append("no editable cell inside the target range: the learner cannot answer")
    return errors


def parse_formulas(code: str, template: ExcelTemplate, *, allow_notes: bool = True) -> dict[Cell, str]:
    """Learner / author answer `{"B2": "=...", ...}` -> {(row, col): text}. Raises ValueError (=> CE).

    Only editable cells are accepted. Empty values are dropped (a cleared cell). "bug" / "bug_vi"
    keys (author notes of wrong solutions) are ignored.
    """
    try:
        data = json.loads(code) if code.strip() else {}
    except json.JSONDecodeError as exc:
        raise ValueError(f"The answer is not valid JSON: {exc.msg}.") from exc
    if not isinstance(data, dict):
        raise ValueError('The answer must be an object like {"B2": "=SUM(...)"}.')
    if len(data) > MAX_LEARNER_CELLS:
        raise ValueError(f"Too many cells (max {MAX_LEARNER_CELLS}).")
    out: dict[Cell, str] = {}
    for key, value in data.items():
        if allow_notes and key in NOTE_KEYS:
            continue
        try:
            cell = parse_cell(str(key))
        except ValueError as exc:
            raise ValueError(f"{key!r} is not a cell reference.") from exc
        if value is None:
            continue
        if isinstance(value, bool) or not isinstance(value, str | int | float):
            raise ValueError(f"Cell {key}: the content must be text, a number or a formula.")
        text = str(value)
        if not text.strip():
            continue
        if len(text) > MAX_FORMULA_CHARS:
            raise ValueError(f"Cell {key}: the formula is longer than {MAX_FORMULA_CHARS} characters.")
        if not template.is_editable(cell):
            raise ValueError(
                f"Cell {cell_ref(*cell)} is not an answer cell (only the highlighted cells can be edited)."
            )
        out[cell] = text.strip() if text.lstrip().startswith("=") else text
    return out
