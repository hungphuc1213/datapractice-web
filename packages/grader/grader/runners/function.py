# packages/grader/grader/runners/function.py
"""Function runner ("pyfunc" mode of python problems, decision 2026-11-24).

A python problem whose `checker.function` is set is graded by calling a plain Python function
instead of `solve(<DataFrames>) -> DataFrame`. Used by the Python for Beginner / Intermediate courses,
where learners return numbers, strings, lists and dicts before they know pandas.

Input: the test's CSV tables (same data layout as every problem: data/<test>/<table>.csv, declared in
`tables`), each converted to a plain Python value according to `checker.function.args`:

    records  list of dicts, one per row                       [{"sku": "A1", "qty": 2}, ...]
    list     the values of the single column                  [120, 95, 130]
    scalar   the single cell (1 row x 1 column)               0.08
    mapping  {first column: second column}                    {"A1": 12000, "B2": 9000}
    keyed    {first column: {other columns}}                  {"C01": {"name": "An", "city": "HN"}}
    rows     list of row lists                                [[1, 2], [3, 4]]
    array    numpy array of the single column (numeric: missing cells are NaN, float64)
    matrix   2-D numpy array of the rows (same NaN rule)

Cell values: INTEGER -> int, NUMERIC/REAL/DOUBLE -> float, BOOLEAN -> bool, TEXT -> str,
DATE/TIMESTAMP -> ISO text (learners parse dates themselves), empty cell -> None.

The arguments are passed positionally in the declared order to `entry`. An optional trusted
`harness` (author code, not checked) is executed after the learner code: it can define `entry` itself,
e.g. a driver that instantiates the learner's class or consumes a generator.

Output: the return value is converted to a table so the shared pipeline (compare, explain, samples,
diagnosis) works unchanged:

    scalar / None              column `result`, 1 row
    list|tuple of scalars      column `result`, one row per item
    list of dicts              one row per dict, columns = keys (first-seen order)
    list of lists/tuples       columns c1..cN
    dict of scalars            columns key, value
    dict of dicts              column key + the inner keys
    dict of lists of scalars   columns key, value (one row per item)
    anything nested deeper     JSON text in the cell
    set / frozenset            sorted, then as a list
An exception listed in `catch` is the result `raises <ExceptionName>` (problems that teach `raise`).
"""

from __future__ import annotations

import ast
import copy
import dataclasses
import datetime as dt
import json
import sys
import types
from collections.abc import Mapping, Sequence
from decimal import Decimal
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from grader.io import parse_cell, read_csv_rows
from grader.normalize import normalize_frame
from grader.runners import MAX_OUTPUT_ROWS, OutputTooLargeError, UserCompileError, UserRuntimeError, UserTimeoutError
from grader.runners.python import _format_exception, _time_limit, check_python_source
from grader.spec import FunctionSpec, canonical_type, validate_tables_schema

RESULT_COLUMN = "result"

# ---------------------------------------------------------------- input conversion


def _cell(text: str | None, col_type: str) -> Any:
    if text is None:
        return None
    t = canonical_type(col_type)
    if t in ("DATE", "TIMESTAMP"):
        return text.strip()
    value = parse_cell(text, t)
    if isinstance(value, Decimal):
        return float(value)
    return value


