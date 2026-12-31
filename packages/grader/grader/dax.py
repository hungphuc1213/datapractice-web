# packages/grader/grader/dax.py
"""A small DAX engine for the Power BI course (decision 2026-12-16): learners write measures and calculated columns
on the web, and the grader evaluates them on a star schema the way Power BI does, cell by cell of a "visual".

Supported (Power BI Fundamentals and Intermediate Power BI):
  definitions   Measure = <expr>   (also `Measure := <expr>`),  table[column] = <expr>  (calculated column)
  syntax        numbers, "text", TRUE / FALSE, + - * / ^ &, = == <> < > <= >=, && ||, NOT, IN { ... },
                VAR x = ... RETURN ..., table[column], 'quoted table'[column], [Measure], // -- /* */ comments
  aggregation   SUM AVERAGE MIN MAX COUNT COUNTA COUNTBLANK COUNTROWS DISTINCTCOUNT
                SUMX AVERAGEX MINX MAXX COUNTX MEDIANX CONCATENATEX MEDIAN (with context transition on measures)
  tables        ADDCOLUMNS SELECTCOLUMNS SUMMARIZE CROSSJOIN TOPN UNION INTERSECT EXCEPT TREATAS RELATEDTABLE, RANKX
  logic / maths DIVIDE IF SWITCH AND OR NOT TRUE FALSE BLANK ISBLANK COALESCE ROUND ROUNDUP ROUNDDOWN ABS INT
                MAX(a, b) MIN(a, b)
  text / dates  LEFT RIGHT MID LEN UPPER LOWER TRIM CONCATENATE FORMAT DATE YEAR QUARTER MONTH DAY TODAY
  relations     RELATED
  filters       CALCULATE FILTER ALL REMOVEFILTERS ALLEXCEPT ALLSELECTED KEEPFILTERS VALUES DISTINCT
                SELECTEDVALUE HASONEVALUE ISINSCOPE ISFILTERED LOOKUPVALUE USERELATIONSHIP CROSSFILTER
  time          TOTALYTD TOTALQTD TOTALMTD DATESYTD DATESQTD DATESMTD SAMEPERIODLASTYEAR DATEADD
                PARALLELPERIOD DATESINPERIOD DATESBETWEEN FIRSTDATE LASTDATE FIRSTNONBLANK LASTNONBLANK
                STARTOFMONTH / QUARTER / YEAR ENDOFMONTH / QUARTER / YEAR EOMONTH EDATE DATEDIFF
Relationships are one-to-many with a single cross-filter direction (dimension -> fact), active or inactive
(USERELATIONSHIP activates one, CROSSFILTER changes a direction); the marked date table drops its other filters when
its date column is filtered, as in Power BI. A table used as a filter also filters the dimensions it reaches
(expanded table), which is what makes a bridge table work. Learner-caused problems raise DaxError.
"""

from __future__ import annotations

import calendar
import datetime as dt
import math
import re
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd

BLANK = None
ROW = "__row__"  # filter key for a row-level (table) filter
WHOLE = "\x00whole"  # marks a CALCULATE filter made of whole rows
REL = "__rel__"  # filter key for USERELATIONSHIP / CROSSFILTER: (REL, "many.col->one.col") -> {"active" | "both" | "none"}
EXT = ""  # "table" of the columns added by ADDCOLUMNS / SELECTCOLUMNS in a row context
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
                        if up == "RANKX" and self.peek().value in (",", ")"):  # RANKX ( t, e, , ASC )
                            args.append(Node("skip"))
                        else:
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

    @property
    def key(self) -> str:
        return f"{self.many}.{self.many_col}->{self.one}.{self.one_col}"


