# packages/grader/grader/spec.py
"""Pydantic models for topic.yaml and problem.yaml (architecture §3).

Only checks that need nothing but the yaml content live here. Checks that need the problem
directory (slug == folder name, data dirs exist, files present) live in `grader.loader`.
"""

from __future__ import annotations

import re
from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

VISIBLE_TEST_ID = "visible"

IDENTIFIER_RE = re.compile(r"^[a-z_][a-z0-9_]*$")
SLUG_RE = re.compile(r"^(sql|python|excel)-\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*$")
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


def validate_tables_schema(tables: TablesSchema) -> TablesSchema:
    """Validate `{table: {column: TYPE}}` and return it with canonical type names.

    Shared by ProblemSpec and the sandbox CLI (which reads /job/tables.json).
    """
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


class Difficulty(StrEnum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class _StrictModel(BaseModel):
    # extra="forbid" so typos in problem.yaml (e.g. `order_matter`) fail validation loudly.
    model_config = ConfigDict(extra="forbid", frozen=True)


class CheckerConfig(_StrictModel):
    order_matters: bool = False
    check_column_names: bool = True
    # PyYAML (YAML 1.1) reads `1e-6` as a string; pydantic's lax mode converts it to float.
    float_tolerance: Annotated[float, Field(ge=0.0, le=1.0)] = 1e-6
    null_equals_zero: bool = False
    required_functions: list[str] = Field(default_factory=list)  # excel only
    target_cells: list[str] = Field(default_factory=list)  # excel only


class TestSpec(_StrictModel):
    __test__ = False  # keep pytest from collecting this class

    id: str
    hidden: bool
    weight: Annotated[float, Field(gt=0)] = 1.0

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

    @field_validator("slug")
    @classmethod
    def _check_slug(cls, value: str) -> str:
        if not TOPIC_SLUG_RE.match(value):
            raise ValueError(f"invalid topic slug {value!r} (use lowercase kebab-case)")
        return value


class ProblemSpec(_StrictModel):
    slug: str
    title: Annotated[str, Field(min_length=1)]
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
        public = [t for t in self.tests if not t.hidden]
        if len(public) != 1 or public[0].id != VISIBLE_TEST_ID:
            raise ValueError(f"exactly one test must have hidden: false and it must be id '{VISIBLE_TEST_ID}'")
        if self.tests[0].id != VISIBLE_TEST_ID:
            raise ValueError(f"test '{VISIBLE_TEST_ID}' must be listed first (tests run in yaml order)")
        if self.type is not ProblemType.EXCEL and (self.checker.required_functions or self.checker.target_cells):
            raise ValueError("checker.required_functions / target_cells are only valid for excel")
        return self

    @property
    def visible_test(self) -> TestSpec:
        return self.tests[0]

    def test(self, test_id: str) -> TestSpec:
        for t in self.tests:
            if t.id == test_id:
                return t
        raise KeyError(test_id)