def load_argument(path: Path, columns: Mapping[str, str], kind: str) -> Any:
    """Read one CSV table and convert it to the Python value of `kind` (see module docstring)."""
    names = list(columns)
    raw = read_csv_rows(path, columns)
    rows = [[_cell(v, columns[c]) for c, v in zip(names, r, strict=True)] for r in raw]
    if kind == "records":
        return [dict(zip(names, r, strict=True)) for r in rows]
    if kind == "rows":
        return [list(r) for r in rows]
    numeric = all(canonical_type(columns[c]) not in ("TEXT", "DATE", "TIMESTAMP", "BOOLEAN") for c in names)
    if kind == "matrix":
        return _np(rows, numeric)
    if kind in ("list", "array"):
        if len(names) != 1:
            raise ValueError(f"{path.name}: kind {kind!r} needs exactly one column")
        values = [r[0] for r in rows]
        return _np(values, numeric) if kind == "array" else values
    if kind == "scalar":
        if len(names) != 1 or len(rows) != 1:
            raise ValueError(f"{path.name}: kind 'scalar' needs exactly 1 column and 1 row")
        return rows[0][0]
    if kind == "mapping":
        if len(names) != 2:
            raise ValueError(f"{path.name}: kind 'mapping' needs exactly two columns (key, value)")
        return {r[0]: r[1] for r in rows}
    if kind == "keyed":
        if len(names) < 2:
            raise ValueError(f"{path.name}: kind 'keyed' needs a key column and at least one more")
        return {r[0]: dict(zip(names[1:], r[1:], strict=True)) for r in rows}
    raise ValueError(f"unknown argument kind {kind!r}")


def _np(values: list[Any], numeric: bool) -> np.ndarray:
    """NumPy array; numeric data becomes float64 with NaN for missing cells (like pandas)."""
    if not numeric:
        return np.array(values, dtype=object)

    def fix(v: Any) -> Any:
        if isinstance(v, list):
            return [fix(x) for x in v]
        return np.nan if v is None else v

    arr = np.array(fix(values))
    if np.issubdtype(arr.dtype, np.integer) or arr.dtype == object:
        arr = arr.astype(float) if any(v is None for v in _flat(values)) else arr
    return arr


def _flat(values: list[Any]) -> list[Any]:
    out: list[Any] = []
    for v in values:
        out.extend(_flat(v) if isinstance(v, list) else [v])
    return out


def load_arguments(input_dir: Path, tables: Mapping[str, Mapping[str, str]], spec: FunctionSpec) -> list[Any]:
    return [load_argument(Path(input_dir) / f"{name}.csv", tables[name], kind) for name, kind in spec.args.items()]


# ---------------------------------------------------------------- output conversion

_SCALARS = (type(None), bool, int, float, str, Decimal, dt.date, dt.datetime, np.generic)


def _plain(value: Any) -> Any:
    """numpy -> Python, dataclass/namedtuple -> dict, set -> sorted list (recursively)."""
    if isinstance(value, np.ndarray):
        return [_plain(v) for v in value.tolist()]
    if isinstance(value, np.generic):
        return value.item()
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {k: _plain(v) for k, v in dataclasses.asdict(value).items()}
    if isinstance(value, tuple) and hasattr(value, "_asdict"):
        return {k: _plain(v) for k, v in value._asdict().items()}
    if isinstance(value, set | frozenset):
        items = [_plain(v) for v in value]
        try:
            return sorted(items)
        except TypeError:
            return sorted(items, key=repr)
    if isinstance(value, dict):
        return {_plain(k): _plain(v) for k, v in value.items()}
    if isinstance(value, list | tuple):
        return [_plain(v) for v in value]
    if isinstance(value, range):
        return list(value)
    return value


def _is_scalar(value: Any) -> bool:
    return isinstance(value, _SCALARS)


def _cellify(value: Any) -> Any:
    if _is_scalar(value):
        return value
    return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str)


