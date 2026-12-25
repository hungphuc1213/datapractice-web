# packages/grader/grader/dax.py
"""A small DAX engine for the Power BI course (decision 2026-12-16): learners write measures and calculated columns
on the web, and the grader evaluates them on a star schema the way Power BI does, cell by cell of a "visual".

Supported (enough for Power BI Fundamentals, extensible for Intermediate):
  definitions   Measure = <expr>   (also `Measure := <expr>`),  table[column] = <expr>  (calculated column)
  syntax        numbers, "text", TRUE / FALSE, + - * / ^ &, = == <> < > <= >=, && ||, NOT, IN { ... },
                VAR x = ... RETURN ..., table[column], 'quoted table'[column], [Measure], // -- /* */ comments
  aggregation   SUM AVERAGE MIN MAX COUNT COUNTA COUNTBLANK COUNTROWS DISTINCTCOUNT
                SUMX AVERAGEX MINX MAXX COUNTX (with context transition on measures)
  logic / maths DIVIDE IF SWITCH AND OR NOT TRUE FALSE BLANK ISBLANK COALESCE ROUND ROUNDUP ROUNDDOWN ABS INT
                MAX(a, b) MIN(a, b)
  text / dates  LEFT RIGHT MID LEN UPPER LOWER TRIM CONCATENATE FORMAT DATE YEAR QUARTER MONTH DAY TODAY
  relations     RELATED
  filters       CALCULATE FILTER ALL REMOVEFILTERS ALLEXCEPT ALLSELECTED KEEPFILTERS VALUES DISTINCT
                SELECTEDVALUE HASONEVALUE
  time          TOTALYTD TOTALQTD TOTALMTD DATESYTD DATESQTD DATESMTD SAMEPERIODLASTYEAR DATEADD
                PARALLELPERIOD DATESINPERIOD DATESBETWEEN
Relationships are one-to-many with a single cross-filter direction (dimension -> fact); the marked date table drops
its other filters when its date column is filtered, as in Power BI. Learner-caused problems raise DaxError.
"""

from __future__ import annotations

import calendar
import datetime as dt
import math
import re
from dataclasses import dataclass, field
from typing import Any

import pandas as pd

BLANK = None
ROW = "__row__"  # filter key for a row-level (table) filter
MAX_DEPTH = 60


class DaxError(Exception):
    """A problem in the learner's DAX (shown to the learner)."""


class DaxTimeout(DaxError):
    pass


# ----------------------------------------------------------------------------------------------------- lexer
_TOKEN_RE = re.compile(
    r"""
    (?P<ws>\s+)
  | (?P<comment>//[^\n]*|--[^\n]*|/\*.*?\*/)
  | (?P<num>\d+(?:\.\d*)?(?:[eE][+-]?\d+)?|\.\d+)
  | (?P<str>"(?:[^"]|"")*")
  | (?P<qtable>'(?:[^']|'')+')
  | (?P<bracket>\[[^\]]*\])
  | (?P<op>:=|==|<>|<=|>=|&&|\|\||[-+*/^&=<>(),{}])
  | (?P<ident>[A-Za-z_][A-Za-z0-9_.]*)
    """,
    re.VERBOSE | re.DOTALL,
)


@dataclass
class Tok:
    kind: str  # num str ident qtable bracket op eof
    value: str
    pos: int


def tokenize(text: str) -> list[Tok]:
    out: list[Tok] = []
    pos = 0
    while pos < len(text):
        m = _TOKEN_RE.match(text, pos)
        if not m:
            line = text.count("\n", 0, pos) + 1
            if re.match(r"\.\s*\[", text[pos:]):  # dim_date[date].[Year]
                raise DaxError(f"Line {line}: `.[Year]`, `.[Month]`... belong to the auto date/time hierarchy, which a "
                               "marked date table does not have. Use YEAR(...), MONTH(...), QUARTER(...) instead.")
            raise DaxError(f"Unexpected character {text[pos]!r} on line {line}.")
        kind = m.lastgroup or ""
        if kind not in ("ws", "comment"):
            out.append(Tok(kind, m.group(), pos))
        pos = m.end()
    out.append(Tok("eof", "", len(text)))
    return out


# ------------------------------------------------------------------------------------------------------ AST
@dataclass
class Node:
    kind: str  # num str bool blank col meas table call bin un var list
    value: Any = None
    args: list[Any] = field(default_factory=list)


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


class Parser:
    PREC = [("||",), ("&&",), ("=", "==", "<>", "<", ">", "<=", ">=", "IN"), ("&",), ("+", "-"), ("*", "/"), ("^",)]

    def __init__(self, text: str) -> None:
        self.text = text
        self.toks = tokenize(text)
        self.i = 0

    # helpers
    def peek(self, k: int = 0) -> Tok:
        return self.toks[min(self.i + k, len(self.toks) - 1)]

    def next(self) -> Tok:
        t = self.toks[self.i]
        self.i += 1
        return t

    def expect(self, value: str) -> Tok:
        t = self.next()
        if t.value.upper() != value.upper():
            got = t.value or "the end of the formula"
            raise DaxError(f"Expected {value!r} but found {got!r} (line {_line_of(self.text, t.pos)}).")
        return t

    def is_op(self, t: Tok, ops: tuple[str, ...]) -> bool:
        if t.kind == "op" and t.value in ops:
            return True
        return t.kind == "ident" and t.value.upper() in ops and t.value.upper() in ("IN", "NOT")

    # grammar
    def expression(self) -> Node:
        return self.binary(0)

    def binary(self, level: int) -> Node:
        if level == len(self.PREC):
            return self.unary()
        left = self.binary(level + 1)
        while True:
            t = self.peek()
            if t.kind == "op" and t.value in self.PREC[level]:
                self.next()
                right = self.binary(level + 1)
                left = Node("bin", "=" if t.value == "==" else t.value, [left, right])
            elif "IN" in self.PREC[level] and t.kind == "ident" and t.value.upper() == "IN":
                self.next()
                right = self.binary(level + 1)
                left = Node("bin", "IN", [left, right])
            elif "IN" in self.PREC[level] and t.kind == "ident" and t.value.upper() == "NOT" and self.peek(1).value.upper() == "IN":
                self.next()
                self.next()
                right = self.binary(level + 1)
                left = Node("un", "NOT", [Node("bin", "IN", [left, right])])
            else:
                return left

    def unary(self) -> Node:
        t = self.peek()
        if t.kind == "op" and t.value in ("-", "+"):
            self.next()
            inner = self.unary()
            return inner if t.value == "+" else Node("un", "-", [inner])
        if t.kind == "ident" and t.value.upper() == "NOT" and self.peek(1).value != "(":
            self.next()
            return Node("un", "NOT", [self.unary()])
        return self.primary()

    def primary(self) -> Node:
        t = self.next()
        if t.kind == "num":
            return Node("num", float(t.value) if any(c in t.value for c in ".eE") else int(t.value))
        if t.kind == "str":
            return Node("str", t.value[1:-1].replace('""', '"'))
        if t.kind == "bracket":
            return Node("meas", t.value[1:-1].strip())
        if t.kind == "op" and t.value == "(":
            e = self.expression()
            self.expect(")")
            return e
        if t.kind == "op" and t.value == "{":
            items = []
            if self.peek().value != "}":
                items.append(self.expression())
                while self.peek().value == ",":
                    self.next()
                    items.append(self.expression())
            self.expect("}")
            return Node("list", None, items)
        if t.kind == "qtable":
            name = t.value[1:-1].replace("''", "'")
            if self.peek().kind == "bracket":
                return Node("col", (name, self.next().value[1:-1].strip()))
            return Node("table", name)
        if t.kind == "ident":
            up = t.value.upper()
            if up == "VAR":
                return self.var_block(t)
            if self.peek().kind == "bracket":
                return Node("col", (t.value, self.next().value[1:-1].strip()))
            if self.peek().value == "(":
                self.next()
                args: list[Node] = []
                if self.peek().value != ")":
                    args.append(self.expression())
                    while self.peek().value == ",":
                        self.next()
                        args.append(self.expression())
                self.expect(")")
                return Node("call", up, args)
            if up in ("TRUE", "FALSE"):
                return Node("bool", up == "TRUE")
            return Node("table", t.value)  # a table name, or a VAR name (resolved at evaluation)
        got = t.value or "the end of the formula"
        raise DaxError(f"Unexpected {got!r} (line {_line_of(self.text, t.pos)}).")

    def var_block(self, first: Tok) -> Node:
        names: list[tuple[str, Node]] = []
        tok = first
        while tok.value.upper() == "VAR":
            name = self.next()
            if name.kind != "ident":
                raise DaxError(f"VAR needs a name (line {_line_of(self.text, name.pos)}).")
            self.expect("=")
            names.append((name.value, self.expression()))
            tok = self.peek()
            if tok.value.upper() == "VAR":
                self.next()
        self.expect("RETURN")
        return Node("var", names, [self.expression()])


