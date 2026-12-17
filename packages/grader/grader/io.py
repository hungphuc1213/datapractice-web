# packages/grader/grader/io.py
"""Data I/O for the grader (architecture §3, §7).

CSV input is always read by the declared `tables` schema, never auto-detected:
  - header must equal the declared columns, same names, same order
  - empty cell = NULL (so an empty string cannot be represented; by design)
  - every non-empty cell must parse as the declared type, otherwise CsvSchemaError

Results (the learner's output in the sandbox, expected output at sync time) are stored as
Arrow IPC files (`result.arrow`, `expected.arrow`). pyarrow is imported lazily so the rest of
the package works without it.
"""

from __future__ import annotations

import csv
import datetime as dt
from collections.abc import Mapping
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import pandas as pd

from grader.normalize import column_kind, normalize_frame, normalize_value
from grader.spec import FLOAT_TYPES, INTEGER_TYPES, canonical_type, is_numeric_type

RESULT_FILE = "result.arrow"
EXPECTED_FILE = "expected.arrow"
META_FILE = "meta.json"

_INT_RANGES: dict[str, tuple[int, int]] = {
    "SMALLINT": (-(2**15), 2**15 - 1),
    "INTEGER": (-(2**31), 2**31 - 1),
    "BIGINT": (-(2**63), 2**63 - 1),
}
_TRUE = frozenset({"true", "t", "1", "yes", "y"})
_FALSE = frozenset({"false", "f", "0", "no", "n"})


class CsvSchemaError(ValueError):
    """A CSV file does not match the declared table schema (problem authoring error)."""


def read_csv_header(path: Path) -> list[str]:
    """Return the header row of a CSV file (UTF-8, optional BOM)."""
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        return next(csv.reader(fh), [])


def parse_cell(text: str, col_type: str) -> Any:
    """Parse one non-empty CSV cell as `col_type` (canonical PostgreSQL type). Raises ValueError."""
    t = canonical_type(col_type)
    if t in INTEGER_TYPES:
        value = int(text.strip())
        low, high = _INT_RANGES[t]
        if not low <= value <= high:
            raise ValueError(f"{value} out of range for {t}")
        return value
    if t in FLOAT_TYPES:
        return float(text.strip())
    if is_numeric_type(t):
        try:
            return Decimal(text.strip())
        except InvalidOperation as exc:
            raise ValueError(f"invalid decimal {text!r}") from exc
    if t == "BOOLEAN":
        low_text = text.strip().lower()
        if low_text in _TRUE:
            return True
        if low_text in _FALSE:
            return False
        raise ValueError(f"invalid boolean {text!r}")
    if t == "DATE":
        return dt.date.fromisoformat(text.strip())
    if t == "TIMESTAMP":
        return dt.datetime.fromisoformat(text.strip())
    if t == "TEXT":
        return text
    raise ValueError(f"unsupported type {col_type!r}")


def read_csv_rows(path: Path, columns: Mapping[str, str]) -> list[list[str | None]]:
    """Read a CSV as raw strings (empty cell -> None) after checking header and row width.

    Every non-empty cell is also parsed with `parse_cell` so type errors surface here with a
    file/line/column location.
    """
    declared = list(columns)
    rows: list[list[str | None]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader, None)
        if header is None:
            raise CsvSchemaError(f"{path}: empty file (header required)")
        if header != declared:
            raise CsvSchemaError(f"{path}: header {header} does not match declared columns {declared}")
        types = [columns[c] for c in declared]
        for record in reader:
            line = reader.line_num
            if not record:
                continue  # blank line
            if len(record) != len(declared):
                raise CsvSchemaError(f"{path}:{line}: expected {len(declared)} fields, got {len(record)}")
            row: list[str | None] = []
            for col, col_type, text in zip(declared, types, record, strict=True):
                if text == "":
                    row.append(None)
                    continue
                try:
                    parse_cell(text, col_type)
                except ValueError as exc:
                    raise CsvSchemaError(
                        f"{path}:{line}: column {col!r}: cannot parse {text!r} as {col_type}: {exc}"
                    ) from exc
                row.append(text)
            rows.append(row)
    return rows


def _typed_series(values: list[Any], col_type: str) -> pd.Series:
    t = canonical_type(col_type)
    if t in INTEGER_TYPES:
        return pd.Series(values, dtype="Int64")  # every declared integer type fits in int64
    if t in FLOAT_TYPES or is_numeric_type(t):
        return pd.Series([None if v is None else float(v) for v in values], dtype="Float64")
    if t == "BOOLEAN":
        return pd.Series(values, dtype="boolean")
    if t in ("DATE", "TIMESTAMP"):
        return pd.Series(pd.to_datetime(pd.Series(values, dtype=object)), dtype="datetime64[ns]")
    return pd.Series(values, dtype=object)


def load_table(path: Path, columns: Mapping[str, str]) -> pd.DataFrame:
    """Load one CSV into a typed DataFrame (used by the Python runner and scripts).

    dtypes: integers -> Int64, REAL/DOUBLE PRECISION/NUMERIC -> Float64, BOOLEAN -> boolean,
    DATE/TIMESTAMP -> datetime64[ns], TEXT -> object (str / None).
    """
    raw = read_csv_rows(path, columns)
    data: dict[str, pd.Series] = {}
    for i, (col, col_type) in enumerate(columns.items()):
        values = [None if r[i] is None else parse_cell(r[i], col_type) for r in raw]  # type: ignore[arg-type]
        data[col] = _typed_series(values, col_type)
    return pd.DataFrame(data, index=pd.RangeIndex(len(raw)))


