# packages/grader/grader/spec.py
"""Pydantic models for topic.yaml and problem.yaml (architecture §3).

Only checks that need nothing but the yaml content live here. Checks that need the problem
directory (slug == folder name, data dirs exist, files present) live in `grader.loader`.
"""

from __future__ import annotations

import re
from enum import StrEnum
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

VISIBLE_TEST_ID = "visible"

IDENTIFIER_RE = re.compile(r"^[a-z_][a-z0-9_]*$")
SLUG_RE = re.compile(r"^(sql|python|excel|git|pbi)-\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*$")
TOPIC_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TEST_ID_RE = re.compile(r"^[a-z0-9_]+$")
_NUMERIC_RE = re.compile(r"^(?:NUMERIC|DECIMAL)\s*\(\s*(\d{1,4})\s*,\s*(\d{1,4})\s*\)$")

# PostgreSQL column types a problem may declare. Keys are accepted spellings (incl. common
# aliases), values the canonical name used in CREATE TABLE. NUMERIC(p,s) is handled separately.
POSTGRES_TYPES: dict[str, str] = {
    "SMALLINT": "SMALLINT",
    "INT2": "SMALLINT",
    "INTEGER": "INTEGER",
    "INT": "INTEGER",
    "INT4": "INTEGER",
    "BIGINT": "BIGINT",
    "INT8": "BIGINT",
    "REAL": "REAL",
    "FLOAT4": "REAL",
    "DOUBLE PRECISION": "DOUBLE PRECISION",
    "DOUBLE": "DOUBLE PRECISION",
    "FLOAT": "DOUBLE PRECISION",
    "FLOAT8": "DOUBLE PRECISION",
    "NUMERIC": "NUMERIC",
    "DECIMAL": "NUMERIC",
    "TEXT": "TEXT",
    "VARCHAR": "TEXT",
    "BOOLEAN": "BOOLEAN",
    "BOOL": "BOOLEAN",
    "DATE": "DATE",
    "TIMESTAMP": "TIMESTAMP",
}

INTEGER_TYPES = frozenset({"SMALLINT", "INTEGER", "BIGINT"})
FLOAT_TYPES = frozenset({"REAL", "DOUBLE PRECISION"})


def is_numeric_type(canonical: str) -> bool:
    """True for NUMERIC and NUMERIC(p,s) (exact decimal; normalized to float when compared)."""
    return canonical.startswith("NUMERIC")


def canonical_type(raw: str) -> str:
    """Return the canonical PostgreSQL type name for a declared column type, or raise ValueError."""
    text = " ".join(str(raw).strip().upper().split())
    if text in POSTGRES_TYPES:
        return POSTGRES_TYPES[text]
    match = _NUMERIC_RE.match(text)
    if match:
        precision, scale = int(match.group(1)), int(match.group(2))
        if not 1 <= precision <= 1000 or scale > precision:
            raise ValueError(f"invalid NUMERIC precision/scale: {raw!r}")
        return f"NUMERIC({precision},{scale})"
    allowed = ", ".join(sorted(set(POSTGRES_TYPES.values()))) + ", NUMERIC(p,s)"
    raise ValueError(f"unsupported column type {raw!r} (allowed: {allowed})")


TablesSchema = dict[str, dict[str, str]]


def validate_tables_schema(tables: TablesSchema, allow_empty: bool = False) -> TablesSchema:
    """Validate `{table: {column: TYPE}}` and return it with canonical type names.

    Shared by ProblemSpec and the sandbox CLI (which reads /job/tables.json). `allow_empty`: pbi problems
    have no input tables (the data is a dataset learners download), checked in ProblemSpec.
    """
    if not tables and allow_empty:
        return {}
    if not tables:
        raise ValueError("at least one table must be declared")
    out: TablesSchema = {}
    for table, columns in tables.items():
        if not isinstance(table, str) or not IDENTIFIER_RE.match(table):
            raise ValueError(f"invalid table name {table!r} (use lowercase snake_case)")
        if not isinstance(columns, dict) or not columns:
            raise ValueError(f"table {table!r} must declare at least one column")
        cols: dict[str, str] = {}
        for column, col_type in columns.items():
            if not isinstance(column, str) or not IDENTIFIER_RE.match(column):
                raise ValueError(f"invalid column name {table}.{column!r} (use lowercase snake_case)")
            try:
                cols[column] = canonical_type(col_type)
            except ValueError as exc:
                raise ValueError(f"{table}.{column}: {exc}") from exc
        out[table] = cols
    return out