# ------------------------------------------------------------------------------------------- definitions
_DEF_RE = re.compile(r"^(?P<name>(?:'[^'\n]+'|[A-Za-z_][\w ]*)\[[^\]\n]+\]|[^\s=\[\]()\"'][^=\[\]\"'\n]*?)\s*:?=(?![=<>])")


@dataclass
class Definition:
    name: str  # measure name, or "table[column]" for a calculated column
    expr: Node
    table: str | None = None  # calculated column: its table
    column: str | None = None


def parse_definitions(code: str) -> list[Definition]:
    """`Name = expr` blocks, each starting at the beginning of a line (column 0). A block that does not parse on its
    own (a long formula with an unindented line) is merged with the next one."""
    lines = code.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    starts = [i for i, ln in enumerate(lines) if ln[:1] not in ("", " ", "\t") and _DEF_RE.match(ln) and not ln.lstrip().startswith(("//", "--"))]
    if not starts:
        if code.strip():
            raise DaxError("Write each measure as `Measure name = formula`, starting at the beginning of a line.")
        raise DaxError("The code is empty.")
    head = "\n".join(lines[: starts[0]]).strip()
    if head and not all(ln.strip().startswith(("//", "--")) or not ln.strip() for ln in lines[: starts[0]]):
        raise DaxError("Write each measure as `Measure name = formula`, starting at the beginning of a line.")
    blocks = [(s, (starts[k + 1] if k + 1 < len(starts) else len(lines))) for k, s in enumerate(starts)]
    defs: list[Definition] = []
    k = 0
    while k < len(blocks):
        start, end = blocks[k]
        last_error: DaxError | None = None
        while True:
            text = "\n".join(lines[start:end])
            m = _DEF_RE.match(text)
            assert m
            body = text[m.end():]
            try:
                p = Parser(body)
                expr = p.expression()
                if p.peek().kind != "eof":
                    t = p.peek()
                    raise DaxError(f"Unexpected {t.value!r} after the formula of {m.group('name').strip()} "
                                   f"(line {start + _line_of(body, t.pos)}).")
                break
            except DaxError as exc:
                last_error = exc
                if k + 1 < len(blocks):  # maybe the next "definition" was a line of this formula
                    k += 1
                    end = blocks[k][1]
                    continue
                raise last_error from None
        name = m.group("name").strip()
        cm = re.fullmatch(r"('?)(.+?)\1\[(.+)\]", name)
        if cm:
            defs.append(Definition(name, expr, cm.group(2).strip(), cm.group(3).strip()))
        else:
            defs.append(Definition(name, expr))
        k += 1
    seen: set[str] = set()
    for d in defs:
        key = d.name.casefold()
        if key in seen:
            raise DaxError(f"{d.name} is defined twice.")
        seen.add(key)
    return defs


# ------------------------------------------------------------------------------------------------ model
@dataclass
class Relationship:
    many: str  # fact table (lower)
    many_col: str
    one: str  # dimension table (lower)
    one_col: str


class Model:
    def __init__(self, tables: dict[str, pd.DataFrame], relationships: list[tuple[str, str, str, str]], date_table: tuple[str, str] | None):
        self.tables: dict[str, pd.DataFrame] = {}
        self.names: dict[str, str] = {}
        self.cols: dict[str, dict[str, str]] = {}
        for name, df in tables.items():
            key = name.casefold()
            self.tables[key] = df.reset_index(drop=True)
            self.names[key] = name
            self.cols[key] = {c.casefold(): c for c in df.columns}
        self.rels = [Relationship(a.casefold(), b, c.casefold(), d) for a, b, c, d in relationships]
        self.date_table = (date_table[0].casefold(), date_table[1]) if date_table else None
        self._distinct: dict[tuple[str, str], list[Any]] = {}

    def table(self, name: str) -> str:
        key = name.casefold()
        if key not in self.tables:
            raise DaxError(f"Table '{name}' does not exist. Tables: {', '.join(self.names.values())}.")
        return key

    def column(self, table: str, col: str) -> tuple[str, str]:
        t = self.table(table)
        c = self.cols[t].get(col.casefold())
        if c is None:
            raise DaxError(f"Column {self.names[t]}[{col}] does not exist.")
        return t, c

    def add_column(self, table: str, col: str, values: pd.Series) -> None:
        t = self.table(table)
        if col.casefold() in self.cols[t]:
            raise DaxError(f"Column {self.names[t]}[{col}] already exists: choose another name.")
        self.tables[t] = self.tables[t].assign(**{col: values.values})
        self.cols[t][col.casefold()] = col

    def distinct(self, t: str, c: str) -> list[Any]:
        key = (t, c)
        if key not in self._distinct:
            self._distinct[key] = [_py(v) for v in pd.unique(self.tables[t][c])]
        return self._distinct[key]

    def expanded(self, t: str) -> list[str]:
        """The table plus the dimensions it reaches (its expanded table in DAX terms)."""
        out, todo = [t], [t]
        while todo:
            cur = todo.pop()
            for r in self.rels:
                if r.many == cur and r.one not in out:
                    out.append(r.one)
                    todo.append(r.one)
        return out


def _py(v: Any) -> Any:
    if v is None:
        return None
    if isinstance(v, float) and math.isnan(v):
        return None
    if v is pd.NaT:
        return None
    if isinstance(v, pd.Timestamp):
        return v.date()
    if hasattr(v, "item"):
        try:
            v = v.item()
        except (ValueError, AttributeError):
            pass
    if isinstance(v, dt.datetime):
        return v.date()
    return v


Filters = frozenset  # of ((table, column), frozenset(values))


def _fdict(f: Filters) -> dict[tuple[str, str], frozenset]:
    return dict(f)


@dataclass
class RowCtx:
    """Row context: table -> row label (base table rows) or {column: value} (rows of VALUES / ALL(col))."""

    rows: dict[str, Any]


