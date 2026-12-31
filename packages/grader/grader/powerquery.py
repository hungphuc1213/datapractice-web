# packages/grader/grader/powerquery.py
"""A Power Query step engine for the Power BI course (decision 2026-12-16): learners build a query on the web by
adding steps (the same ones as the Power Query Editor ribbon) and the grader replays them on the problem tables.

The code is JSON: {"steps": [{"op": "source", "table": "orders_raw"}, {"op": "trim", "columns": ["status"]}, ...]}
(a bare list of steps is accepted too). Text comparisons are case-sensitive, as in Power Query.

Steps (op: parameters):
  source              table
  choose_columns      columns                          remove_columns     columns
  rename_column       column, new_name                 change_type        column, type (text|whole_number|decimal|date)
  filter_rows         column, condition, value         (equals, not_equals, contains, not_contains, begins_with,
                                                         ends_with, greater_than, greater_or_equal, less_than,
                                                         less_or_equal, is_null, is_not_null)
  replace_values      column, find, replace_with, match_entire_cell (find null / "null" replaces empty cells)
  trim | clean | lowercase | uppercase | capitalize_each_word     columns
  remove_duplicates   columns ([] = every column)      fill_down          columns
  split_column        column, delimiter, at (left_most|right_most|each)  -> column.1, column.2, ...
  add_custom_column   name, formula  (e.g. "[list_price] - [unit_cost]"; + - * / & and DAX-style functions)
  add_conditional_column  name, rules [{column, condition, value, output}], else_output
  merge_queries       table, left_on, right_on, join_kind (left_outer|inner|left_anti|right_outer|full_outer),
                      expand [columns], prefix (bool)
  append_queries      tables [names]
  unpivot_columns | unpivot_other_columns   columns (to unpivot | to keep)  -> Attribute, Value (empty cells dropped)
  pivot_column        column (its values become columns), values_column, aggregation (sum|count|average|min|max|none)
  group_by            columns, aggregations [{name, operation (sum|average|min|max|count_rows|count_distinct), column}]
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
from collections.abc import Callable
from typing import Any

import pandas as pd

MAX_STEPS = 60


class PqError(Exception):
    """A problem in the learner's steps (shown to the learner)."""


class PqTimeout(PqError):
    pass


def _py(v: Any) -> Any:
    if v is None:
        return None
    if isinstance(v, float) and math.isnan(v):
        return None
    if isinstance(v, pd.Timestamp):
        return v.date()
    if hasattr(v, "item"):
        try:
            return v.item()
        except (ValueError, AttributeError):
            return v
    return v


class _Budget:
    def __init__(self, limit: int) -> None:
        self.limit, self.used = limit, 0

    def tick(self, n: int) -> None:
        self.used += n
        if self.used > self.limit:
            raise PqTimeout("The query is too heavy to run (too many rows produced by the steps).")


def parse_steps(code: str) -> list[dict[str, Any]]:
    try:
        data = json.loads(code or "")
    except json.JSONDecodeError as exc:
        raise PqError("The query could not be read. Reload the page and rebuild the steps.") from exc
    steps = data.get("steps") if isinstance(data, dict) else data
    if not isinstance(steps, list) or not all(isinstance(s, dict) for s in steps):
        raise PqError("The query must be a list of steps.")
    if not steps:
        raise PqError("Add at least a Source step.")
    if len(steps) > MAX_STEPS:
        raise PqError(f"A query can have at most {MAX_STEPS} steps.")
    return steps