class Model:
    def __init__(self, tables: dict[str, pd.DataFrame], relationships: list[tuple[str, str, str, str]], date_table: tuple[str, str] | None,
                 inactive: list[tuple[str, str, str, str]] | None = None):
        self.tables: dict[str, pd.DataFrame] = {}
        self.names: dict[str, str] = {}
        self.cols: dict[str, dict[str, str]] = {}
        for name, df in tables.items():
            key = name.casefold()
            self.tables[key] = df.reset_index(drop=True)
            self.names[key] = name
            self.cols[key] = {c.casefold(): c for c in df.columns}
        self.rels = [Relationship(a.casefold(), b, c.casefold(), d) for a, b, c, d in relationships]
        self.inactive = [Relationship(a.casefold(), b, c.casefold(), d) for a, b, c, d in inactive or []]
        self._one_rows: dict[str, dict[Any, Any]] = {}
        self.date_table = (date_table[0].casefold(), date_table[1]) if date_table else None
        self._distinct: dict[tuple[str, str], list[Any]] = {}
        self._plain: dict[tuple[str, str], pd.Series] = {}
        self._by_value: dict[tuple[str, str], dict[Any, list[int]]] = {}
        self._codes: dict[tuple[str, str], tuple[np.ndarray, dict[Any, int]]] = {}
        self._rel_pos: dict[str, np.ndarray] = {}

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

    def plain(self, t: str, c: str) -> pd.Series:
        """A column as plain Python values (None for BLANK); columns never change once added."""
        key = (t, c)
        if key not in self._plain:
            col = self.tables[t][c]
            self._plain[key] = pd.Series([_py(v) for v in col], index=col.index, dtype="object")
        return self._plain[key]

    def codes(self, t: str, c: str) -> tuple[np.ndarray, dict[Any, int]]:
        """A column as integer codes, with value -> code (filters compare small integers, not Python objects)."""
        key = (t, c)
        if key not in self._codes:
            known: dict[Any, int] = {}
            arr = np.fromiter((known.setdefault(v, len(known)) for v in self.plain(t, c)), dtype=np.int64, count=len(self.tables[t]))
            self._codes[key] = (arr, known)
        return self._codes[key]

    def one_positions(self, r: Relationship) -> np.ndarray:
        """For every row of the many side, the position of its row on the one side (-1: no match)."""
        if r.key not in self._rel_pos:
            rows = self.one_row(r)
            self._rel_pos[r.key] = np.fromiter((rows.get(v, -1) for v in self.plain(r.many, r.many_col)), dtype=np.int64, count=len(self.tables[r.many]))
        return self._rel_pos[r.key]

    def rows_by_value(self, t: str, c: str) -> dict[Any, list[int]]:
        key = (t, c)
        if key not in self._by_value:
            index: dict[Any, list[int]] = {}
            for i, v in self.plain(t, c).items():
                index.setdefault(v.casefold() if isinstance(v, str) else v, []).append(i)
            self._by_value[key] = index
        return self._by_value[key]

    def distinct(self, t: str, c: str) -> list[Any]:
        key = (t, c)
        if key not in self._distinct:
            self._distinct[key] = [_py(v) for v in pd.unique(self.tables[t][c])]
        return self._distinct[key]

    def one_row(self, r: Relationship) -> dict[Any, Any]:
        """Key value -> row label on the one side of a relationship."""
        if r.key not in self._one_rows:
            col = self.tables[r.one][r.one_col]
            self._one_rows[r.key] = {_py(v): i for i, v in col.items()}
        return self._one_rows[r.key]

    def shared_dims(self, t: str) -> bool:
        """True when a dimension of `t` also filters another table (several facts, bridge)."""
        dims = self.expanded(t)[1:]
        return any(r.one in dims and r.many != t and r.many not in dims for r in self.rels)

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
        self._mask_cache: dict[tuple[Any, ...], pd.Series] = {}
        self._measure_cache: dict[tuple[str, Filters], Any] = {}
        self._shared: dict[str, bool] = {}
        self._labels: dict[tuple[str, Filters], frozenset] = {}
        self._pred_cache: dict[tuple[int, tuple[Any, ...]], frozenset] = {}
        self._agg_cache: dict[tuple[str, str, str, Filters], Any] = {}
        self._dates_cache: dict[tuple[int, tuple[Any, ...], Filters], tuple[Node, list[tuple[tuple[str, str], frozenset]]]] = {}
        self._above: dict[str, frozenset] = {}
        self.selected: Filters = frozenset()
        self.scope: frozenset = frozenset()  # group-by columns of the current visual row (empty on the total)
        for d in definitions:
            if d.table is None:
                self.measures[d.name.casefold()] = d
        for d in definitions:  # calculated columns first, in order
            if d.table is not None:
                t, _ = self.m.table(d.table), None
                values = self.column_values(t, d.expr)
                self.m.add_column(d.table, d.column or "", values)
                self._mask_cache.clear()
                self._measure_cache.clear()
                self._labels.clear()
                self._agg_cache.clear()
                self._dates_cache.clear()

    # --------------------------------------------------------------------------------- filter machinery
    def tick(self, n: int = 1) -> None:
        self.steps += n
        if self.steps > self.step_limit:
            raise DaxTimeout("The formula is too slow to evaluate (too many rows or nested iterations).")

    def relations(self, f: Filters) -> tuple[list[Relationship], frozenset]:
        """The relationships in force under `f`, and the keys of those filtering in both directions."""
        special = {c: next(iter(v)) for (t, c), v in f if t == REL}
        if not special:
            return self.m.rels, frozenset()
        active = [r for r in self.m.inactive if special.get(r.key) == "active"]
        pairs = {(r.many, r.one) for r in active}
        rels = [r for r in self.m.rels if (r.many, r.one) not in pairs and special.get(r.key) != "none"]
        return rels + active, frozenset(k for k, v in special.items() if v == "both")

    def relevant(self, t: str, f: Filters) -> Filters:
        """The part of `f` that can reach `t`: filters on `t` itself and on the tables it points to. A customer filter does not
        change which dates are visible, so the answer for the dates can be reused for every customer."""
        if any(ft == REL for (ft, _), _v in f):
            return f  # USERELATIONSHIP / CROSSFILTER may open other paths
        if t not in self._above:
            above, todo = {t}, [t]
            while todo:
                x = todo.pop()
                for one in (r.one for r in self.m.rels if r.many == x and r.one not in above):
                    above.add(one)
                    todo.append(one)
            self._above[t] = frozenset(above)
        above_t = self._above[t]
        return frozenset(item for item in f if item[0][0] in above_t)

    def mask(self, t: str, f: Filters, skip: frozenset = frozenset()) -> pd.Series:
        if not skip:
            f = self.relevant(t, f)
        key = (t, f, skip)
        hit = self._mask_cache.get(key)
        if hit is not None:
            return hit
        df = self.m.tables[t]  # the index of every table is 0..n-1, so labels are positions
        keep = np.ones(len(df), dtype=bool)
        for (ft, fc), vals in f:
            if ft != t:
                continue
            if fc == ROW:
                hit_rows = np.zeros(len(df), dtype=bool)
                hit_rows[list(vals)] = True
                keep &= hit_rows
            else:
                arr, known = self.m.codes(t, fc)
                wanted = [known[v] for v in vals if v in known]
                keep &= arr == wanted[0] if len(wanted) == 1 else np.isin(arr, wanted)
        rels, both = self.relations(f)
        filtered = {ft for (ft, _), _v in f if ft != REL}
        for r in rels:
            if r.key in skip:
                continue
            if r.many == t and self._reaches(filtered, r.one, rels, both, skip | {r.key}):
                dm = self.mask(r.one, f, skip | {r.key} if both else skip).to_numpy()
                pos = self.m.one_positions(r)
                keep &= (pos >= 0) & dm[pos]
            elif r.one == t and r.key in both and self._reaches(filtered, r.many, rels, both, skip | {r.key}):
                mm = self.mask(r.many, f, skip | {r.key}).to_numpy()
                pos = self.m.one_positions(r)[mm]
                seen = np.zeros(len(df), dtype=bool)
                seen[pos[pos >= 0]] = True
                keep &= seen
        mask = pd.Series(keep, index=df.index)
        self.tick(len(df) // 50 + 1)
        self._mask_cache[key] = mask
        return mask

    def _reaches(self, filtered: set[str], t: str, rels: list[Relationship], both: frozenset, skip: frozenset) -> bool:
        """True when a filter on one of the `filtered` tables travels to `t`."""
        if t in filtered:
            return True
        for r in rels:
            if r.key in skip:
                continue
            if r.many == t and self._reaches(filtered, r.one, rels, both, skip | {r.key}):
                return True
            if r.one == t and r.key in both and self._reaches(filtered, r.many, rels, both, skip | {r.key}):
                return True
        return False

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
                table = expr.kind == "call" and expr.value in _TABLE_FUNCS and expr.value != "KEEPFILTERS"
                table = table or (expr.kind == "table" and str(expr.value).casefold() not in env2)
                env2[name.casefold()] = (self.table_expr if table else self.eval)(expr, f, row, env2, depth + 1)
            return self.eval(n.args[0], f, row, env2, depth + 1)
        if k == "table":
            v = env.get(str(n.value).casefold(), _MISSING)
            if isinstance(v, RowSet):  # a variable holding a table: one column and one row can be read as a value
                if v.columns is not None and len(self.width(v)) == 1 and len(v.rows) <= 1:
                    return self.tuples(v)[0][0] if v.rows else None
                raise DaxError(f"The variable {n.value} holds a table: use it inside CALCULATE, COUNTROWS or an X function.")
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
            key = (name.casefold(), f)
            if key not in self._measure_cache:
                self._measure_cache[key] = self.eval(d.expr, f, None, {}, depth + 1)
            return self._measure_cache[key]
        if row is not None:
            for c, v in row.rows.get(EXT, {}).items():
                if c.casefold() == name.casefold():
                    return v
            for t in row.rows:
                if t == EXT:
                    continue
                c = self.m.cols[t].get(name.casefold())
                if c is not None:
                    return self.row_value(row, t, c)
        known = ", ".join(f"[{x.name}]" for x in self.measures.values()) or "none yet"
        raise DaxError(f"[{name}] is not a measure of this code (measures defined: {known}).")

    def transition(self, f: Filters, row: RowCtx) -> Filters:
        d = _fdict(f)
        for t, r in row.rows.items():
            if t == EXT:  # columns added by ADDCOLUMNS have no lineage: they filter nothing
                continue
            if isinstance(r, dict):
                for c, v in r.items():
                    d[(t, c)] = frozenset([v])
            else:
                if t not in self._shared:
                    self._shared[t] = self.m.shared_dims(t)
                if self._shared[t]:
                    d.update(self.expand_rows(t, [r]))
                for key in [k for k in d if k[0] == t]:  # the row fixes every column, also when it comes from ALL ( t )
                    del d[key]
                d[(t, ROW)] = frozenset([r])
        return frozenset(d.items())

    def expand_rows(self, t: str, labels: Any) -> dict[tuple[str, str], frozenset]:
        """Rows of `t` as a filter on its expanded table: the rows themselves and the dimension rows they point to."""
        out: dict[tuple[str, str], frozenset] = {(t, ROW): frozenset(labels)}
        for r in self.m.rels:
            if r.many == t:
                keys = {_py(v) for v in self.m.tables[t].loc[list(labels), r.many_col]}
                rows = self.m.one_row(r)
                out.update(self.expand_rows(r.one, [rows[k] for k in keys if k in rows]))
        return out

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
                rs = self.table_expr(right, f, row, env, depth + 1)
                if rs.columns is None or len(self.width(rs)) != 1:
                    raise DaxError("IN needs a list such as {\"A\", \"B\"} or a table with one column, e.g. VALUES(table[column]).")
                return any(_eq(a, v[0]) for v in self.tuples(rs))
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
                looked_up = self.filter_by_key(n, f, row, env, depth)
                if looked_up is not None:
                    return looked_up
                base = self.table_expr(n.args[0], f, row, env, depth + 1)
                if base.columns is None:
                    sub = self.m.tables[base.table].loc[base.rows]
                    fast = self.veval(n.args[1], base.table, sub, env, row)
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
            if name in _NEW_TABLE_FUNCS:
                return self.table_call(n, f, row, env, depth)
            if name == "CALCULATETABLE":
                if not n.args:
                    raise DaxError("CALCULATETABLE needs a table.")
                f2 = self.apply_filters(n.args[1:], f, row, env, depth)
                return self.table_expr(n.args[0], f2, None, env, depth + 1)
        raise DaxError("A table is expected here (a table name, FILTER(...), ALL(...), VALUES(...) or a date function).")

    def filter_by_key(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> "RowSet | None":
        """FILTER ( history, history[key] = <one value> && ... ) for one outer row: read the few matching rows through
        an index instead of testing the whole table each time. None when the formula has another shape."""
        src = n.args[0]
        if src.kind != "table" or str(src.value).casefold() in env or str(src.value).casefold() not in self.m.tables:
            return None
        t = str(src.value).casefold()
        if row is None and not env:
            return None
        parts, todo = [], [n.args[1]]
        while todo:
            x = todo.pop()
            if x.kind == "bin" and x.value == "&&":
                todo += [x.args[1], x.args[0]]
            else:
                parts.append(x)
        for i, x in enumerate(parts):
            if x.kind != "bin" or x.value != "=":
                continue
            for col, other in (x.args, x.args[::-1]):
                if col.kind != "col" or str(col.value[0]).casefold() != t:
                    continue
                outer = other.kind == "table" and not isinstance(env.get(str(other.value).casefold()), (RowSet, type(None)))
                outer = outer or (other.kind == "col" and str(other.value[0]).casefold() != t and row is not None and str(other.value[0]).casefold() in row.rows)
                if not outer:
                    continue
                value = self.eval(other, f, row, env, depth + 1)
                if value is None or value == 0 or value == "":  # these also match BLANK
                    return None
                _, c = self.m.column(*col.value)
                if (t, f) not in self._labels:
                    self._labels[(t, f)] = frozenset(self.visible(t, f).index)
                seen = self._labels[(t, f)]
                rs = RowSet(t, None, [r for r in self.m.rows_by_value(t, c).get(value.casefold() if isinstance(value, str) else value, []) if r in seen])
                rest = parts[:i] + parts[i + 1:]
                return rs.subset([r for r in rs.iter_rows(self)
                                  if all(_bool(self.eval(y, f, self.push(row, rs, r), env, depth + 1)) for y in rest)])
        return None

    def table_call(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> "RowSet":
        name, args = n.value, n.args
        if name == "RELATEDTABLE":
            _arity(n, 1, 1)
            if args[0].kind != "table":
                raise DaxError("RELATEDTABLE needs a table name.")
            f2 = self.transition(f, row) if row is not None else f
            return self.table_expr(args[0], f2, None, env, depth + 1)
        if name in ("ADDCOLUMNS", "SELECTCOLUMNS"):
            if len(args) < 3 or len(args) % 2 == 0:
                raise DaxError(f'{name} needs a table, then pairs of "name" and expression.')
            base = self.table_expr(args[0], f, row, env, depth + 1)
            pairs = [(self._name(args[i], name), args[i + 1]) for i in range(1, len(args), 2)]
            kept = self.width(base) if name == "ADDCOLUMNS" else []
            fields = list(kept)
            for new, expr in pairs:  # SELECTCOLUMNS keeps the lineage of a plain column
                fields.append((EXT, new) if name == "ADDCOLUMNS" or expr.kind != "col" else self.col_ref(expr))
            rows = []
            self.tick(len(base.rows))
            for r in self.as_ext(base):
                ctx = RowCtx({**(row.rows if row else {}), **r})
                vals = [self.eval(expr, f, ctx, env, depth + 1) for _, expr in pairs]
                if name == "ADDCOLUMNS":
                    rows.append({**r, EXT: {**r.get(EXT, {}), **{new: v for (new, _), v in zip(pairs, vals)}}})
                else:
                    rows.append(tuple(vals))
            return RowSet(EXT, [], rows, fields) if name == "ADDCOLUMNS" else self.from_tuples(fields, rows)
        if name == "SUMMARIZE":
            if len(args) < 2:
                raise DaxError("SUMMARIZE needs a table, then the columns to group by.")
            if any(a.kind != "col" for a in args[1:]):
                raise DaxError("SUMMARIZE: only list the group-by columns here, and add the calculations with ADDCOLUMNS.")
            base = self.table_expr(args[0], f, row, env, depth + 1)
            cols = [self.col_ref(a) for a in args[1:]]
            if base.columns is not None:
                if any(c not in self.width(base) for c in cols):
                    raise DaxError("SUMMARIZE: a group-by column is not in the table.")
                pos = [self.width(base).index(c) for c in cols]
                rows = [tuple(r[p] for p in pos) for r in self.tuples(base)]
            else:
                sub = self.m.tables[base.table].loc[base.rows]
                series = []
                for t, c in cols:
                    node = Node("col", (t, c)) if t == base.table else Node("call", "RELATED", [Node("col", (t, c))])
                    v = self.veval(node, base.table, sub, {})
                    if v is None:
                        raise DaxError(f"SUMMARIZE: no relationship leads from {self.m.names[base.table]} to {self.m.names[t]}.")
                    series.append(list(v))
                self.tick(len(sub))
                rows = list(zip(*series))
            return self.from_tuples(cols, list(dict.fromkeys(rows)))
        if name == "CROSSJOIN":
            sets = [self.table_expr(a, f, row, env, depth + 1) for a in args]
            if len(sets) < 2:
                raise DaxError("CROSSJOIN needs at least two tables.")
            fields = [c for rs in sets for c in self.width(rs)]
            if len(set(fields)) < len(fields):
                raise DaxError("CROSSJOIN: a column appears in both tables.")
            rows_: list[tuple[Any, ...]] = [()]
            for rs in sets:
                self.tick(len(rows_) * max(1, len(rs.rows)))
                rows_ = [a + b for a in rows_ for b in self.tuples(rs)]
            return self.from_tuples(fields, rows_)
        if name == "TOPN":
            _arity(n, 2, 12)
            k = _num(self.eval(args[0], f, row, env, depth + 1))
            base = self.table_expr(args[1], f, row, env, depth + 1)
            orders: list[tuple[Node, bool]] = []
            for a in args[2:]:
                if a.kind in ("table", "num", "bool") and _order(a, strict=False):
                    if orders:
                        orders[-1] = (orders[-1][0], _order(a) == "DESC")
                else:
                    orders.append((a, True))
            keyed = []
            for r in base.iter_rows(self):
                ctx = self.push(row, base, r)
                keyed.append(([_sortable(self.eval(e, f, ctx, env, depth + 1)) for e, _ in orders], r))
            for i in range(len(orders) - 1, -1, -1):
                keyed.sort(key=lambda x, i=i: x[0][i], reverse=orders[i][1])
            if k < 1:
                return base.subset([])
            k = int(k)
            last = keyed[k - 1][0] if len(keyed) >= k else None
            return base.subset([r for i, (key, r) in enumerate(keyed) if i < k or key == last])  # ties are kept
        if name in ("UNION", "INTERSECT", "EXCEPT"):
            if len(args) < 2 or (name != "UNION" and len(args) != 2):
                raise DaxError(f"{name} needs two tables.")
            sets = [self.table_expr(a, f, row, env, depth + 1) for a in args]
            if len({len(self.width(rs)) for rs in sets}) != 1:
                raise DaxError(f"{name}: the tables must have the same number of columns.")
            first = self.tuples(sets[0])
            if name == "UNION":
                return self.from_tuples(self.width(sets[0]), [r for rs in sets for r in self.tuples(rs)])
            other = set(self.tuples(sets[1]))
            keep = [r for r, v in zip(sets[0].rows, first) if (v in other) == (name == "INTERSECT")]
            return sets[0].subset(keep)
        if name == "TREATAS":
            if len(args) < 2:
                raise DaxError("TREATAS needs a table, then one target column per column of that table.")
            if args[0].kind == "list":
                rows = [(self.eval(x, f, row, env, depth + 1),) for x in args[0].args]
            else:
                rows = self.tuples(self.table_expr(args[0], f, row, env, depth + 1))
            cols = [self.col_ref(a) for a in args[1:]]
            if rows and len(rows[0]) != len(cols):
                raise DaxError(f"TREATAS: the table has {len(rows[0])} column(s) but {len(cols)} target column(s) are given.")
            known = [set(self.m.distinct(t, c)) for t, c in cols]
            return self.from_tuples(cols, [r for r in dict.fromkeys(rows) if all(v in k for v, k in zip(r, known))])
        raise DaxError(f"Unknown function {name}.")

    @staticmethod
    def _name(n: Node, fn: str) -> str:
        if n.kind != "str":
            raise DaxError(f'{fn}: a new column needs a name in double quotes, e.g. "@Revenue".')
        return str(n.value).strip().removeprefix("[").removesuffix("]")

    def rankx(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> Any:
        """RANKX(table, expression, [value], [order], [ties]). An empty argument (RANKX(t, e, , ASC)) is Node 'skip'."""
        _arity(n, 2, 5)
        args = n.args
        rs = self.table_expr(args[0], f, row, env, depth + 1)
        vals = [_num(self.eval(args[1], f, self.push(row, rs, r), env, depth + 1)) for r in rs.iter_rows(self)]
        value = args[2] if len(args) > 2 and args[2].kind != "skip" else args[1]
        mine = _num(self.eval(value, f, row, env, depth + 1))
        order = _order(args[3]) if len(args) > 3 and args[3].kind != "skip" else "DESC"
        ties = str(args[4].value).upper() if len(args) > 4 and args[4].kind != "skip" else "SKIP"
        if ties not in ("SKIP", "DENSE"):
            raise DaxError("RANKX: the last argument must be SKIP or DENSE.")
        tol = 1e-9 * max(1.0, abs(mine))
        before = [v for v in vals if (v > mine + tol if order == "DESC" else v < mine - tol)]
        return (len({round(v, 6) for v in before}) if ties == "DENSE" else len(before)) + 1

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
        if rs.table == EXT:
            rows.update(r)
        else:
            rows[rs.table] = r
        return RowCtx(rows)

    # rows of any table expression as {table: ...} dicts / as tuples of values
    def as_ext(self, rs: "RowSet") -> list[dict[str, Any]]:
        return list(rs.rows) if rs.table == EXT else [{rs.table: r} for r in rs.rows]

    def width(self, rs: "RowSet") -> list[tuple[str, str]]:
        if rs.table == EXT:
            return list(rs.fields or [])
        return [(rs.table, c) for c in (rs.columns if rs.columns is not None else self.m.tables[rs.table].columns)]

    def tuples(self, rs: "RowSet") -> list[tuple[Any, ...]]:
        cols = self.width(rs)
        out = []
        for r in self.as_ext(rs):
            vals = []
            for t, c in cols:
                src = r.get(t)
                vals.append(src.get(c) if isinstance(src, dict) else _py(self.m.tables[t].at[src, c]))
            out.append(tuple(vals))
        self.tick(len(out))
        return out

    def from_tuples(self, cols: list[tuple[str, str]], rows: list[tuple[Any, ...]]) -> "RowSet":
        tables = {t for t, _ in cols}
        if len(tables) == 1 and EXT not in tables:
            t = cols[0][0]
            return RowSet(t, [c for _, c in cols], [{c: v for (_, c), v in zip(cols, r)} for r in rows])
        out = []
        for r in rows:
            item: dict[str, Any] = {}
            for (t, c), v in zip(cols, r):
                item.setdefault(t, {})[c] = v
            out.append(item)
        return RowSet(EXT, [], out, list(cols))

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
            if a.kind == "call" and a.value in ("USERELATIONSHIP", "CROSSFILTER"):
                d.update([self.rel_modifier(a)])
                continue
            keep = False
            if a.kind == "call" and a.value == "KEEPFILTERS":
                _arity(a, 1, 1)
                a, keep = a.args[0], True
            for item in self.filter_items(a, outer, env, depth):
                new.append(("keep" if keep else "set", item))
        for a in removals:
            self.remove(a, d)
        for t in {key[0] for mode, (key, _v) in new if mode == "set" and key[1] == WHOLE}:
            for key in [k for k in d if k[0] == t]:  # whole rows replace the filters on every column of the table
                del d[key]
        merged: dict[tuple[str, tuple[str, str]], frozenset] = {}  # two filters on one column must both hold
        for mode, (key, vals) in new:
            if key[1] != WHOLE:
                merged[(mode, key)] = merged[(mode, key)] & vals if (mode, key) in merged else vals
        for (mode, (t, c)), vals in sorted(merged.items(), key=lambda x: x[0][0] == "keep"):
            if mode == "keep" and (t, c) in d:
                d[(t, c)] = d[(t, c)] & vals
            else:
                d[(t, c)] = vals
            if self.m.date_table and t == self.m.date_table[0] and c.casefold() == self.m.date_table[1].casefold():
                mine = {item for _, (item, _v) in new}
                for key in [k for k in d if k[0] == t and k != (t, c) and k not in mine]:
                    del d[key]
        return frozenset(d.items())

    def rel_modifier(self, a: Node) -> tuple[tuple[str, str], frozenset]:
        _arity(a, 2, 2) if a.value == "USERELATIONSHIP" else _arity(a, 3, 3)
        ends = {(t, c.casefold()) for t, c in (self.col_ref(x) for x in a.args[:2])}
        for r in [*self.m.rels, *self.m.inactive]:
            if {(r.many, r.many_col.casefold()), (r.one, r.one_col.casefold())} == ends:
                if a.value == "USERELATIONSHIP":
                    return (REL, r.key), frozenset(["active"])
                how = str(a.args[2].value).upper()
                if how not in ("BOTH", "NONE", "ONEWAY"):
                    raise DaxError("CROSSFILTER: the direction must be BOTH, ONEWAY or NONE.")
                return (REL, r.key), frozenset([{"ONEWAY": "one"}.get(how, how.lower())])
        raise DaxError(f"{a.value}: there is no relationship between these two columns in the model.")

    def _used_as_table(self, a: Node) -> bool:
        return False

    def remove(self, a: Node, d: dict[tuple[str, str], frozenset]) -> None:
        name = a.value
        if name == "ALLSELECTED":  # drops the filters of the visual's rows, keeps the slicers and page filters
            self.remove(Node("call", "ALL", a.args), d)
            left = dict(self.selected)
            self.remove(Node("call", "ALL", a.args), left)
            for key, vals in self.selected:
                if key not in left:
                    d[key] = vals
            return
        if not a.args:
            for key in [k for k in d if k[0] != REL]:
                del d[key]
            return
        if name == "ALLEXCEPT":
            t = self.m.table(str(a.args[0].value)) if a.args[0].kind == "table" else None
            if t is None:
                raise DaxError("ALLEXCEPT needs a table first, then the columns to keep.")
            keep = {self.col_ref(x) for x in a.args[1:]}
            for tt in self.m.expanded(t):
                rows = d.get((tt, ROW))
                if rows is not None:  # a filter on whole rows also filters the columns that are kept
                    for kt, kc in keep:
                        if kt == tt:
                            vals = frozenset(_py(v) for v in self.m.tables[tt].loc[list(rows), kc])
                            d[(kt, kc)] = d.get((kt, kc), vals) & vals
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
            names = _plain_names(a)  # no measure or aggregation inside: the answer depends on the variables only
            key = None
            if names is not None and not any(isinstance(env.get(x), RowSet) for x in names):
                key = (id(a), tuple(env.get(x) for x in names))
                if key in self._pred_cache:
                    return [((t, c), self._pred_cache[key])]
            keep = []
            for v in self.m.distinct(t, c):
                if _bool(self.eval(a, outer, RowCtx({t: {c: v}}), env, depth + 1)):
                    keep.append(v)
            if key is not None:
                self._pred_cache[key] = frozenset(keep)
            return [((t, c), frozenset(keep))]
        names = _date_names(a) if self.m.date_table else None  # dates that depend on the visible dates and on variables only
        if names is None or any(isinstance(env.get(x), RowSet) for x in names):
            return self.rowset_filter(self.table_expr(a, outer, None, env, depth + 1))
        dates = self.m.date_table[0]  # type: ignore[index]
        if any(self.m.column(*c)[0] != dates for c in cols) or any(x not in env and x in self.m.names and x != dates for x in names):
            return self.rowset_filter(self.table_expr(a, outer, None, env, depth + 1))
        dkey = (id(a), tuple(env.get(x) for x in names), self.relevant(dates, outer))
        if dkey not in self._dates_cache:
            # `a` is stored too: a node built on the fly (TOTALYTD) must stay alive, or its id could be used again
            self._dates_cache[dkey] = (a, self.rowset_filter(self.table_expr(a, outer, None, env, depth + 1)))
        return list(self._dates_cache[dkey][1])

    def whole_rows(self, t: str, labels: Any) -> list[tuple[tuple[str, str], frozenset]]:
        items = self.expand_rows(t, labels)
        return [*(((key[0], WHOLE), frozenset()) for key in items), *items.items()]

    def rowset_filter(self, rs: "RowSet") -> list[tuple[tuple[str, str], frozenset]]:
        """A table used as a CALCULATE filter."""
        if rs.table != EXT and rs.columns is None:  # whole-table rows (FILTER(table, ...)) filter the expanded table
            return self.whole_rows(rs.table, rs.rows)
        if rs.table == EXT:
            if rs.rows and all(set(r) <= {next(iter(rs.rows[0])), EXT} and not isinstance(next(iter(r.values())), dict) for r in rs.rows):
                t = next(iter(rs.rows[0]))  # ADDCOLUMNS over a base table
                return self.whole_rows(t, [r[t] for r in rs.rows])
        cols = [c for c in self.width(rs) if c[0] != EXT]
        if not cols:
            raise DaxError("This table has no column of the model, so it cannot filter anything.")
        pos = [self.width(rs).index(c) for c in cols]
        rows = {tuple(r[p] for p in pos) for r in self.tuples(rs)}
        sets = [frozenset(r[i] for r in rows) for i in range(len(cols))]
        out = list(zip(cols, sets))
        if len(rows) < math.prod(len(x) for x in sets):  # correlated columns, e.g. (2025, Nov), (2026, Jan)
            t = cols[0][0]
            if any(c[0] != t for c in cols):
                raise DaxError("A filter on combinations of columns from several tables is not supported here: filter one table at a time.")
            df = self.m.tables[t]
            have = list(zip(*[[_py(v) for v in df[c]] for _, c in cols]))
            out.append(((t, ROW), frozenset(i for i, v in zip(df.index, have) if v in rows)))
        return out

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
        if name in ("FIRSTNONBLANK", "LASTNONBLANK"):  # any column; the expression is evaluated for each value
            _arity(n, 2, 2)
            t, c = self.col_ref(n.args[0])
            vals = sorted((r[c] for r in self.distinct_rows([(t, c)], f).rows if r[c] is not None), key=_sortable, reverse=name == "LASTNONBLANK")
            for v in vals:
                if self.eval(n.args[1], f, RowCtx({t: {c: v}}), env, depth + 1) is not None:
                    return RowSet(t, [c], [{c: v}])
            return RowSet(t, [c], [])
        given = None  # the dates may also come from a table, e.g. SAMEPERIODLASTYEAR ( DATESYTD ( ... ) )
        if n.args and n.args[0].kind != "col" and self.m.date_table:
            rs = self.table_expr(n.args[0], f, None, env, depth + 1)
            t, c = self.m.column(*self.m.date_table)
            if rs.columns is None or [(x, y.casefold()) for x, y in self.width(rs)] != [(t, c.casefold())]:
                raise DaxError(f"{name} needs one column of dates from the date table.")
            given = [r[0] for r in self.tuples(rs)]
        else:
            t, c = self.dates_arg(n.args[0]) if n.args else (None, None)
        if t is None:
            raise DaxError(f"{name} needs the date column of the date table.")
        alld = sorted(d for d in self.m.distinct(t, c) if d is not None)
        allset = set(alld)
        vis = sorted({_py(v) for v in (self.visible(t, f)[c] if given is None else given)} - {None})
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
        elif name in ("FIRSTDATE", "LASTDATE"):
            _arity(n, 1, 1)
            out = vis[:1] if name == "FIRSTDATE" else vis[-1:]
        elif name.startswith(("STARTOF", "ENDOF")):
            _arity(n, 1, 1)
            unit = name.removeprefix("STARTOF").removeprefix("ENDOF")
            if vis:
                d0 = _period_start(vis[0] if name.startswith("STARTOF") else vis[-1], unit)
                if name.startswith("ENDOF"):
                    d0 = _add(d0, 1, unit) - dt.timedelta(days=1)
                out = [d for d in alld if d == d0]
        elif name == "DATESBETWEEN":
            _arity(n, 3, 3)
            lo = self.eval(n.args[1], f, None, env, depth + 1) or (alld[0] if alld else None)
            hi = self.eval(n.args[2], f, None, env, depth + 1) or (alld[-1] if alld else None)
            out = [d for d in alld if lo <= d <= hi]
        return RowSet(t, [c], [{c: d} for d in out])

    # ------------------------------------------------------------------------------------------ calls
    @staticmethod
    def aggregate(name: str, s: pd.Series) -> Any:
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
        if name == "MEDIAN":
            return _median([_num(v) for v in vals])
        if name == "AVERAGE":
            return _sum(vals) / len(vals)
        return min(vals) if name == "MIN" else max(vals)

    def call(self, n: Node, f: Filters, row: RowCtx | None, env: dict[str, Any], depth: int) -> Any:
        name, args = n.value, n.args
        ev = lambda x, r=row: self.eval(x, f, r, env, depth + 1)  # noqa: E731
        if name in ("USERELATIONSHIP", "CROSSFILTER"):
            raise DaxError(f"{name} can only be used as a filter argument of CALCULATE.")
        if name in _SINGLE_DATE_FUNCS or name in ("VALUES", "DISTINCT", "SELECTCOLUMNS"):
            rs = self.table_expr(n, f, row, env, depth + 1)
            if rs.columns is None or len(self.width(rs)) != 1 or len(rs.rows) > 1:
                raise DaxError(f"{name} returns a table with several values where a single value is expected.")
            return self.tuples(rs)[0][0] if rs.rows else None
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
        if name in ("SUM", "AVERAGE", "COUNT", "COUNTA", "COUNTBLANK", "DISTINCTCOUNT", "DISTINCTCOUNTNOBLANK", "MEDIAN") or (name in ("MIN", "MAX") and len(args) == 1):
            _arity(n, 1, 1)
            t, c = self.col_ref(args[0])
            akey = (name, t, c, self.relevant(t, f))
            if akey not in self._agg_cache:  # aggregations ignore the row context (no context transition outside CALCULATE)
                self._agg_cache[akey] = self.aggregate(name, self.visible(t, f)[c])
            return self._agg_cache[akey]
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
        if name in ("SUMX", "AVERAGEX", "MINX", "MAXX", "COUNTX", "MEDIANX"):
            _arity(n, 2, 2)
            rs = self.table_expr(args[0], f, row, env, depth + 1)
            vals = []
            fast = None
            if rs.columns is None and len(rs.rows) > 8:
                fast = self.veval(args[1], rs.table, self.m.tables[rs.table].loc[rs.rows], env, row)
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
            nums = [_num(v) for v in vals] if name in ("SUMX", "AVERAGEX", "MEDIANX") else vals
            if name == "MEDIANX":
                return _median(nums)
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
        if name in ("ISINSCOPE", "ISFILTERED"):
            _arity(n, 1, 1)
            t, c = self.col_ref(args[0])
            vals = dict(f).get((t, c))
            return vals is not None and (name == "ISFILTERED" or ((t, c) in self.scope and len(vals) == 1))
        if name == "RANKX":
            return self.rankx(n, f, row, env, depth)
        if name == "CONCATENATEX":
            _arity(n, 2, 5)
            rs = self.table_expr(args[0], f, row, env, depth + 1)
            items = []
            for r in rs.iter_rows(self):
                ctx = self.push(row, rs, r)
                sort = self.eval(args[3], f, ctx, env, depth + 1) if len(args) > 3 else None
                items.append((sort, _text(self.eval(args[1], f, ctx, env, depth + 1))))
            if len(args) > 3:
                items.sort(key=lambda x: _sortable(x[0]), reverse=len(args) > 4 and _order(args[4]) == "DESC")
            return (_text(ev(args[2])) if len(args) > 2 else "").join(x for _, x in items)
        if name == "LOOKUPVALUE":
            if len(args) < 3:
                raise DaxError("LOOKUPVALUE needs a result column, then pairs of search column and value.")
            t, c = self.col_ref(args[0])
            df = self.m.tables[t]
            hit = pd.Series(True, index=df.index)
            for i in range(1, len(args) - 1, 2):
                t2, c2 = self.col_ref(args[i])
                if t2 != t:
                    raise DaxError("LOOKUPVALUE: the search columns must come from the table of the result column.")
                want = ev(args[i + 1])
                hit &= df[c2].map(lambda x, w=want: _eq(_py(x), w)).astype(bool)
            self.tick(len(df) // 10 + 1)
            found = {_py(v) for v in df.loc[hit, c]}
            if len(found) == 1:
                return next(iter(found))
            if len(args) % 2 == 0:  # alternate result
                return ev(args[-1])
            if found:
                raise DaxError(f"LOOKUPVALUE found several values of {self.m.names[t]}[{c}] for one search.")
            return None
        if name in ("EOMONTH", "EDATE"):
            _arity(n, 2, 2)
            v = ev(args[0])
            if v is None:
                return None
            d = _add(_date(v), int(_num(ev(args[1]))), "MONTH")
            return d if name == "EDATE" else d.replace(day=calendar.monthrange(d.year, d.month)[1])
        if name == "DATEDIFF":
            _arity(n, 3, 3)
            a, b = ev(args[0]), ev(args[1])
            if a is None or b is None:
                return None
            a, b, unit = _date(a), _date(b), _interval(args[2])
            if unit == "DAY":
                return (b - a).days
            months = (b.year - a.year) * 12 + b.month - a.month
            return (b.year - a.year if unit == "YEAR" else months if unit == "MONTH"
                    else (b.year - a.year) * 4 + (b.month - 1) // 3 - (a.month - 1) // 3)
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
    def veval(self, n: Node, t: str, df: pd.DataFrame, env: dict[str, Any], outer: RowCtx | None = None) -> pd.Series | None:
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
            if tt == t:
                return self.m.plain(t, c).loc[idx]
            if outer is not None and tt in outer.rows:  # a column of an outer row context: one value for every row
                return pd.Series([self.row_value(outer, tt, c)] * len(idx), index=idx, dtype="object")
            return None
        if k == "meas":
            if str(n.value).casefold() in self.measures:
                return None
            if outer is not None:
                return None
            c = self.m.cols[t].get(str(n.value).casefold())
            return None if c is None else self.m.plain(t, c).loc[idx]
        if k == "table":
            v = env.get(str(n.value).casefold(), _MISSING)
            if v is _MISSING or isinstance(v, RowSet):
                return None
            return pd.Series([v] * len(idx), index=idx, dtype="object")
        if k == "un":
            a = self.veval(n.args[0], t, df, env, outer)
            if a is None:
                return None
            if n.value == "-":
                return a.map(lambda x: None if x is None else -_num(x))
            return a.map(lambda x: not _bool(x))
        if k == "bin":
            if n.value == "IN":
                a = self.veval(n.args[0], t, df, env, outer)
                if a is None or n.args[1].kind != "list" or any(x.kind not in ("num", "str", "bool") for x in n.args[1].args):
                    return None
                items = [x.value for x in n.args[1].args]
                return a.map(lambda x: any(_eq(x, y) for y in items))
            op = n.value
            a = self.veval(n.args[0], t, df, env, outer)
            if a is None:
                return None
            if op == "&&":  # the right side only matters where the left one is TRUE
                left = [_bool(x) for x in a]
                rest = df[left]
                b = self.veval(n.args[1], t, rest, env, outer)
                if b is None:
                    return None
                right = iter(b)
                return pd.Series([x and _bool(next(right)) for x in left], index=idx, dtype="object")
            b = self.veval(n.args[1], t, df, env, outer)
            if b is None:
                return None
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
            sub = [self.veval(a, t, df, env, outer) for a in args]
            if any(x is None for x in sub):
                return None
            rows = list(zip(*[list(x) for x in sub])) if sub else [()] * len(idx)
            if name in ("CALCULATE", "SUM", "COUNTROWS", "AVERAGE", "MIN", "MAX", "DISTINCTCOUNT", "DISTINCTCOUNTNOBLANK", "SELECTEDVALUE") or name in _TABLE_FUNCS or name in _CONTEXT_FUNCS:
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
_SINGLE_DATE_FUNCS = {"FIRSTDATE", "LASTDATE", "FIRSTNONBLANK", "LASTNONBLANK", "STARTOFMONTH", "STARTOFQUARTER",
                      "STARTOFYEAR", "ENDOFMONTH", "ENDOFQUARTER", "ENDOFYEAR"}
_TIME_FUNCS = {"DATESYTD", "DATESQTD", "DATESMTD", "SAMEPERIODLASTYEAR", "DATEADD", "PARALLELPERIOD", "DATESINPERIOD",
               "DATESBETWEEN", "PREVIOUSDAY", "PREVIOUSMONTH", "PREVIOUSQUARTER", "PREVIOUSYEAR", "NEXTDAY", "NEXTMONTH",
               "NEXTQUARTER", "NEXTYEAR"} | _SINGLE_DATE_FUNCS
_NEW_TABLE_FUNCS = {"RELATEDTABLE", "ADDCOLUMNS", "SELECTCOLUMNS", "SUMMARIZE", "CROSSJOIN", "TOPN", "UNION", "INTERSECT",
                    "EXCEPT", "TREATAS"}
_TABLE_FUNCS = _TIME_FUNCS | _NEW_TABLE_FUNCS | {"FILTER", "ALL", "REMOVEFILTERS", "ALLSELECTED", "ALLEXCEPT", "VALUES",
                                                 "DISTINCT", "CALCULATETABLE", "KEEPFILTERS"}
# Scalar functions that read the filter context: never on the vectorized path, and their columns are not the tested
# column of a CALCULATE filter such as dim_date[date] <= MAX ( dim_date[date] ).
_CONTEXT_FUNCS = {"SUM", "AVERAGE", "MIN", "MAX", "COUNT", "COUNTA", "COUNTBLANK", "COUNTROWS", "DISTINCTCOUNT",
                  "DISTINCTCOUNTNOBLANK", "MEDIAN", "SELECTEDVALUE", "HASONEVALUE", "ISINSCOPE", "ISFILTERED", "RANKX",
                  "CONCATENATEX", "LOOKUPVALUE", "SUMX", "AVERAGEX", "MINX", "MAXX", "COUNTX", "MEDIANX", "CALCULATE",
                  "TOTALYTD", "TOTALQTD", "TOTALMTD"}
_KNOWN_UNSUPPORTED = {"SUMMARIZECOLUMNS", "EARLIER", "GENERATE", "USERPRINCIPALNAME", "SEARCH", "FIND", "SUBSTITUTE",
                      "VALUE", "CALENDAR", "CALENDARAUTO", "OFFSET", "INDEX", "WINDOW", "ROWNUMBER", "RANK", "GROUPBY",
                      "SELECTEDMEASURE", "PERCENTILEX.INC", "GENERATESERIES", "HASONEFILTER", "ISCROSSFILTERED"}


def _date_names(n: Node) -> list[str] | None:
    """Names used by a date table expression that only needs the visible dates and variables (no measure, no CALCULATE);
    None for everything else."""
    out: list[str] = []

    def walk(x: Any) -> bool:
        if x.kind == "call":
            if x.value not in _TIME_FUNCS - {"FIRSTNONBLANK", "LASTNONBLANK"} and x.value not in ("FILTER", "VALUES", "DISTINCT", "MIN", "MAX", "EDATE", "EOMONTH", "DATE"):
                return False
        elif x.kind == "table":
            out.append(str(x.value).casefold())
        elif x.kind not in ("col", "bin", "un", "num", "str", "bool", "lit"):
            return False
        return all(walk(a) for a in x.args)

    return out if n.kind == "call" and walk(n) else None


def _plain_names(n: Node) -> list[str] | None:
    """The variables used in a condition made of one column and constants; None when it holds a measure or a function."""
    if n.kind in ("meas", "call", "var"):
        return None
    out = [str(n.value).casefold()] if n.kind == "table" else []
    for x in n.args:
        inner = _plain_names(x) if isinstance(x, Node) else []
        if inner is None:
            return None
        out += inner
    return out


@dataclass
class RowSet:
    table: str  # EXT for a table built from several tables or with added columns (ADDCOLUMNS, SUMMARIZE...)
    columns: list[str] | None  # None: rows of the base table (row labels); else dict rows with these columns
    rows: list[Any]  # table EXT: {table: row label | {column: value}, EXT: {added column: value}}
    fields: list[tuple[str, str]] | None = None  # table EXT: its columns in order, (EXT, name) for the added ones

    def iter_rows(self, eng: Engine) -> list[Any]:
        eng.tick(len(self.rows))
        return list(self.rows)

    def subset(self, keep: list[Any]) -> "RowSet":
        return RowSet(self.table, self.columns, keep, self.fields)


def _columns_in(n: Node) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []

    def walk(x: Any) -> None:
        if isinstance(x, Node):
            if x.kind == "col":
                if x.value not in out:
                    out.append(x.value)
            if x.kind == "call" and (x.value in _TABLE_FUNCS or (x.value in _CONTEXT_FUNCS and not (x.value in ("MIN", "MAX") and len(x.args) == 2))):
                return
            for a in x.args:
                walk(a)
            if x.kind == "var":
                for _, e in x.value:
                    walk(e)

    walk(n)
    return out


def _order(n: Node, strict: bool = True) -> str:
    v = str(n.value).upper() if n.kind in ("table", "num", "bool") else ""
    v = {"0": "DESC", "FALSE": "DESC", "1": "ASC", "TRUE": "ASC"}.get(v, v)
    if v not in ("ASC", "DESC"):
        if strict:
            raise DaxError("The order must be ASC or DESC.")
        return ""
    return v


def _median(vals: list[Any]) -> Any:
    v = sorted(vals)
    k = len(v) // 2
    return v[k] if len(v) % 2 else (v[k - 1] + v[k]) / 2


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
    names the learner defines). Output columns: the row columns (named like the column) then one per value.
    `total` adds the Total row, evaluated without the row filters (its text row columns read "Total")."""

    rows: list[str]
    values: list[str]
    filters: dict[str, list[Any]] = field(default_factory=dict)
    total: bool = False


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
        df = eng.m.tables[t]
        for (bt, bc), allowed in base.items():  # slicers on the same table decide which rows exist (auto-exist)
            if bt == t:
                df = df[df[bc].map(lambda v, a=allowed: _py(v) in a)]
        df = df[cols].drop_duplicates()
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
        eng.scope = frozenset(group)
        vals = [_finite(eng.eval(eng.measures[v.casefold()].expr, f, None, {}, 0)) for v in visual.values]
        if group and all(v is None for v in vals):
            continue
        out_rows.append([cb[g] for g in group] + vals)
    cols = [c for _, c in group] + [v.strip() for v in visual.values]
    frame = pd.DataFrame(out_rows, columns=cols, dtype="object")
    if group:
        frame = frame.sort_values([c for _, c in group], kind="stable", key=lambda s: s.map(_sortable)).reset_index(drop=True)
    if group and visual.total:
        eng.scope = frozenset()
        eng._measure_cache.clear()  # ISINSCOPE depends on the row
        vals = [_finite(eng.eval(eng.measures[v.casefold()].expr, eng.selected, None, {}, 0)) for v in visual.values]
        labels = ["Total" if any(isinstance(x, str) for x in frame[c]) else None for _, c in group]
        frame = pd.concat([frame, pd.DataFrame([labels + vals], columns=cols, dtype="object")], ignore_index=True)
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