class Engine:
    def __init__(self, model: Model, definitions: list[Definition], step_limit: int = 3_000_000):
        self.m = model
        self.measures: dict[str, Definition] = {}
        self.steps = 0
        self.step_limit = step_limit
        self._mask_cache: dict[tuple[str, Filters], pd.Series] = {}
        for d in definitions:
            if d.table is None:
                self.measures[d.name.casefold()] = d
        for d in definitions:  # calculated columns first, in order
            if d.table is not None:
                t, _ = self.m.table(d.table), None
                values = self.column_values(t, d.expr)
                self.m.add_column(d.table, d.column or "", values)
                self._mask_cache.clear()

    # --------------------------------------------------------------------------------- filter machinery
    def tick(self, n: int = 1) -> None:
        self.steps += n
        if self.steps > self.step_limit:
            raise DaxTimeout("The formula is too slow to evaluate (too many rows or nested iterations).")

    def mask(self, t: str, f: Filters) -> pd.Series:
        key = (t, f)
        hit = self._mask_cache.get(key)
        if hit is not None:
            return hit
        df = self.m.tables[t]
        mask = pd.Series(True, index=df.index)
        for (ft, fc), vals in f:
            if ft != t:
                continue
            if fc == ROW:
                mask &= df.index.isin(list(vals))
            else:
                mask &= df[fc].map(_py).isin(vals) if df[fc].dtype == object else df[fc].isin(list(vals))
        for r in self.m.rels:
            if r.many == t and any(ft == r.one or ft in self.m.expanded(r.one)[1:] for (ft, _), _v in f):
                dm = self.mask(r.one, f)
                keys = set(self.m.tables[r.one].loc[dm, r.one_col].tolist())
                mask &= df[r.many_col].isin(keys)
        self.tick(len(df) // 50 + 1)
        self._mask_cache[key] = mask
        return mask

    def visible(self, t: str, f: Filters) -> pd.DataFrame:
        return self.m.tables[t][self.mask(t, f)]

    # ----------------------------------------------------------------------------------------- evaluation
    def eval(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int = 0) -> Any:
        if depth > MAX_DEPTH:
            raise DaxError("The formula is nested too deeply (a measure may refer to itself).")
        self.tick()
        k = n.kind
        if k in ("num", "str", "bool", "lit"):
            return n.value
        if k == "var":
            env2 = dict(env)
            for name, expr in n.value:
                env2[name.casefold()] = self.eval(expr, f, row, env2, depth + 1)
            return self.eval(n.args[0], f, row, env2, depth + 1)
        if k == "table":
            v = env.get(str(n.value).casefold(), _MISSING)
            if v is not _MISSING:
                return v
            raise DaxError(f"'{n.value}' is a table, not a value. Use an aggregation such as COUNTROWS({n.value}).")
        if k == "meas":
            return self.measure_or_column(n.value, f, row, env, depth)
        if k == "col":
            t, c = self.m.column(*n.value)
            if row is not None and t in row.rows:
                return self.row_value(row, t, c)
            raise DaxError(f"{self.m.names[t]}[{c}] is a column: a measure needs an aggregation such as "
                           f"SUM({self.m.names[t]}[{c}]), or RELATED inside a calculated column.")
        if k == "un":
            v = self.eval(n.args[0], f, row, env, depth + 1)
            if n.value == "-":
                return None if v is None else -_num(v)
            return not _bool(v)
        if k == "bin":
            return self.binop(n, f, row, env, depth)
        if k == "list":
            raise DaxError("A list { ... } can only be used after IN.")
        if k == "call":
            return self.call(n, f, row, env, depth)
        raise DaxError("Unsupported expression.")

    def row_value(self, row: RowCtx, t: str, c: str) -> Any:
        r = row.rows[t]
        if isinstance(r, dict):
            if c not in r:
                raise DaxError(f"{self.m.names[t]}[{c}] is not available in this row.")
            return r[c]
        return _py(self.m.tables[t].at[r, c])

    def measure_or_column(self, name: str, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> Any:
        d = self.measures.get(name.casefold())
        if d is not None:
            if row is not None:  # context transition
                f = self.transition(f, row)
            return self.eval(d.expr, f, None, {}, depth + 1)
        if row is not None:
            for t in row.rows:
                c = self.m.cols[t].get(name.casefold())
                if c is not None:
                    return self.row_value(row, t, c)
        known = ", ".join(f"[{x.name}]" for x in self.measures.values()) or "none yet"
        raise DaxError(f"[{name}] is not a measure of this code (measures defined: {known}).")

    def transition(self, f: Filters, row: RowCtx) -> Filters:
        d = _fdict(f)
        for t, r in row.rows.items():
            if isinstance(r, dict):
                for c, v in r.items():
                    d[(t, c)] = frozenset([v])
            else:
                d[(t, ROW)] = frozenset([r])
        return frozenset(d.items())

    def binop(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> Any:
        op = n.value
        if op == "&&":
            return _bool(self.eval(n.args[0], f, row, env, depth + 1)) and _bool(self.eval(n.args[1], f, row, env, depth + 1))
        if op == "||":
            return _bool(self.eval(n.args[0], f, row, env, depth + 1)) or _bool(self.eval(n.args[1], f, row, env, depth + 1))
        a = self.eval(n.args[0], f, row, env, depth + 1)
        if op == "IN":
            right = n.args[1]
            if right.kind != "list":
                raise DaxError("IN needs a list such as {\"A\", \"B\"}.")
            items = [self.eval(x, f, row, env, depth + 1) for x in right.args]
            return any(_eq(a, x) for x in items)
        b = self.eval(n.args[1], f, row, env, depth + 1)
        return binary(op, a, b)

    # --------------------------------------------------------------------------------- table expressions
    def table_expr(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> "RowSet":
        if n.kind == "table":
            v = env.get(str(n.value).casefold(), _MISSING)
            if isinstance(v, RowSet):
                return v
            t = self.m.table(str(n.value))
            return RowSet(t, None, list(self.visible(t, f).index))
        if n.kind == "call":
            name = n.value
            if name == "FILTER":
                _arity(n, 2, 2)
                base = self.table_expr(n.args[0], f, row, env, depth + 1)
                if base.columns is None and row is None:
                    sub = self.m.tables[base.table].loc[base.rows]
                    fast = self.veval(n.args[1], base.table, sub, env)
                    if fast is not None:
                        self.tick(len(sub))
                        return base.subset([r for r, ok in zip(base.rows, fast) if _bool(ok)])
                keep = [r for r in base.iter_rows(self) if _bool(self.eval(n.args[1], f, self.push(row, base, r), env, depth + 1))]
                return base.subset(keep)
            if name in ("ALL", "REMOVEFILTERS", "ALLSELECTED"):
                if not n.args:
                    raise DaxError(f"{name}() without arguments cannot be used as a table here.")
                seen = self.selected if name == "ALLSELECTED" else frozenset()
                if n.args[0].kind == "table":
                    t = self.m.table(str(n.args[0].value))
                    return RowSet(t, None, list(self.visible(t, seen).index if seen else self.m.tables[t].index))
                cols = [self.col_ref(a) for a in n.args]
                return self.distinct_rows(cols, seen)
            if name in ("VALUES", "DISTINCT"):
                _arity(n, 1, 1)
                if n.args[0].kind == "table":
                    t = self.m.table(str(n.args[0].value))
                    return RowSet(t, None, list(self.visible(t, f).index))
                return self.distinct_rows([self.col_ref(n.args[0])], f)
            if name in _TIME_FUNCS:
                return self.time_table(n, f, row, env, depth)
            if name == "CALCULATETABLE":
                if not n.args:
                    raise DaxError("CALCULATETABLE needs a table.")
                f2 = self.apply_filters(n.args[1:], f, row, env, depth)
                return self.table_expr(n.args[0], f2, None, env, depth + 1)
        raise DaxError("A table is expected here (a table name, FILTER(...), ALL(...), VALUES(...) or a date function).")

    def distinct_rows(self, cols: list[tuple[str, str]], f: Filters) -> "RowSet":
        t = cols[0][0]
        if any(c[0] != t for c in cols):
            raise DaxError("The columns must come from the same table.")
        df = self.visible(t, f) if f else self.m.tables[t]
        names = [c for _, c in cols]
        uniq = df[names].drop_duplicates()
        rows = [{c: _py(v) for c, v in zip(names, rec)} for rec in uniq.itertuples(index=False, name=None)]
        return RowSet(t, names, rows)

    def push(self, row: RowCtx | None, rs: "RowSet", r: Any) -> RowCtx:
        rows = dict(row.rows) if row else {}
        rows[rs.table] = r
        return RowCtx(rows)

    def col_ref(self, n: Node) -> tuple[str, str]:
        if n.kind != "col":
            raise DaxError("A column reference such as table[column] is expected here.")
        return self.m.column(*n.value)

    # ------------------------------------------------------------------------------------- CALCULATE
    def apply_filters(self, args: list[Node], f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> Filters:
        d = _fdict(self.transition(f, row) if row is not None else f)
        outer = frozenset(d.items())
        new: list[tuple[str, tuple[tuple[str, str], frozenset]]] = []  # ("set"|"keep", item)
        removals: list[Node] = []
        for a in args:
            if a.kind == "call" and a.value in ("ALL", "REMOVEFILTERS", "ALLSELECTED", "ALLEXCEPT") and not self._used_as_table(a):
                removals.append(a)
                continue
            keep = False
            if a.kind == "call" and a.value == "KEEPFILTERS":
                _arity(a, 1, 1)
                a, keep = a.args[0], True
            for item in self.filter_items(a, outer, env, depth):
                new.append(("keep" if keep else "set", item))
        for a in removals:
            self.remove(a, d)
        for mode, ((t, c), vals) in new:
            if mode == "keep" and (t, c) in d:
                d[(t, c)] = d[(t, c)] & vals
            else:
                d[(t, c)] = vals
            if self.m.date_table and t == self.m.date_table[0] and c.casefold() == self.m.date_table[1].casefold():
                for key in [k for k in d if k[0] == t and k != (t, c)]:
                    del d[key]
        return frozenset(d.items())

    def _used_as_table(self, a: Node) -> bool:
        return False

    def remove(self, a: Node, d: dict[tuple[str, str], frozenset]) -> None:
        name = a.value
        if name == "ALLSELECTED":  # drops the filters of the visual's rows, keeps the slicers and page filters
            before = set(d)
            self.remove(Node("call", "ALL", a.args), d)
            for key, vals in self.selected:
                if not a.args or key in before - set(d):
                    d[key] = vals
            return
        if not a.args:
            d.clear()
            return
        if name == "ALLEXCEPT":
            t = self.m.table(str(a.args[0].value)) if a.args[0].kind == "table" else None
            if t is None:
                raise DaxError("ALLEXCEPT needs a table first, then the columns to keep.")
            keep = {self.col_ref(x) for x in a.args[1:]}
            for tt in self.m.expanded(t):
                for key in [k for k in d if k[0] == tt and k not in keep]:
                    del d[key]
            return
        for x in a.args:
            if x.kind == "table":
                t = self.m.table(str(x.value))
                for tt in self.m.expanded(t):
                    for key in [k for k in d if k[0] == tt]:
                        del d[key]
            else:
                t, c = self.col_ref(x)
                d.pop((t, c), None)

    def filter_items(self, a: Node, outer: Filters, env: dict[str, Any], depth: int) -> list[tuple[tuple[str, str], frozenset]]:
        # Boolean filter on one column: `col = x`, `col IN {...}`, `col >= x`, NOT, || on the same column.
        if a.kind == "bin" and a.value == "&&":
            return self.filter_items(a.args[0], outer, env, depth) + self.filter_items(a.args[1], outer, env, depth)
        cols = _columns_in(a)
        if a.kind in ("bin", "un") or (a.kind == "call" and a.value not in _TABLE_FUNCS):
            if len(cols) != 1:
                raise DaxError("A CALCULATE filter must test one column, e.g. fact_orders[status] = \"Completed\" "
                               "(use FILTER for conditions on several columns).")
            t, c = self.m.column(*cols[0])
            keep = []
            for v in self.m.distinct(t, c):
                if _bool(self.eval(a, outer, RowCtx({t: {c: v}}), env, depth + 1)):
                    keep.append(v)
            return [((t, c), frozenset(keep))]
        rs = self.table_expr(a, outer, None, env, depth + 1)
        if rs.columns is None:  # whole-table rows (FILTER(table, ...))
            return [((rs.table, ROW), frozenset(rs.rows))]
        return [((rs.table, c), frozenset(r[c] for r in rs.rows)) for c in rs.columns]

    # ------------------------------------------------------------------------------------------- time
    def dates_arg(self, n: Node) -> tuple[str, str]:
        t, c = self.col_ref(n)
        if not self.m.date_table or (t, c.casefold()) != (self.m.date_table[0], self.m.date_table[1].casefold()):
            dtn = self.m.date_table
            want = f"{self.m.names[dtn[0]]}[{dtn[1]}]" if dtn else "the date table's date column"
            raise DaxError(f"Time intelligence functions need the date column of the date table: {want}.")
        return t, c

    def time_table(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> "RowSet":
        name = n.value
        if row is not None:
            f = self.transition(f, row)
        t, c = self.dates_arg(n.args[0]) if n.args else (None, None)
        if t is None:
            raise DaxError(f"{name} needs the date column of the date table.")
        alld = sorted(d for d in self.m.distinct(t, c) if d is not None)
        allset = set(alld)
        vis = sorted({_py(v) for v in self.visible(t, f)[c]} - {None})
        out: list[dt.date] = []
        if name in ("DATESYTD", "DATESQTD", "DATESMTD"):
            _arity(n, 1, 2 if name == "DATESYTD" else 1)
            if vis:
                last = vis[-1]
                if name == "DATESYTD":
                    em, ed = _year_end(n.args[1]) if len(n.args) == 2 else (12, 31)
                    closed = _month_day(last.year, em, ed)  # last day of the (fiscal) year that ends this year
                    start = (closed if last > closed else _month_day(last.year - 1, em, ed)) + dt.timedelta(days=1)
                elif name == "DATESQTD":
                    start = dt.date(last.year, 3 * ((last.month - 1) // 3) + 1, 1)
                else:
                    start = dt.date(last.year, last.month, 1)
                out = [d for d in alld if start <= d <= last]
        elif name == "SAMEPERIODLASTYEAR":
            _arity(n, 1, 1)
            out = _shift(vis, -12, "MONTH", allset)
        elif name.startswith(("PREVIOUS", "NEXT")):  # the whole day / month / quarter / year next to the current dates
            _arity(n, 1, 1)
            back = name.startswith("PREVIOUS")
            unit = name.removeprefix("PREVIOUS").removeprefix("NEXT")
            if vis:
                lo = _period_start(vis[0] if back else vis[-1], unit)
                lo = _add(lo, -1 if back else 1, unit)
                hi = _add(lo, 1, unit) - dt.timedelta(days=1)
                out = [d for d in alld if lo <= d <= hi]
        elif name in ("DATEADD", "PARALLELPERIOD"):
            _arity(n, 3, 3)
            k = _num(self.eval(n.args[1], f, None, env, depth + 1))
            unit = _interval(n.args[2])
            if name == "DATEADD":
                out = _shift(vis, int(k), unit, allset)
            else:
                shifted = _shift(vis, int(k) * (12 if unit == "YEAR" else 3 if unit == "QUARTER" else 1),
                                 "MONTH" if unit != "DAY" else "DAY", allset)
                if shifted:
                    lo, hi = min(shifted), max(shifted)
                    if unit == "YEAR":
                        lo, hi = dt.date(lo.year, 1, 1), dt.date(hi.year, 12, 31)
                    elif unit == "QUARTER":
                        lo = dt.date(lo.year, 3 * ((lo.month - 1) // 3) + 1, 1)
                        hm = 3 * ((hi.month - 1) // 3) + 3
                        hi = dt.date(hi.year, hm, calendar.monthrange(hi.year, hm)[1])
                    else:
                        lo, hi = lo.replace(day=1), hi.replace(day=calendar.monthrange(hi.year, hi.month)[1])
                    out = [d for d in alld if lo <= d <= hi]
        elif name == "DATESINPERIOD":
            _arity(n, 4, 4)
            start = self.eval(n.args[1], f, None, env, depth + 1)
            if not isinstance(start, dt.date):
                raise DaxError("DATESINPERIOD needs a date as second argument, e.g. MAX(dim_date[date]).")
            k = int(_num(self.eval(n.args[2], f, None, env, depth + 1)))
            unit = _interval(n.args[3])
            other = _add(start, k, unit)
            lo, hi = (other + dt.timedelta(days=1), start) if k < 0 else (start, other - dt.timedelta(days=1))
            out = [d for d in alld if lo <= d <= hi]
        elif name == "DATESBETWEEN":
            _arity(n, 3, 3)
            lo = self.eval(n.args[1], f, None, env, depth + 1) or (alld[0] if alld else None)
            hi = self.eval(n.args[2], f, None, env, depth + 1) or (alld[-1] if alld else None)
            out = [d for d in alld if lo <= d <= hi]
        return RowSet(t, [c], [{c: d} for d in out])

    # ------------------------------------------------------------------------------------------ calls
    def call(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> Any:
        name, args = n.value, n.args
        ev = lambda x, r=row: self.eval(x, f, r, env, depth + 1)  # noqa: E731
        if name in _TABLE_FUNCS and name not in ("CALCULATE",):
            raise DaxError(f"{name} returns a table: use it inside CALCULATE, COUNTROWS or an X function.")
        if name == "CALCULATE":
            if not args:
                raise DaxError("CALCULATE needs an expression.")
            f2 = self.apply_filters(args[1:], f, row, env, depth)
            return self.eval(args[0], f2, None, env, depth + 1)
        if name in ("TOTALYTD", "TOTALQTD", "TOTALMTD"):
            _arity(n, 2, 4 if name == "TOTALYTD" else 3)
            fn = {"TOTALYTD": "DATESYTD", "TOTALQTD": "DATESQTD", "TOTALMTD": "DATESMTD"}[name]
            rest, dates = list(args[2:]), [args[1]]
            if name == "TOTALYTD" and rest and rest[-1].kind == "str":  # year_end_date, e.g. "6-30"
                dates.append(rest.pop())
            extra = [Node("call", fn, dates), *rest]
            f2 = self.apply_filters(extra, f, row, env, depth)
            return self.eval(args[0], f2, None, env, depth + 1)
        if name in ("SUM", "AVERAGE", "COUNT", "COUNTA", "COUNTBLANK", "DISTINCTCOUNT", "DISTINCTCOUNTNOBLANK") or (name in ("MIN", "MAX") and len(args) == 1):
            _arity(n, 1, 1)
            t, c = self.col_ref(args[0])
            s = self.visible(t, f)[c]  # aggregations ignore the row context (no context transition outside CALCULATE)
            vals = [v for v in (_py(x) for x in s) if v is not None]
            if name == "COUNTBLANK":
                return (len(s) - len(vals)) or None
            if name in ("DISTINCTCOUNT", "DISTINCTCOUNTNOBLANK"):  # DISTINCTCOUNT counts BLANK as one value
                blank = name == "DISTINCTCOUNT" and len(vals) < len(s)
                return len(set(vals)) + blank or None
            if name in ("COUNT", "COUNTA"):
                return len(vals) or None
            if not vals:
                return None
            if name == "SUM":
                return _sum(vals)
            if name == "AVERAGE":
                return _sum(vals) / len(vals)
            return min(vals) if name == "MIN" else max(vals)
        if name in ("MIN", "MAX"):
            _arity(n, 2, 2)
            a, b = ev(args[0]), ev(args[1])
            vals = [v for v in (a, b) if v is not None]
            if not vals:
                return None
            return min(vals) if name == "MIN" else max(vals)
        if name == "COUNTROWS":
            _arity(n, 0, 1)
            if not args:
                raise DaxError("COUNTROWS needs a table, e.g. COUNTROWS(fact_orders).")
            rs = self.table_expr(args[0], f, row, env, depth + 1)
            return len(rs.rows) or None
        if name in ("SUMX", "AVERAGEX", "MINX", "MAXX", "COUNTX"):
            _arity(n, 2, 2)
            rs = self.table_expr(args[0], f, row, env, depth + 1)
            vals = []
            fast = None
            if rs.columns is None and row is None:
                fast = self.veval(args[1], rs.table, self.m.tables[rs.table].loc[rs.rows], env)
            if fast is not None:
                self.tick(len(rs.rows))
                vals = [v for v in fast if v is not None]
            for r in ([] if fast is not None else rs.iter_rows(self)):
                v = self.eval(args[1], f, self.push(row, rs, r), env, depth + 1)
                if v is not None:
                    vals.append(v)
            if name == "COUNTX":
                return len(vals) or None
            if not vals:
                return None
            nums = [_num(v) for v in vals] if name in ("SUMX", "AVERAGEX") else vals
            if name == "SUMX":
                return _sum(nums)
            if name == "AVERAGEX":
                return _sum(nums) / len(nums)
            return min(nums) if name == "MINX" else max(nums)
        if name == "DIVIDE":
            _arity(n, 2, 3)
            a, b = ev(args[0]), ev(args[1])
            if b is None or _num(b) == 0:
                return ev(args[2]) if len(args) == 3 else None
            if a is None:
                return None
            return _num(a) / _num(b)
        if name == "IF":
            _arity(n, 2, 3)
            if _bool(ev(args[0])):
                return ev(args[1])
            return ev(args[2]) if len(args) == 3 else None
        if name == "SWITCH":
            if len(args) < 3:
                raise DaxError("SWITCH needs an expression, then value / result pairs (and an optional else result).")
            subject = ev(args[0])
            pairs = args[1:]
            for i in range(0, len(pairs) - 1, 2):
                if _eq(subject, ev(pairs[i])):
                    return ev(pairs[i + 1])
            return ev(pairs[-1]) if len(pairs) % 2 == 1 else None
        if name == "AND":
            _arity(n, 2, 2)
            return _bool(ev(args[0])) and _bool(ev(args[1]))
        if name == "OR":
            _arity(n, 2, 2)
            return _bool(ev(args[0])) or _bool(ev(args[1]))
        if name == "NOT":
            _arity(n, 1, 1)
            return not _bool(ev(args[0]))
        if name in ("TRUE", "FALSE"):
            return name == "TRUE"
        if name == "BLANK":
            return None
        if name == "ISBLANK":
            _arity(n, 1, 1)
            return ev(args[0]) is None
        if name == "COALESCE":
            for a in args:
                v = ev(a)
                if v is not None:
                    return v
            return None
        if name in ("ROUND", "ROUNDUP", "ROUNDDOWN"):
            _arity(n, 1, 2)
            v = ev(args[0])
            if v is None:
                return None
            k = int(_num(ev(args[1]))) if len(args) == 2 else 0
            q = 10 ** k
            x = _num(v) * q
            if name == "ROUND":
                r = math.floor(abs(x) + 0.5 + 1e-9) * (1 if x >= 0 else -1)
            elif name == "ROUNDUP":
                r = math.ceil(abs(x) - 1e-9) * (1 if x >= 0 else -1)
            else:
                r = math.floor(abs(x) + 1e-9) * (1 if x >= 0 else -1)
            return r / q if k > 0 else int(r / q) if k == 0 else r / q
        if name == "ABS":
            _arity(n, 1, 1)
            v = ev(args[0])
            return None if v is None else abs(_num(v))
        if name == "INT":
            _arity(n, 1, 1)
            v = ev(args[0])
            return None if v is None else math.floor(_num(v))
        if name == "RELATED":
            _arity(n, 1, 1)
            t, c = self.col_ref(args[0])
            return self.related(t, c, row)
        if name in ("SELECTEDVALUE", "HASONEVALUE"):
            _arity(n, 1, 2)
            t, c = self.col_ref(args[0])
            vals = {_py(v) for v in self.visible(t, f)[c]}
            if name == "HASONEVALUE":
                return len(vals) == 1
            if len(vals) == 1:
                return next(iter(vals))
            return ev(args[1]) if len(args) == 2 else None
        if name in ("YEAR", "MONTH", "DAY", "QUARTER"):
            _arity(n, 1, 1)
            v = ev(args[0])
            if v is None:
                return None
            d = _date(v)
            return {"YEAR": d.year, "MONTH": d.month, "DAY": d.day, "QUARTER": (d.month - 1) // 3 + 1}[name]
        if name == "DATE":
            _arity(n, 3, 3)
            y, mth, d = (int(_num(ev(a))) for a in args)
            try:
                return dt.date(y, mth, d)
            except ValueError as exc:
                raise DaxError(f"DATE({y}, {mth}, {d}) is not a valid date.") from exc
        if name == "TODAY":
            return dt.date.today()
        if name == "FORMAT":
            _arity(n, 2, 2)
            return _format(ev(args[0]), str(ev(args[1])))
        if name in ("UPPER", "LOWER", "TRIM", "LEN"):
            _arity(n, 1, 1)
            v = ev(args[0])
            s = "" if v is None else _text(v)
            return {"UPPER": s.upper(), "LOWER": s.lower(), "TRIM": " ".join(s.split()), "LEN": len(s)}[name]
        if name in ("LEFT", "RIGHT"):
            _arity(n, 1, 2)
            s = _text(ev(args[0]))
            k = int(_num(ev(args[1]))) if len(args) == 2 else 1
            return s[:k] if name == "LEFT" else (s[-k:] if k else "")
        if name == "MID":
            _arity(n, 3, 3)
            s = _text(ev(args[0]))
            st, ln = int(_num(ev(args[1]))), int(_num(ev(args[2])))
            return s[st - 1: st - 1 + ln]
        if name == "CONCATENATE":
            _arity(n, 2, 2)
            return _text(ev(args[0])) + _text(ev(args[1]))
        if name in _KNOWN_UNSUPPORTED:
            raise DaxError(f"{name} is not available in this course's DAX engine yet.")
        raise DaxError(f"Unknown function {name}.")

    def related(self, t: str, c: str, row: RowCtx | None) -> Any:
        if row is None:
            raise DaxError("RELATED only works in a row context (a calculated column or an X function).")
        for base, r in row.rows.items():
            if isinstance(r, dict):
                continue
            path = self._path(base, t)
            if path is None:
                continue
            cur_t, cur_r = base, r
            for rel in path:
                key = self.m.tables[cur_t].at[cur_r, rel.many_col]
                dim = self.m.tables[rel.one]
                hit = dim.index[dim[rel.one_col] == key]
                if len(hit) == 0:
                    return None
                cur_t, cur_r = rel.one, hit[0]
            return _py(self.m.tables[cur_t].at[cur_r, c])
        raise DaxError(f"RELATED({self.m.names[t]}[{c}]): no relationship leads from the current row to {self.m.names[t]}.")

    def _path(self, src: str, dst: str) -> list[Relationship] | None:
        if src == dst:
            return []
        for r in self.m.rels:
            if r.many == src:
                rest = self._path(r.one, dst)
                if rest is not None:
                    return [r, *rest]
        return None


    # ---------------------------------------------------------------------------- vectorized row context
    def veval(self, n: Node, t: str, df: pd.DataFrame, env: dict[str, Any]) -> pd.Series | None:
        """The value of a row-context expression for every row of `df` (rows of base table `t`) at once, or None
        when the expression needs the slow row-by-row path (measures, CALCULATE, nested iterators...)."""
        k = n.kind
        idx = df.index
        if k in ("num", "str", "bool"):
            return pd.Series([n.value] * len(idx), index=idx, dtype="object")
        if k == "col":
            try:
                tt, c = self.m.column(*n.value)
            except DaxError:
                return None
            return df[c].map(_py).astype("object") if tt == t else None
        if k == "meas":
            if str(n.value).casefold() in self.measures:
                return None
            c = self.m.cols[t].get(str(n.value).casefold())
            return None if c is None else df[c].map(_py).astype("object")
        if k == "table":
            v = env.get(str(n.value).casefold(), _MISSING)
            if v is _MISSING or isinstance(v, RowSet):
                return None
            return pd.Series([v] * len(idx), index=idx, dtype="object")
        if k == "un":
            a = self.veval(n.args[0], t, df, env)
            if a is None:
                return None
            if n.value == "-":
                return a.map(lambda x: None if x is None else -_num(x))
            return a.map(lambda x: not _bool(x))
        if k == "bin":
            if n.value == "IN":
                a = self.veval(n.args[0], t, df, env)
                if a is None or n.args[1].kind != "list" or any(x.kind not in ("num", "str", "bool") for x in n.args[1].args):
                    return None
                items = [x.value for x in n.args[1].args]
                return a.map(lambda x: any(_eq(x, y) for y in items))
            a = self.veval(n.args[0], t, df, env)
            b = self.veval(n.args[1], t, df, env)
            if a is None or b is None:
                return None
            op = n.value
            if op == "&&":
                return pd.Series([_bool(x) and _bool(y) for x, y in zip(a, b)], index=idx, dtype="object")
            if op == "||":
                return pd.Series([_bool(x) or _bool(y) for x, y in zip(a, b)], index=idx, dtype="object")
            return pd.Series([binary(op, x, y) for x, y in zip(a, b)], index=idx, dtype="object")
        if k == "call":
            name, args = n.value, n.args
            if name == "RELATED" and len(args) == 1 and args[0].kind == "col":
                try:
                    dt_, dc = self.m.column(*args[0].value)
                except DaxError:
                    return None
                path = self._path(t, dt_)
                if path is None:
                    return None
                keys = df[path[0].many_col] if path else None
                cur = keys
                for i, rel in enumerate(path):
                    dim = self.m.tables[rel.one]
                    nxt = path[i + 1].many_col if i + 1 < len(path) else dc
                    lookup = dict(zip(dim[rel.one_col], dim[nxt]))
                    cur = cur.map(lambda x, lk=lookup: lk.get(x))
                return cur.map(_py).astype("object") if cur is not None else None
            sub = [self.veval(a, t, df, env) for a in args]
            if any(x is None for x in sub):
                return None
            rows = list(zip(*[list(x) for x in sub])) if sub else [()] * len(idx)
            if name in ("CALCULATE", "SUM", "COUNTROWS", "AVERAGE", "MIN", "MAX", "DISTINCTCOUNT", "DISTINCTCOUNTNOBLANK", "SELECTEDVALUE") or name in _TABLE_FUNCS:
                return None
            out = []
            for vals in rows:
                fake = Node("call", name, [Node("lit", v) for v in vals])
                out.append(self.call(fake, frozenset(), None, {}, 0))
            return pd.Series(out, index=idx, dtype="object")
        if k == "lit":
            return pd.Series([n.value] * len(idx), index=idx, dtype="object")
        return None

    # -------------------------------------------------------------------------------- calculated column
    def column_values(self, t: str, expr: Node) -> pd.Series:
        df = self.m.tables[t]
        fast = self.veval(expr, t, df, {})
        if fast is not None:
            self.tick(len(df))
            return fast
        vals = []
        for idx in df.index:
            vals.append(self.eval(expr, frozenset(), RowCtx({t: idx}), {}, 0))
        return pd.Series(vals, index=df.index, dtype="object")


_MISSING = object()
_TIME_FUNCS = {"DATESYTD", "DATESQTD", "DATESMTD", "SAMEPERIODLASTYEAR", "DATEADD", "PARALLELPERIOD", "DATESINPERIOD",
               "DATESBETWEEN", "PREVIOUSDAY", "PREVIOUSMONTH", "PREVIOUSQUARTER", "PREVIOUSYEAR", "NEXTDAY", "NEXTMONTH",
               "NEXTQUARTER", "NEXTYEAR"}
_TABLE_FUNCS = _TIME_FUNCS | {"FILTER", "ALL", "REMOVEFILTERS", "ALLSELECTED", "ALLEXCEPT", "VALUES", "DISTINCT",
                              "CALCULATETABLE", "KEEPFILTERS"}
_KNOWN_UNSUPPORTED = {"RANKX", "TOPN", "SUMMARIZE", "ADDCOLUMNS", "SUMMARIZECOLUMNS", "USERELATIONSHIP", "CROSSFILTER",
                      "TREATAS", "LOOKUPVALUE", "EARLIER", "RELATEDTABLE", "GENERATE", "CROSSJOIN", "UNION",
                      "ENDOFMONTH", "STARTOFMONTH", "ISFILTERED",
                      "ISINSCOPE", "USERPRINCIPALNAME", "SEARCH", "FIND", "SUBSTITUTE", "VALUE", "CALENDAR",
                      "CALENDARAUTO"}


@dataclass
class RowSet:
    table: str
    columns: list[str] | None  # None: rows of the base table (row labels); else dict rows with these columns
    rows: list[Any]

    def iter_rows(self, eng: Engine) -> list[Any]:
        eng.tick(len(self.rows))
        return list(self.rows)

    def subset(self, keep: list[Any]) -> "RowSet":
        return RowSet(self.table, self.columns, keep)


def _columns_in(n: Node) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []

    def walk(x: Any) -> None:
        if isinstance(x, Node):
            if x.kind == "col":
                if x.value not in out:
                    out.append(x.value)
            if x.kind == "call" and x.value == "CALCULATE":
                return
            for a in x.args:
                walk(a)
            if x.kind == "var":
                for _, e in x.value:
                    walk(e)

    walk(n)
    return out


def _arity(n: Node, lo: int, hi: int) -> None:
    if not lo <= len(n.args) <= hi:
        want = f"{lo}" if lo == hi else f"{lo} to {hi}"
        raise DaxError(f"{n.value} takes {want} argument(s), not {len(n.args)}.")


def _interval(n: Node) -> str:
    name = str(n.value).upper() if n.kind in ("table", "str") else ""
    if name not in ("DAY", "MONTH", "QUARTER", "YEAR"):
        raise DaxError("The interval must be DAY, MONTH, QUARTER or YEAR.")
    return name


def _add(d: dt.date, k: int, unit: str) -> dt.date:
    if unit == "DAY":
        return d + dt.timedelta(days=k)
    months = k * (12 if unit == "YEAR" else 3 if unit == "QUARTER" else 1)
    y, m0 = divmod(d.month - 1 + months, 12)
    y += d.year
    m = m0 + 1
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def _month_day(y: int, m: int, d: int) -> dt.date:
    return dt.date(y, m, min(d, calendar.monthrange(y, m)[1]))


def _period_start(d: dt.date, unit: str) -> dt.date:
    if unit == "DAY":
        return d
    month = 1 if unit == "YEAR" else 3 * ((d.month - 1) // 3) + 1 if unit == "QUARTER" else d.month
    return dt.date(d.year, month, 1)


def _year_end(n: Node) -> tuple[int, int]:
    """The year_end_date argument of DATESYTD / TOTALYTD: "12-31", "6/30", "31/12", "2025-06-30"."""
    nums = [int(x) for x in re.findall(r"\d+", str(n.value))] if n.kind == "str" else []
    nums = [x for x in nums if x <= 31][:2]
    if len(nums) == 2:
        m, d = nums if nums[0] <= 12 else nums[::-1]
        if 1 <= m <= 12 and d >= 1:
            return m, d
    raise DaxError('The year end must be a text such as "12-31" or "6-30".')


def _shift(dates: list[dt.date], k: int, unit: str, allset: set[dt.date]) -> list[dt.date]:
    if not dates:
        return []
    out = {_add(d, k, unit) for d in dates}
    if unit != "DAY":  # a whole month shifts to the whole target month (end-of-month rule)
        months = {(d.year, d.month) for d in dates}
        for (y, m) in months:
            days = calendar.monthrange(y, m)[1]
            if sum(1 for d in dates if (d.year, d.month) == (y, m)) == days:
                ty = _add(dt.date(y, m, 1), k, unit)
                out |= {dt.date(ty.year, ty.month, dd) for dd in range(1, calendar.monthrange(ty.year, ty.month)[1] + 1)}
    return sorted(d for d in out if d in allset)


def _num(v: Any) -> float:
    if v is None:
        return 0
    if isinstance(v, bool):
        return 1 if v else 0
    if isinstance(v, (int, float)):
        return v
    if isinstance(v, dt.date):
        return (v - dt.date(1899, 12, 30)).days
    try:
        return float(str(v))
    except ValueError as exc:
        raise DaxError(f"Cannot convert {v!r} to a number.") from exc


def _sum(vals: list[Any]) -> Any:
    total = 0
    for v in vals:
        total += _num(v)
    return total


def _bool(v: Any) -> bool:
    if v is None:
        return False
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    raise DaxError(f"Cannot use {v!r} as TRUE / FALSE.")


def _text(v: Any) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def _date(v: Any) -> dt.date:
    if isinstance(v, dt.date):
        return v
    raise DaxError(f"{v!r} is not a date.")


def _eq(a: Any, b: Any) -> bool:
    if a is None or b is None:
        return (a is None or a == 0 or a == "") and (b is None or b == 0 or b == "")
    if isinstance(a, str) and isinstance(b, str):
        return a.casefold() == b.casefold()
    if isinstance(a, (int, float, bool)) and isinstance(b, (int, float, bool)):
        return float(a) == float(b)
    return a == b


def _cmp(a: Any, b: Any) -> int:
    if a is None:
        a = "" if isinstance(b, str) else 0 if not isinstance(b, dt.date) else dt.date.min
    if b is None:
        b = "" if isinstance(a, str) else 0 if not isinstance(a, dt.date) else dt.date.min
    if isinstance(a, str) and isinstance(b, str):
        a, b = a.casefold(), b.casefold()
    elif isinstance(a, str) != isinstance(b, str):
        raise DaxError(f"Cannot compare {a!r} with {b!r} (text and number).")
    elif isinstance(a, dt.date) != isinstance(b, dt.date):
        a, b = _num(a), _num(b)
    return (a > b) - (a < b)


def binary(op: str, a: Any, b: Any) -> Any:
    if op == "&":
        return _text(a) + _text(b)
    if op in ("=", "<>"):
        r = _eq(a, b)
        return r if op == "=" else not r
    if op in ("<", ">", "<=", ">="):
        c = _cmp(a, b)
        return {"<": c < 0, ">": c > 0, "<=": c <= 0, ">=": c >= 0}[op]
    if op in ("+", "-"):
        if a is None and b is None:
            return None
        if isinstance(a, dt.date) and op in ("+", "-") and isinstance(b, (int, float)):
            return a + dt.timedelta(days=b if op == "+" else -b)
        x, y = _num(a), _num(b)
        return x + y if op == "+" else x - y
    if op in ("*", "/", "^"):
        if a is None or b is None:
            return None
        x, y = _num(a), _num(b)
        if op == "*":
            return x * y
        if op == "^":
            return x**y
        if y == 0:
            return math.inf if x > 0 else -math.inf if x < 0 else None
        return x / y
    raise DaxError(f"Unknown operator {op}.")


_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


_DATE_TOKEN_RE = re.compile(r'\\(.)|"([^"]*)"|(d{1,4}|m{1,4}|y+|q+)|([^A-Za-z])', re.IGNORECASE)


def _format_date(v: dt.date, fmt: str) -> str:
    """Custom date formats of FORMAT: d dd ddd dddd, m mm mmm mmmm, yy yyyy, q, plus \\x and "text" literals."""
    out, pos = [], 0
    while pos < len(fmt):
        m = _DATE_TOKEN_RE.match(fmt, pos)
        if not m:
            raise DaxError(f'FORMAT pattern {fmt!r} is not supported here (use "mmm", "mmmm", "yyyy", "yyyy-mm", "q"...).')
        pos = m.end()
        if m.group(3) is None:
            out.append(next(g for g in m.groups() if g is not None))
            continue
        tok = m.group(3).lower()
        k = len(tok)
        if tok[0] == "d":
            out.append(str(v.day) if k == 1 else f"{v.day:02d}" if k == 2 else calendar.day_name[v.weekday()][:3 if k == 3 else None])
        elif tok[0] == "m":
            out.append(str(v.month) if k == 1 else f"{v.month:02d}" if k == 2 else calendar.month_name[v.month][:3 if k == 3 else None])
        elif tok[0] == "y":
            out.append(f"{v.year % 100:02d}" if k <= 2 else str(v.year))
        else:
            out.append(str((v.month - 1) // 3 + 1))
    return "".join(out)


def _format(v: Any, fmt: str) -> str:
    if v is None:
        return ""
    f = fmt.strip()
    if isinstance(v, dt.date):
        return _format_date(v, f)
    x = _num(v)
    if f in ("0", "#,0", "#,##0"):
        return f"{round(x):,}" if "," in f else str(round(x))
    if f in ("0.00", "#,0.00", "#,##0.00"):
        return f"{x:,.2f}" if "," in f else f"{x:.2f}"
    if f in ("0%", "0.0%", "0.00%"):
        k = f.count("0") - 1
        return f"{x * 100:.{k}f}%"
    raise DaxError(f"FORMAT pattern {fmt!r} is not supported here.")


# --------------------------------------------------------------------------------------------- visuals
@dataclass
class Visual:
    """What the grader shows: a table visual with `rows` (group-by columns), slicer `filters` and `values` (measure
    names the learner defines). Output columns: the row columns (named like the column) then one per value."""

    rows: list[str]
    values: list[str]
    filters: dict[str, list[Any]] = field(default_factory=dict)


_COL_RE = re.compile(r"^\s*'?([^'\[]+?)'?\s*\[\s*([^\]]+?)\s*\]\s*$")


def _parse_col(model: Model, ref: str) -> tuple[str, str]:
    m = _COL_RE.match(ref)
    if not m:
        raise ValueError(f"bad column reference {ref!r}")
    return model.column(m.group(1), m.group(2))


def evaluate_visual(model: Model, code: str, visual: Visual, step_limit: int = 3_000_000) -> pd.DataFrame:
    defs = parse_definitions(code)
    eng = Engine(model, defs, step_limit)
    missing = [v for v in visual.values if v.casefold() not in eng.measures]
    if missing:
        names = ", ".join(f"[{m}]" for m in missing)
        raise DaxError(f"Define the measure(s) {names} (exact name, e.g. `{missing[0]} = ...`).")
    base: dict[tuple[str, str], frozenset] = {}
    for ref, vals in visual.filters.items():
        t, c = _parse_col(model, ref)
        base[(t, c)] = frozenset(_py(v) if not isinstance(v, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v)
                                 else dt.date.fromisoformat(v) for v in vals)
    eng.selected = frozenset(base.items())
    group = [_parse_col(model, r) for r in visual.rows]
    combos: list[dict[tuple[str, str], Any]] = [{}]
    by_table: dict[str, list[str]] = {}
    for t, c in group:
        by_table.setdefault(t, []).append(c)
    for t, cols in by_table.items():
        df = eng.m.tables[t][cols].drop_duplicates()
        vals = [dict(zip(cols, (_py(v) for v in rec))) for rec in df.itertuples(index=False, name=None)]
        combos = [{**cb, **{(t, c): v[c] for c in cols}} for cb in combos for v in vals]
    out_rows = []
    for cb in combos:
        if any(key in base and v not in base[key] for key, v in cb.items()):
            continue  # outside the slicer selection
        d = dict(base)
        for key, v in cb.items():
            d[key] = frozenset([v])
            if model.date_table and key[0] == model.date_table[0] and key[1].casefold() == model.date_table[1].casefold():
                for k2 in [k for k in d if k[0] == key[0] and k != key and k not in cb]:
                    del d[k2]
        f = frozenset(d.items())
        vals = [_finite(eng.eval(eng.measures[v.casefold()].expr, f, None, {}, 0)) for v in visual.values]
        if group and all(v is None for v in vals):
            continue
        out_rows.append([cb[g] for g in group] + vals)
    cols = [c for _, c in group] + [v.strip() for v in visual.values]
    frame = pd.DataFrame(out_rows, columns=cols, dtype="object")
    if group:
        frame = frame.sort_values([c for _, c in group], kind="stable", key=lambda s: s.map(_sortable)).reset_index(drop=True)
    return frame


def _finite(v: Any) -> Any:
    if isinstance(v, bool):
        return v
    if isinstance(v, float) and (math.isinf(v) or math.isnan(v)):
        return None
    if isinstance(v, dt.date):
        return v.isoformat()
    return v


def _sortable(v: Any) -> Any:
    return (0, "") if v is None else (1, v) if not isinstance(v, str) else (2, v)


def _out_name(measure: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", measure.casefold()).strip("_") or "value"