class ProblemType(StrEnum):
    SQL = "sql"
    PYTHON = "python"
    EXCEL = "excel"
    GIT = "git"
    PBI = "pbi"  # Power BI (decision 2026-12-16): DAX measures or Power Query steps, evaluated by the grader


class Difficulty(StrEnum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class _StrictModel(BaseModel):
    # extra="forbid" so typos in problem.yaml (e.g. `order_matter`) fail validation loudly.
    model_config = ConfigDict(extra="forbid", frozen=True)


ARG_KINDS = ("records", "list", "scalar", "mapping", "keyed", "rows", "array", "matrix")
CONSTRUCT_RE = re.compile(r"^(?:[a-z_]+|import:[A-Za-z_][A-Za-z0-9_]*|call:\.?[A-Za-z_][A-Za-z0-9_]*)$")
PY_NAME_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


class FunctionSpec(_StrictModel):
    """`checker.function` of a python problem graded by calling a plain function ("pyfunc" mode).

    The runner (grader/runners/function.py) converts each input table to a Python value of the
    declared kind, calls `entry(*args)` in the declared order and turns the return value into a table.
    """

    entry: str
    args: dict[str, Literal["records", "list", "scalar", "mapping", "keyed", "rows", "array", "matrix"]]
    catch: list[str] = Field(default_factory=list)  # exception names returned as "raises <Name>"
    check_mutation: bool = False  # RE when the function modifies one of its arguments
    required_constructs: list[str] = Field(default_factory=list)  # e.g. comprehension, call:sorted
    forbidden_constructs: list[str] = Field(default_factory=list)  # e.g. for, nested_for, import:pandas
    harness: str = ""  # trusted author code run after the learner code (may define `entry`)
    # Positional order of the arguments. Filled from `args` when the yaml is loaded; kept as a list because
    # the DB stores checker_config as JSONB, which re-sorts object keys (args) and would swap the arguments.
    arg_order: list[str] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def _fix_arg_order(cls, data: Any) -> Any:
        if not isinstance(data, dict) or not isinstance(data.get("args"), dict):
            return data
        args = data["args"]
        order = list(data.get("arg_order") or [])
        if not order:
            return {**data, "arg_order": list(args)}
        if sorted(order) != sorted(args):
            raise ValueError(f"checker.function.arg_order {order} must list exactly the args {list(args)}")
        return {**data, "args": {name: args[name] for name in order}}

    @model_validator(mode="after")
    def _check(self) -> FunctionSpec:
        names = [self.entry, *self.args, *self.catch]
        bad = [n for n in names if not PY_NAME_RE.match(n)]
        if bad:
            raise ValueError(f"invalid Python names in checker.function: {bad}")
        bad = [c for c in [*self.required_constructs, *self.forbidden_constructs] if not CONSTRUCT_RE.match(c)]
        if bad:
            raise ValueError(f"invalid construct names: {bad}")
        return self


def with_arg_order(checker_config: Any, tables_schema: Any) -> Any:
    """checker_config read back from the DB, with `function.arg_order` restored when it is missing.

    Rows synced before arg_order existed come from JSONB, which re-sorts `function.args` (shortest key
    first), so `order_total(price, qty)` was called as `order_total(qty, price)`. `tables_schema` is
    stored as plain JSON (order kept) and every problem declares its tables in argument order, so the
    tables give the original order back.
    """
    if not isinstance(checker_config, dict):
        return checker_config
    fn = checker_config.get("function")
    if not isinstance(fn, dict) or fn.get("arg_order") or not isinstance(fn.get("args"), dict):
        return checker_config
    args = fn["args"]
    tables = [t for t in (tables_schema or {}) if t in args] if isinstance(tables_schema, dict) else []
    order = tables + [a for a in args if a not in tables]
    return {**checker_config, "function": {**fn, "arg_order": order}}


GIT_SETUP_TABLES = {"setup": {"step": "TEXT"}}
_GIT_REF = r"[A-Za-z0-9._/~^-]+"
GIT_CHECK_RE = re.compile(
    rf"^(?:head|branches|tags|status|stash|worktree"
    rf"|(?:log|files|parents|merged):{_GIT_REF}"
    rf"|(?:remote|upstream):[A-Za-z0-9._/-]+"
    rf"|file:[A-Za-z0-9._/-]+"
    rf"|config:[a-z]+\.[A-Za-z0-9.]+)$"
)


def git_check_column(check: str) -> str:
    """Column name of one git check: "log:main" -> "log_main", "file:README.md" -> "file_readme_md"."""
    name = re.sub(r"[^a-z0-9]+", "_", check.lower()).strip("_")
    return name if name[:1].isalpha() else f"c_{name}"


class GitSpec(_StrictModel):
    """`checker.git` of a git problem (grader/runners/git.py): the repository state compared after the
    learner script ran. Each check becomes one column of a one-row result table, in this order."""

    checks: Annotated[list[str], Field(min_length=1, max_length=20)]

    @model_validator(mode="after")
    def _check(self) -> GitSpec:
        bad = [c for c in self.checks if not GIT_CHECK_RE.match(c)]
        if bad:
            raise ValueError(f"invalid git checks: {bad}")
        columns = [git_check_column(c) for c in self.checks]
        if len(set(columns)) != len(columns):
            raise ValueError("git checks must be different (after naming them as columns)")
        return self


_PBI_COL_RE = re.compile(r"^'?[A-Za-z_][A-Za-z0-9_ ]*'?\[[^\]]+\]$")
_PBI_REL_RE = re.compile(r"^([a-z_][a-z0-9_]*)\.([a-z_][a-z0-9_]*)\s*->\s*([a-z_][a-z0-9_]*)\.([a-z_][a-z0-9_]*)$")


class PbiVisual(_StrictModel):
    """The table visual a DAX problem is graded on: `rows` (group-by columns, `table[column]`), slicer `filters`
    ({`table[column]`: [values]}) and `values` (names of the measures the learner must define). `total` adds the
    Total row of the visual."""

    rows: list[str] = Field(default_factory=list, max_length=4)
    values: Annotated[list[str], Field(min_length=1, max_length=6)]
    filters: dict[str, list[Any]] = Field(default_factory=dict)
    total: bool = False

    @model_validator(mode="after")
    def _check(self) -> PbiVisual:
        bad = [c for c in [*self.rows, *self.filters] if not _PBI_COL_RE.match(c)]
        if bad:
            raise ValueError(f"checker.pbi.visual columns must look like table[column]: {bad}")
        if len({v.casefold() for v in self.values}) != len(self.values):
            raise ValueError("checker.pbi.visual.values must be different measure names")
        return self


class PbiSpec(_StrictModel):
    """`checker.pbi` of a Power BI problem (decision 2026-12-16: practised on the web, no Power BI Desktop).

    mode "dax": the code defines measures / calculated columns (grader/dax.py); the result is the `visual`
    evaluated on the star schema made of the problem tables, `relationships` ("fact.col -> dim.col", one-to-many,
    single direction), the `inactive_relationships` (used through USERELATIONSHIP) and the marked `date_table`
    ("dim_date.date").
    mode "pq": the code is a list of Power Query steps (JSON, grader/powerquery.py) applied to the problem tables;
    the result is the table the last step returns.
    """

    mode: Literal["dax", "pq"]
    relationships: list[str] = Field(default_factory=list)
    inactive_relationships: list[str] = Field(default_factory=list)
    date_table: str | None = None
    visual: PbiVisual | None = None

    @model_validator(mode="after")
    def _check(self) -> PbiSpec:
        bad = [r for r in [*self.relationships, *self.inactive_relationships] if not _PBI_REL_RE.match(r)]
        if bad:
            raise ValueError(f"checker.pbi.relationships must look like 'fact.col -> dim.col': {bad}")
        if self.date_table is not None and not re.fullmatch(r"[a-z_][a-z0-9_]*\.[a-z_][a-z0-9_]*", self.date_table):
            raise ValueError("checker.pbi.date_table must look like 'dim_date.date'")
        if self.mode == "dax" and self.visual is None:
            raise ValueError("checker.pbi.visual is required in dax mode")
        if self.mode == "pq" and (self.visual or self.relationships or self.date_table):
            raise ValueError("pq mode uses no visual / relationships / date_table")
        return self

    def relationship_tuples(self, *, inactive: bool = False) -> list[tuple[str, str, str, str]]:
        out = []
        for r in self.inactive_relationships if inactive else self.relationships:
            m = _PBI_REL_RE.match(r)
            assert m
            out.append((m.group(1), m.group(2), m.group(3), m.group(4)))
        return out


class CheckerConfig(_StrictModel):
    order_matters: bool = False
    check_column_names: bool = True
    # PyYAML (YAML 1.1) reads `1e-6` as a string; pydantic's lax mode converts it to float.
    float_tolerance: Annotated[float, Field(ge=0.0, le=1.0)] = 1e-6
    null_equals_zero: bool = False
    required_functions: list[str] = Field(default_factory=list)  # excel only
    target_cells: list[str] = Field(default_factory=list)  # excel only
    function: FunctionSpec | None = None  # python only: grade a plain function instead of solve(df)
    git: GitSpec | None = None  # git only: repository state checked after the learner's commands
    pbi: PbiSpec | None = None  # pbi only: DAX visual or Power Query problem (grader/dax.py, grader/powerquery.py)


class TestSpec(_StrictModel):
    __test__ = False  # keep pytest from collecting this class

    id: str
    hidden: bool
    weight: Annotated[float, Field(gt=0)] = 1.0
    # Optional explicit focus of this test case (shown to learners as "Rule checked" / "Traps"):
    # `focus` = 1-based index of a "## Requirements" bullet, `traps` = wrong_solutions stems this test
    # must catch. Without them, grader.testcases picks a rule and spreads the traps automatically.
    focus: Annotated[int, Field(ge=1)] | None = None
    traps: list[str] = Field(default_factory=list)

    @field_validator("id")
    @classmethod
    def _check_id(cls, value: str) -> str:
        if not TEST_ID_RE.match(value):
            raise ValueError(f"invalid test id {value!r} (use [a-z0-9_])")
        return value


class TopicSpec(_StrictModel):
    """topic.yaml: one folder of problems shown together (problems/<topic>/<problem>/)."""

    slug: str
    title: Annotated[str, Field(min_length=1)]
    order: Annotated[int, Field(ge=0)]
    description: str = ""
    # Course the topic belongs to; every problem in the folder must have this type.
    # "foundations" (Data Foundations) is theory-only: lesson + quizzes, no problems.
    # "viz" (Data Visualization) and "ct" (Critical Thinking & Problem Solving) are theory-only like foundations.
    # "pyb" / "pyi" (Python for Beginner / Intermediate) hold python problems graded as functions
    # (checker.function); "kpi" (KPI Metrics) and "story" (Data Storytelling) hold sql problems, and their
    # topics may have no problem (lesson + quizzes only).
    # "stats" (Statistics) holds python problems (python-9TN, T = topic position) + lessons and quizzes.
    # "git" (Git for Data Analysts, decision 2026-12-01) holds git problems + lessons and quizzes.
    # "pbi" (Power BI Fundamentals, decision 2026-12-16) holds pbi problems + lessons and quizzes.
    # "pbii" (Intermediate Power BI, decision 2026-12-28) holds pbi problems + lessons and quizzes.
    # "ai" (AI for Data Analyst, decision 2026-12-24) holds sql problems + lessons and quizzes.
    course: Literal["sql", "sqli", "python", "excel", "foundations", "stats", "viz", "ct", "pyb", "pyi", "kpi", "story", "git", "pbi", "pbii", "ai", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"] = "sql"
    # Vietnamese UI (optional; the English text is shown when missing).
    title_vi: str | None = None
    description_vi: str | None = None

    @field_validator("slug")
    @classmethod
    def _check_slug(cls, value: str) -> str:
        if not TOPIC_SLUG_RE.match(value):
            raise ValueError(f"invalid topic slug {value!r} (use lowercase kebab-case)")
        return value


class ProblemSpec(_StrictModel):
    slug: str
    title: Annotated[str, Field(min_length=1)]
    title_vi: str | None = None  # Vietnamese title (statement.vi.md / editorial.vi.md hold the rest)
    type: ProblemType
    difficulty: Difficulty
    tags: list[str] = Field(default_factory=list)
    dialect: Literal["postgres"] | None = None
    timeout_s: Annotated[float, Field(gt=0, le=60)] = 5.0
    tables: TablesSchema
    checker: CheckerConfig = Field(default_factory=CheckerConfig)
    tests: Annotated[list[TestSpec], Field(min_length=1)]

    @field_validator("slug")
    @classmethod
    def _check_slug(cls, value: str) -> str:
        if not SLUG_RE.match(value):
            raise ValueError(f"invalid slug {value!r} (expected <type>-<NNN>-<kebab-slug>)")
        return value

    @field_validator("tables", mode="before")
    @classmethod
    def _check_tables(cls, value: object) -> object:
        if not isinstance(value, dict):
            raise ValueError("tables must be a mapping {table: {column: TYPE}}")
        return validate_tables_schema(value)

    @field_validator("tags")
    @classmethod
    def _check_tags(cls, value: list[str]) -> list[str]:
        if len(set(value)) != len(value):
            raise ValueError("duplicate tags")
        return value

    @model_validator(mode="after")
    def _check_consistency(self) -> ProblemSpec:
        if not self.slug.startswith(f"{self.type.value}-"):
            raise ValueError(f"slug {self.slug!r} must start with '{self.type.value}-'")
        if self.type is ProblemType.SQL and self.dialect != "postgres":
            raise ValueError("sql problems must declare `dialect: postgres`")

        ids = [t.id for t in self.tests]
        duplicates = sorted({i for i in ids if ids.count(i) > 1})
        if duplicates:
            raise ValueError(f"duplicate test ids: {duplicates}")
        if (self.type is ProblemType.PBI) != (self.checker.pbi is not None):
            raise ValueError("checker.pbi is required for pbi problems and only valid for them")
        if self.type is ProblemType.PBI:
            c, p = self.checker, self.checker.pbi
            assert p is not None
            if c.function is not None or c.git is not None or c.required_functions or c.target_cells:
                raise ValueError("pbi problems only use checker.pbi (no function / git / excel options)")
            names = {t.casefold() for t in self.tables}
            for many, many_col, one, one_col in [*p.relationship_tuples(), *p.relationship_tuples(inactive=True)]:
                for t, col in ((many, many_col), (one, one_col)):
                    if t not in names or col not in self.tables.get(t, {}):
                        raise ValueError(f"checker.pbi.relationships: {t}.{col} is not a declared column")
            if p.date_table:
                t, col = p.date_table.split(".")
                if col not in self.tables.get(t, {}):
                    raise ValueError(f"checker.pbi.date_table: {p.date_table} is not a declared column")
        # Public tests (decision 2026-11-18): 'visible' (Test 1) plus optional public samples whose
        # data, expected output and learner output are shown after a submit; at least one hidden test
        # (private data) stops answers hard-coded from the public expecteds. Public tests come first.
        if self.tests[0].id != VISIBLE_TEST_ID or self.tests[0].hidden:
            raise ValueError(f"the first test must be '{VISIBLE_TEST_ID}' with hidden: false")
        flags = [t.hidden for t in self.tests]
        if flags != sorted(flags):
            raise ValueError("public tests (hidden: false) must be listed before hidden tests")
        # Excel (decision 2026-11-18, revised): 3 public tests are enough, since one set of formulas is
        # recalculated on three datasets of the same layout and typed numbers cannot match all of them.
        # Git (decision 2026-12-01): hidden tests are optional; each test starts from its own repository.
        if self.type not in (ProblemType.EXCEL, ProblemType.GIT) and not any(flags):
            raise ValueError("at least one test must be hidden (it catches hard-coded answers)")
        if self.tests[0].id != VISIBLE_TEST_ID:
            raise ValueError(f"test '{VISIBLE_TEST_ID}' must be listed first (tests run in yaml order)")
        if self.type is not ProblemType.EXCEL and (self.checker.required_functions or self.checker.target_cells):
            raise ValueError("checker.required_functions / target_cells are only valid for excel")
        if self.checker.function is not None:
            if self.type is not ProblemType.PYTHON:
                raise ValueError("checker.function is only valid for python problems")
            missing = [a for a in self.checker.function.args if a not in self.tables]
            extra = [t for t in self.tables if t not in self.checker.function.args]
            if missing or extra:
                raise ValueError(
                    f"checker.function.args must name every table exactly once (missing tables: {missing}, "
                    f"tables without an argument: {extra})"
                )
        if (self.type is ProblemType.GIT) != (self.checker.git is not None):
            raise ValueError("checker.git is required for git problems and only valid for them")
        if self.type is ProblemType.GIT:
            if {t: dict(c) for t, c in self.tables.items()} != GIT_SETUP_TABLES:
                raise ValueError("git problems declare exactly `tables: {setup: {step: TEXT}}`")
            if not self.checker.order_matters:
                raise ValueError("git problems compare a one-row state table: set checker.order_matters: true")
        if self.type is ProblemType.EXCEL:
            if len(self.checker.target_cells) != 1:
                raise ValueError("excel problems declare exactly one checker.target_cells range, e.g. ['A1:B6']")
            bad = [f for f in self.checker.required_functions if not re.fullmatch(r"[A-Z][A-Z0-9.]*", f)]
            if bad:
                raise ValueError(f"checker.required_functions must be upper-case function names: {bad}")
        return self

    @property
    def visible_test(self) -> TestSpec:
        return self.tests[0]

    @property
    def public_tests(self) -> list[TestSpec]:
        """Tests whose data / expected / learner output may be shown (Test 1, 2, 3)."""
        return [t for t in self.tests if not t.hidden]

    def test(self, test_id: str) -> TestSpec:
        for t in self.tests:
            if t.id == test_id:
                return t
        raise KeyError(test_id)