def to_frame(value: Any) -> pd.DataFrame:
    """Convert a function's return value to a table (see module docstring)."""
    if not (_is_scalar(value) or isinstance(value, list | tuple | dict | set | frozenset | np.ndarray)):
        if not (dataclasses.is_dataclass(value) or isinstance(value, range)):
            raise UserRuntimeError(
                f"The function returned a {type(value).__name__}. Return a number, text, bool, None, "
                "a list, a tuple or a dict."
            )
    v = _plain(value)
    if _is_scalar(v):
        return pd.DataFrame({RESULT_COLUMN: [v]})
    if isinstance(v, dict):
        if not v:
            return pd.DataFrame({"key": [], "value": []})
        values = list(v.values())
        if all(_is_scalar(x) for x in values):
            return pd.DataFrame({"key": list(v.keys()), "value": values})
        if all(isinstance(x, dict) and all(_is_scalar(y) for y in x.values()) for x in values):
            records = [{"key": k, **x} for k, x in v.items()]
            return _records_frame(records)
        if all(isinstance(x, list) and all(_is_scalar(y) for y in x) for x in values):
            keys = [k for k, items in v.items() for _ in items]
            flat = [y for items in values for y in items]
            return pd.DataFrame({"key": keys, "value": flat})
        return pd.DataFrame({"key": list(v.keys()), "value": [_cellify(x) for x in values]})
    items = list(v)
    if not items:
        return pd.DataFrame({RESULT_COLUMN: []})
    if all(_is_scalar(x) for x in items):
        return pd.DataFrame({RESULT_COLUMN: items})
    if all(isinstance(x, dict) for x in items):
        return _records_frame(items)
    if all(isinstance(x, list) for x in items):
        width = max(len(x) for x in items)
        data = {f"c{i + 1}": [_cellify(x[i]) if i < len(x) else None for x in items] for i in range(width)}
        return pd.DataFrame(data)
    return pd.DataFrame({RESULT_COLUMN: [_cellify(x) for x in items]})


def _records_frame(records: Sequence[Mapping[Any, Any]]) -> pd.DataFrame:
    columns: list[str] = []
    for rec in records:
        for k in rec:
            if str(k) not in columns:
                columns.append(str(k))
    data = {c: [_cellify(next((v for k, v in rec.items() if str(k) == c), None)) for rec in records] for c in columns}
    return pd.DataFrame(data)


# ---------------------------------------------------------------- construct checks

CONSTRUCT_LABELS: dict[str, str] = {
    "comprehension": "a list/dict/set comprehension",
    "list_comprehension": "a list comprehension",
    "dict_comprehension": "a dict comprehension",
    "generator": "a generator expression",
    "lambda": "a lambda",
    "for": "a for loop",
    "while": "a while loop",
    "nested_for": "nested for loops",
    "try": "try/except",
    "raise": "raise",
    "class": "a class",
    "yield": "yield (a generator function)",
    "fstring": "an f-string",
    "with": "a with block",
    "return": "a return statement",
}


def _loop_depth_exceeds(tree: ast.AST, depth: int) -> bool:
    def visit(node: ast.AST, level: int) -> bool:
        for child in ast.iter_child_nodes(node):
            lvl = level + 1 if isinstance(child, ast.For | ast.While) else level
            if lvl >= depth or visit(child, lvl):
                return True
        return False

    return visit(tree, 0)