def _read_csv_like_series(values: list[Any], col_type: str) -> pd.Series:
    t = canonical_type(col_type)
    has_null = any(v is None for v in values)
    if t in INTEGER_TYPES:
        if has_null:  # like pd.read_csv: a missing value turns an integer column into float64 + NaN
            return pd.Series([float("nan") if v is None else float(v) for v in values], dtype="float64")
        return pd.Series(values, dtype="int64")
    if t in FLOAT_TYPES or is_numeric_type(t):
        return pd.Series([float("nan") if v is None else float(v) for v in values], dtype="float64")
    if t == "BOOLEAN":
        return pd.Series(values, dtype=object if has_null else bool)
    if t in ("DATE", "TIMESTAMP"):
        return pd.Series(pd.to_datetime(pd.Series(values, dtype=object)), dtype="datetime64[ns]")
    return pd.Series([None if v is None else v for v in values], dtype=object)


def load_table_pandas(path: Path, columns: Mapping[str, str]) -> pd.DataFrame:
    """Load one CSV with the dtypes a learner gets from `pd.read_csv(..., parse_dates=[...])`.

    Used for Python problems: int64 (float64 + NaN when the column has missing values), float64,
    bool (object when missing values), datetime64[ns] for DATE/TIMESTAMP, object (str / None) for TEXT.
    Plain numpy dtypes avoid pd.NA surprises (e.g. `np.where` on a nullable column).
    """
    raw = read_csv_rows(path, columns)
    data: dict[str, pd.Series] = {}
    for i, (col, col_type) in enumerate(columns.items()):
        values = [None if r[i] is None else parse_cell(r[i], col_type) for r in raw]  # type: ignore[arg-type]
        data[col] = _read_csv_like_series(values, col_type)
    return pd.DataFrame(data, index=pd.RangeIndex(len(raw)))


def load_table_raw(path: Path, columns: Mapping[str, str]) -> pd.DataFrame:
    """Load one CSV as object columns of validated strings / None."""
    raw = read_csv_rows(path, columns)
    names = list(columns)
    data = {col: pd.Series([r[i] for r in raw], dtype=object) for i, col in enumerate(names)}
    return pd.DataFrame(data, index=pd.RangeIndex(len(raw)))


def load_tables(input_dir: Path, tables: Mapping[str, Mapping[str, str]]) -> dict[str, pd.DataFrame]:
    """Load every declared table from `<input_dir>/<table>.csv` (typed)."""
    return {name: load_table(input_dir / f"{name}.csv", cols) for name, cols in tables.items()}


# ---------------------------------------------------------------------------
# Arrow result files
# ---------------------------------------------------------------------------


def write_result_arrow(df: pd.DataFrame, path: Path) -> None:
    """Normalize `df` and write it as an Arrow IPC file (int64 / float64 / bool / string columns)."""
    import pyarrow as pa
    import pyarrow.ipc as ipc

    norm = normalize_frame(df)
    arrays: list[Any] = []
    for i in range(norm.shape[1]):
        values = [normalize_value(v) for v in norm.iloc[:, i].tolist()]
        kind = column_kind(values)
        if kind == "int":
            arrays.append(pa.array(values, type=pa.int64()))
        elif kind == "float":
            arrays.append(pa.array([None if v is None else float(v) for v in values], type=pa.float64()))
        elif kind == "bool":
            arrays.append(pa.array(values, type=pa.bool_()))
        else:
            arrays.append(pa.array([None if v is None else str(v) for v in values], type=pa.string()))
    names = [str(c) for c in norm.columns]
    table = pa.Table.from_arrays(arrays, names=names) if arrays else pa.table({})
    path.parent.mkdir(parents=True, exist_ok=True)
    with pa.OSFile(str(path), "wb") as sink, ipc.new_file(sink, table.schema) as writer:
        writer.write_table(table)


def read_result_arrow(path: Path) -> pd.DataFrame:
    """Read an Arrow IPC file written by `write_result_arrow` into a normalized DataFrame."""
    import pyarrow as pa
    import pyarrow.ipc as ipc

    with pa.memory_map(str(path), "r") as source:
        table = ipc.open_file(source).read_all()
    names = list(table.column_names)
    columns = [table.column(i).to_pylist() for i in range(table.num_columns)]
    if not columns:
        return pd.DataFrame(index=pd.RangeIndex(table.num_rows))
    df = pd.DataFrame({i: pd.Series(col, dtype=object) for i, col in enumerate(columns)})
    df.columns = pd.Index(names, dtype=object)
    return normalize_frame(df)


def write_expected_csv(df: pd.DataFrame, path: Path) -> None:
    """Write a normalized frame as CSV (NULL -> empty cell). Used for the public visible expected."""
    norm = normalize_frame(df)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow([str(c) for c in norm.columns])
        # Read column by column: `norm.iloc[i]` builds one Series per row with a common dtype, so a row mixing an
        # int column with a float column came out as floats ("101.0" instead of "101" in the expected output).
        columns = [[normalize_value(x) for x in norm.iloc[:, j].tolist()] for j in range(norm.shape[1])]
        for i in range(len(norm)):
            row = []
            for v in (col[i] for col in columns):
                if v is None:
                    row.append("")
                elif isinstance(v, bool):
                    row.append("true" if v else "false")
                else:
                    row.append(str(v))
            writer.writerow(row)