def run_steps(code: str, tables: dict[str, pd.DataFrame], step_limit: int = 3_000_000) -> pd.DataFrame:
    steps = parse_steps(code)
    budget = _Budget(step_limit)
    lookup = {k.casefold(): k for k in tables}
    df: pd.DataFrame | None = None
    for i, step in enumerate(steps, 1):
        op = str(step.get("op", "")).strip()
        label = f"Step {i} ({op or '?'})"
        if df is None and op != "source":
            raise PqError("The first step must be Source (choose the table to start from).")
        try:
            if op == "source":
                if df is not None:
                    raise PqError("Source can only be the first step (use Append / Merge to add other tables).")
                df = _table(tables, lookup, step.get("table")).copy()
            else:
                fn = _OPS.get(op)
                if fn is None:
                    raise PqError(f"unknown step {op!r}")
                df = fn(df, step, tables, lookup)
        except PqError as exc:
            if isinstance(exc, PqTimeout):
                raise
            raise PqError(f"{label}: {exc}") from None
        assert df is not None
        budget.tick(len(df) * max(1, len(df.columns)) // 10 + 1)
        df = df.reset_index(drop=True)
    assert df is not None
    return pd.DataFrame({c: [(_out(v)) for v in df[c]] for c in df.columns}, dtype="object")


def _out(v: Any) -> Any:
    v = _py(v)
    if isinstance(v, dt.datetime):
        return v.date().isoformat()
    if isinstance(v, dt.date):
        return v.isoformat()
    return v


def _table(tables: dict[str, pd.DataFrame], lookup: dict[str, str], name: Any) -> pd.DataFrame:
    key = lookup.get(str(name or "").casefold())
    if key is None:
        raise PqError(f"table {name!r} does not exist (tables: {', '.join(tables)})")
    return tables[key]


def _cols(df: pd.DataFrame, names: Any, *, allow_empty: bool = False) -> list[str]:
    if isinstance(names, str):
        names = [names]
    if not isinstance(names, list) or (not names and not allow_empty):
        raise PqError("choose at least one column")
    out = []
    for n in names:
        if n not in df.columns:
            raise PqError(f"column {n!r} does not exist (columns: {', '.join(map(str, df.columns))})")
        out.append(n)
    return out


def _col(df: pd.DataFrame, step: dict[str, Any], key: str = "column") -> str:
    return _cols(df, [step.get(key)])[0]


def _text_op(fn: Callable[[str], str]) -> Callable[..., pd.DataFrame]:
    def op(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
        cols = _cols(df, step.get("columns", step.get("column")))
        out = df.copy()
        for c in cols:
            out[c] = [None if _py(v) is None else (fn(v) if isinstance(v, str) else fn(_txt(v))) for v in out[c]]
        return out

    return op


def _txt(v: Any) -> str:
    v = _py(v)
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    if isinstance(v, dt.date):
        return v.isoformat()
    return str(v)


def _proper(s: str) -> str:
    return re.sub(r"[^\W\d_]+", lambda m: m.group(0)[:1].upper() + m.group(0)[1:].lower(), s.lower())


def _choose(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    return df[_cols(df, step.get("columns"))]


def _remove(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    return df.drop(columns=_cols(df, step.get("columns")))


def _rename(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    c = _col(df, step)
    new = str(step.get("new_name") or "").strip()
    if not new:
        raise PqError("type the new column name")
    if new in df.columns and new != c:
        raise PqError(f"a column named {new!r} already exists")
    return df.rename(columns={c: new})


def _to_type(v: Any, typ: str, row: int, col: str) -> Any:
    v = _py(v)
    if v is None:
        return None
    try:
        if typ == "text":
            return _txt(v)
        if typ in ("whole_number", "decimal"):
            if isinstance(v, bool):
                x = float(v)
            elif isinstance(v, (int, float)):
                x = float(v)
            else:
                s = str(v).strip().replace(",", "")
                if s == "":
                    return None
                x = float(s)
            if typ == "whole_number":
                return int(math.floor(x + 0.5)) if x >= 0 else -int(math.floor(-x + 0.5))
            return x
        if typ == "date":
            if isinstance(v, dt.date):
                return v
            s = str(v).strip()
            for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
                try:
                    return dt.datetime.strptime(s, fmt).date()
                except ValueError:
                    continue
            raise ValueError
    except (ValueError, OverflowError):
        raise PqError(f"row {row + 1}: {v!r} in {col!r} cannot be converted to {typ.replace('_', ' ')}") from None
    raise PqError(f"unknown type {typ!r} (text, whole_number, decimal, date)")


def _change_type(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    c = _col(df, step)
    typ = str(step.get("type", ""))
    out = df.copy()
    out[c] = pd.Series([_to_type(v, typ, i, c) for i, v in enumerate(out[c])], index=out.index, dtype="object")
    return out


def _value_like(sample: Any, value: Any) -> Any:
    """The filter value typed like the column (a number column compares numbers)."""
    if value is None:
        return None
    if isinstance(sample, bool):
        return str(value).strip().lower() in ("true", "1", "yes")
    if isinstance(sample, (int, float)) and not isinstance(value, (int, float)):
        try:
            return float(str(value).replace(",", "").strip())
        except ValueError:
            raise PqError(f"{value!r} is not a number") from None
    if isinstance(sample, dt.date) and not isinstance(value, dt.date):
        try:
            return dt.date.fromisoformat(str(value).strip())
        except ValueError:
            raise PqError(f"{value!r} is not a date (use YYYY-MM-DD)") from None
    return value


def _condition(cond: str, value: Any) -> Callable[[Any], bool]:
    def num(x: Any) -> Any:
        return x

    if cond == "is_null":
        return lambda x: x is None or x == ""
    if cond == "is_not_null":
        return lambda x: not (x is None or x == "")
    if cond == "equals":
        return lambda x: x is not None and x == value
    if cond == "not_equals":
        return lambda x: x is None or x != value
    if cond in ("contains", "not_contains", "begins_with", "ends_with"):
        s = str(value)
        test = {
            "contains": lambda x: s in x,
            "not_contains": lambda x: s not in x,
            "begins_with": lambda x: x.startswith(s),
            "ends_with": lambda x: x.endswith(s),
        }[cond]
        if cond == "not_contains":
            return lambda x: x is None or test(_txt(x))
        return lambda x: x is not None and test(_txt(x))
    ops = {
        "greater_than": lambda a, b: a > b,
        "greater_or_equal": lambda a, b: a >= b,
        "less_than": lambda a, b: a < b,
        "less_or_equal": lambda a, b: a <= b,
    }
    if cond in ops:
        f = ops[cond]

        def cmp(x: Any) -> bool:
            if x is None:
                return False
            try:
                return bool(f(num(x), value))
            except TypeError:
                raise PqError("this comparison needs a number / date column (change its type first)") from None

        return cmp
    raise PqError(f"unknown condition {cond!r}")


def _filter(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    c = _col(df, step)
    cond = str(step.get("condition", ""))
    sample = next((v for v in (_py(x) for x in df[c]) if v is not None), None)
    value = None if cond in ("is_null", "is_not_null") else _value_like(sample, step.get("value"))
    test = _condition(cond, value)
    keep = [test(_py(v)) for v in df[c]]
    return df[pd.Series(keep, index=df.index)]


def _replace(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    c = _col(df, step)
    find, new = step.get("find"), step.get("replace_with")
    entire = bool(step.get("match_entire_cell", False))
    out = df.copy()
    sample = next((v for v in (_py(x) for x in df[c]) if v is not None), None)
    is_text = isinstance(sample, str) or sample is None
    if find is None or (isinstance(find, str) and find.strip().lower() == "null"):
        out[c] = [(_value_like(sample, new) if not is_text else new) if _py(v) is None else v for v in out[c]]
        return out
    if not is_text:  # number / date column: whole values only
        f, r = _value_like(sample, find), _value_like(sample, new)
        out[c] = [r if _py(v) == f else v for v in out[c]]
        return out
    f, r = str(find), "" if new is None else str(new)
    if entire:
        out[c] = [r if v == f else v for v in out[c]]
    else:
        if f == "":
            raise PqError("type the value to find")
        out[c] = [None if _py(v) is None else str(v).replace(f, r) for v in out[c]]
    return out


def _dedupe(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    cols = _cols(df, step.get("columns", []), allow_empty=True) or list(df.columns)
    key = [tuple(_py(v) for v in row) for row in df[cols].itertuples(index=False, name=None)]
    seen: set[Any] = set()
    keep = []
    for k in key:
        keep.append(k not in seen)
        seen.add(k)
    return df[pd.Series(keep, index=df.index)]


def _fill_down(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    out = df.copy()
    for c in _cols(df, step.get("columns", step.get("column"))):
        last, vals = None, []
        for v in out[c]:
            v = _py(v)
            if v is None:
                vals.append(last)
            else:
                last = v
                vals.append(v)
        out[c] = vals
    return out


def _split(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    c = _col(df, step)
    delim = step.get("delimiter")
    if not isinstance(delim, str) or delim == "":
        raise PqError("choose a delimiter")
    at = str(step.get("at", "each"))
    parts: list[list[Any]] = []
    for v in df[c]:
        v = _py(v)
        if v is None:
            parts.append([None])
            continue
        s = _txt(v)
        if at == "left_most":
            p = s.split(delim, 1)
        elif at == "right_most":
            p = s.rsplit(delim, 1)
        elif at == "each":
            p = s.split(delim)
        else:
            raise PqError("split at left_most, right_most or each")
        parts.append(p)
    width = max(len(p) for p in parts) if parts else 1
    if at in ("left_most", "right_most"):
        width = 2
    out = df.copy()
    pos = list(out.columns).index(c)
    new_cols = [f"{c}.{i + 1}" for i in range(width)]
    for i, name in enumerate(new_cols):
        out.insert(pos + 1 + i, name, [p[i] if i < len(p) else None for p in parts])
    return out.drop(columns=[c])


def _custom(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    from grader.dax import DaxError, Engine, Model, Node, Parser

    name = str(step.get("name") or "").strip()
    formula = str(step.get("formula") or "").strip().lstrip("=").strip()
    if not name:
        raise PqError("type a name for the new column")
    if name in df.columns:
        raise PqError(f"a column named {name!r} already exists")
    if not formula:
        raise PqError("type a formula, e.g. [list_price] - [unit_cost]")
    try:
        p = Parser(formula)
        expr: Node = p.expression()
        if p.peek().kind != "eof":
            raise DaxError(f"unexpected {p.peek().value!r}")
        tbl = df.reset_index(drop=True)
        model = Model({"t": tbl}, [], None)
        eng = Engine(model, [])
        values = eng.column_values("t", expr)
    except DaxError as exc:
        raise PqError(f"formula: {exc}") from None
    out = df.copy()
    out[name] = list(values)
    return out


def _conditional(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    name = str(step.get("name") or "").strip()
    if not name:
        raise PqError("type a name for the new column")
    if name in df.columns:
        raise PqError(f"a column named {name!r} already exists")
    rules = step.get("rules")
    if not isinstance(rules, list) or not rules:
        raise PqError("add at least one If rule")
    tests = []
    for r in rules:
        c = _cols(df, [r.get("column")])[0]
        sample = next((v for v in (_py(x) for x in df[c]) if v is not None), None)
        cond = str(r.get("condition", ""))
        value = None if cond in ("is_null", "is_not_null") else _value_like(sample, r.get("value"))
        tests.append((c, _condition(cond, value), r.get("output")))
    other = step.get("else_output")
    vals = []
    for _, row in df.iterrows():
        for c, test, output in tests:
            if test(_py(row[c])):
                vals.append(output)
                break
        else:
            vals.append(other)
    out = df.copy()
    out[name] = vals
    return out


def _keys(step: dict[str, Any], key: str) -> list[str]:
    v = step.get(key)
    return [v] if isinstance(v, str) else list(v or [])


def _merge(df: pd.DataFrame, step: dict[str, Any], tables: dict[str, pd.DataFrame], lookup: dict[str, str]) -> pd.DataFrame:
    other_name = lookup.get(str(step.get("table", "")).casefold())
    right = _table(tables, lookup, step.get("table"))
    left_on = _cols(df, _keys(step, "left_on"))
    right_on = _cols(right, _keys(step, "right_on"))
    if len(left_on) != len(right_on):
        raise PqError("choose as many key columns in both tables")
    kind = str(step.get("join_kind", "left_outer"))
    how = {"left_outer": "left", "inner": "inner", "right_outer": "right", "full_outer": "outer", "left_anti": "left"}.get(kind)
    if how is None:
        raise PqError(f"unknown join kind {kind!r}")
    expand = _cols(right, _keys(step, "expand"), allow_empty=True)
    prefix = bool(step.get("prefix", False))
    rk = right[right_on + [c for c in expand if c not in right_on]].copy()
    names = {c: (f"{other_name}.{c}" if prefix else c) for c in expand}
    clash = [n for c, n in names.items() if n in df.columns]
    if clash:
        raise PqError(f"expanding would create duplicate columns {clash}: turn on the table-name prefix or skip them")
    rk = rk.rename(columns={c: f"__r__{c}" for c in rk.columns})
    lk = df.copy()
    lk["__left_row__"] = range(len(lk))
    for a, b in zip(left_on, right_on):
        lk[f"__k__{a}"] = [_py(v) for v in lk[a]]
        rk[f"__k__{a}"] = [_py(v) for v in rk[f"__r__{b}"]]
    keys = [f"__k__{a}" for a in left_on]
    merged = lk.merge(rk, on=keys, how=how, indicator=True, sort=False)
    if kind == "left_anti":
        merged = merged[merged["_merge"] == "left_only"]
    merged = merged.sort_values("__left_row__", kind="stable", na_position="last")
    out = merged[list(df.columns)].copy()
    for c in expand:
        out[names[c]] = [None if kind == "left_anti" else _py(v) for v in merged[f"__r__{c}"]]
    return out


def _append(df: pd.DataFrame, step: dict[str, Any], tables: dict[str, pd.DataFrame], lookup: dict[str, str]) -> pd.DataFrame:
    names = _keys(step, "tables") or _keys(step, "table")
    if not names:
        raise PqError("choose the table(s) to append")
    frames = [df] + [_table(tables, lookup, n) for n in names]
    cols: list[str] = []
    for f in frames:
        cols += [c for c in f.columns if c not in cols]
    return pd.concat([f.reindex(columns=cols).astype("object") for f in frames], ignore_index=True)


def _group(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    by = _cols(df, step.get("columns"))
    aggs = step.get("aggregations")
    if not isinstance(aggs, list) or not aggs:
        raise PqError("add at least one aggregation")
    groups: dict[tuple[Any, ...], list[int]] = {}
    for i, key in enumerate(df[by].itertuples(index=False, name=None)):
        groups.setdefault(tuple(_py(v) for v in key), []).append(i)
    rows = []
    for key, idx in groups.items():
        row = list(key)
        for a in aggs:
            opn = str(a.get("operation", ""))
            if opn == "count_rows":
                row.append(len(idx))
                continue
            c = _cols(df, [a.get("column")])[0]
            vals = [v for v in (_py(df[c].iat[i]) for i in idx) if v is not None]
            if opn == "count_distinct":
                row.append(len(set(vals)))
            elif not vals:
                row.append(None)
            elif opn == "sum":
                row.append(sum(vals))
            elif opn == "average":
                row.append(sum(vals) / len(vals))
            elif opn == "min":
                row.append(min(vals))
            elif opn == "max":
                row.append(max(vals))
            else:
                raise PqError(f"unknown aggregation {opn!r}")
        rows.append(row)
    names = by + [str(a.get("name") or a.get("operation")) for a in aggs]
    return pd.DataFrame(rows, columns=names, dtype="object")


def _unpivot(others: bool) -> Callable[..., pd.DataFrame]:
    def run(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
        chosen = _cols(df, step.get("columns"))
        keep = [c for c in df.columns if (c in chosen) == others]
        turn = [c for c in df.columns if c not in keep]
        if not turn:
            raise PqError("no column is left to unpivot")
        clash = [c for c in ("Attribute", "Value") if c in keep]
        if clash:
            raise PqError(f"a column named {clash[0]!r} already exists: rename it first")
        rows = []
        for rec in df[keep + turn].itertuples(index=False, name=None):
            head = [_py(v) for v in rec[: len(keep)]]
            for c, v in zip(turn, rec[len(keep):]):
                if _py(v) is not None:  # like Power Query, an empty cell gives no row
                    rows.append([*head, c, _py(v)])
        return pd.DataFrame(rows, columns=[*keep, "Attribute", "Value"], dtype="object")

    return run


def _pivot(df: pd.DataFrame, step: dict[str, Any], *_: Any) -> pd.DataFrame:
    c = _col(df, step)
    v = _col(df, step, "values_column")
    if c == v:
        raise PqError("the values column must be another column")
    how = str(step.get("aggregation") or "sum")
    fns: dict[str, Callable[[list[Any]], Any]] = {
        "sum": sum, "count": len, "min": min, "max": max, "average": lambda x: sum(x) / len(x)}
    if how != "none" and how not in fns:
        raise PqError(f"unknown aggregation {how!r}")
    by = [x for x in df.columns if x not in (c, v)]
    names: list[str] = []
    cells: dict[tuple[Any, ...], dict[str, list[Any]]] = {}
    for rec in df[[*by, c, v]].itertuples(index=False, name=None):
        name = _py(rec[-2])
        if name is None:
            raise PqError(f"{c!r} has empty cells: replace them first, a column needs a name")
        name = str(name)
        if name not in names:
            names.append(name)
        cells.setdefault(tuple(_py(x) for x in rec[:-2]), {}).setdefault(name, []).append(_py(rec[-1]))
    clash = [n for n in names if n in by]
    if clash:
        raise PqError(f"the new column {clash[0]!r} already exists")
    rows = []
    for key, got in cells.items():
        row = list(key)
        for n in names:
            vals = [x for x in got.get(n, []) if x is not None]
            if how == "none":
                if len(got.get(n, [])) > 1:
                    raise PqError("Don't Aggregate: a cell would hold several values. Choose an aggregation or group first")
                row.append(vals[0] if vals else None)
            elif how == "count":
                row.append(len(vals))
            else:
                if how in ("sum", "average") and any(isinstance(x, str) for x in vals):
                    raise PqError(f"{v!r} is text: choose Count, or change its type first")
                row.append(fns[how](vals) if vals else None)
        rows.append(row)
    return pd.DataFrame(rows, columns=[*by, *names], dtype="object")


_OPS: dict[str, Callable[..., pd.DataFrame]] = {
    "choose_columns": _choose,
    "remove_columns": _remove,
    "rename_column": _rename,
    "change_type": _change_type,
    "filter_rows": _filter,
    "replace_values": _replace,
    "trim": _text_op(lambda s: s.strip()),
    "clean": _text_op(lambda s: "".join(ch for ch in s if ch.isprintable() or ch == " ")),
    "lowercase": _text_op(str.lower),
    "uppercase": _text_op(str.upper),
    "capitalize_each_word": _text_op(_proper),
    "remove_duplicates": _dedupe,
    "fill_down": _fill_down,
    "split_column": _split,
    "add_custom_column": _custom,
    "add_conditional_column": _conditional,
    "merge_queries": _merge,
    "append_queries": _append,
    "unpivot_columns": _unpivot(False),
    "unpivot_other_columns": _unpivot(True),
    "pivot_column": _pivot,
    "group_by": _group,
}