def constructs_used(tree: ast.AST) -> set[str]:
    """Names of the constructs present in a parsed module (for required/forbidden checks)."""
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ListComp):
            found |= {"comprehension", "list_comprehension"}
        elif isinstance(node, ast.DictComp):
            found |= {"comprehension", "dict_comprehension"}
        elif isinstance(node, ast.SetComp):
            found.add("comprehension")
        elif isinstance(node, ast.GeneratorExp):
            found.add("generator")
        elif isinstance(node, ast.Lambda):
            found.add("lambda")
        elif isinstance(node, ast.For):
            found.add("for")
        elif isinstance(node, ast.While):
            found.add("while")
        elif isinstance(node, ast.Try):
            found.add("try")
        elif isinstance(node, ast.Raise):
            found.add("raise")
        elif isinstance(node, ast.ClassDef):
            found.add("class")
        elif isinstance(node, ast.Yield | ast.YieldFrom):
            found.add("yield")
        elif isinstance(node, ast.JoinedStr):
            found.add("fstring")
        elif isinstance(node, ast.With):
            found.add("with")
        elif isinstance(node, ast.Return):
            found.add("return")
        elif isinstance(node, ast.Import):
            found |= {f"import:{a.name.split('.')[0]}" for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(f"import:{node.module.split('.')[0]}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                found.add(f"call:{node.func.id}")
            elif isinstance(node.func, ast.Attribute):
                found.add(f"call:.{node.func.attr}")
    if _loop_depth_exceeds(tree, 2):
        found.add("nested_for")
    return found


def construct_label(name: str) -> str:
    if name.startswith("import:"):
        return f"importing {name.split(':', 1)[1]}"
    if name.startswith("call:."):
        return f"the .{name.split('.', 1)[1]}() method"
    if name.startswith("call:"):
        return f"{name.split(':', 1)[1]}()"
    return CONSTRUCT_LABELS.get(name, name)


def check_constructs(tree: ast.AST, spec: FunctionSpec) -> None:
    used = constructs_used(tree)
    missing = [c for c in spec.required_constructs if c not in used]
    if missing:
        raise UserCompileError("This exercise requires " + ", ".join(construct_label(c) for c in missing) + ".")
    banned = [c for c in spec.forbidden_constructs if c in used]
    if banned:
        raise UserCompileError("This exercise does not allow " + ", ".join(construct_label(c) for c in banned) + ".")


# ---------------------------------------------------------------- run


def _equal(a: Any, b: Any) -> bool:
    try:
        if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
            return bool(np.array_equal(a, b, equal_nan=True))
        return bool(a == b)
    except Exception:  # noqa: BLE001 - an exotic object that cannot be compared: treat as unchanged
        return True


SOLUTION_MODULE = "__solution__"


def run_function(
    code: str,
    tables: Mapping[str, Mapping[str, str]],
    input_dir: Path,
    function: FunctionSpec | Mapping[str, Any],
    *,
    timeout_s: float | None = None,
    max_rows: int = MAX_OUTPUT_ROWS,
) -> pd.DataFrame:
    """Load the arguments, call `entry(*args)` and return the normalized result table."""
    spec = function if isinstance(function, FunctionSpec) else FunctionSpec.model_validate(dict(function))
    schema = validate_tables_schema({k: dict(v) for k, v in tables.items()})
    args = load_arguments(Path(input_dir), schema, spec)
    originals = copy.deepcopy(args) if spec.check_mutation else None

    tree = check_python_source(code)
    check_constructs(tree, spec)
    # A real module object: dataclasses and similar look the defining module up in sys.modules.
    module = types.ModuleType(SOLUTION_MODULE)
    sys.modules[SOLUTION_MODULE] = module
    namespace: dict[str, object] = module.__dict__
    with _time_limit(timeout_s):
        try:
            exec(compile(tree, "solution.py", "exec"), namespace)
        except UserTimeoutError:
            raise
        except (Exception, SystemExit) as exc:
            raise UserRuntimeError(_format_exception(exc)) from exc
        if spec.harness:
            exec(compile(spec.harness, "harness.py", "exec"), namespace)  # trusted author code
        entry = namespace.get(spec.entry)
        if not callable(entry):
            params = ", ".join(spec.args)
            raise UserRuntimeError(
                f"Function {spec.entry}({params}) was not found. Keep the name from the starter code."
            )
        try:
            result = entry(*args)
        except UserTimeoutError:
            raise
        except (Exception, SystemExit) as exc:
            names = {cls.__name__ for cls in type(exc).__mro__}
            caught = next((c for c in spec.catch if c in names), None)
            if caught is None:
                raise UserRuntimeError(_format_exception(exc)) from exc
            result = f"raises {caught}"
        if isinstance(result, type(iter(()))) or (hasattr(result, "__next__") and hasattr(result, "__iter__")):
            try:
                result = list(result)  # a generator returned by the learner: consume it
            except UserTimeoutError:
                raise
            except (Exception, SystemExit) as exc:
                raise UserRuntimeError(_format_exception(exc)) from exc

    if originals is not None:
        for name, before, after in zip(spec.args, originals, args, strict=True):
            if not _equal(before, after):
                raise UserRuntimeError(
                    f"Your function changed its input `{name}`. "
                    "Build a new list/dict instead of modifying the argument."
                )
    frame = to_frame(result)
    if len(frame) > max_rows:
        raise OutputTooLargeError(f"output_too_large: the result has more than {max_rows} rows.")
    return normalize_frame(frame)
