# apps/api/app/schemas/catalog.py
"""Catalog responses. WHITELIST ONLY: every field here is safe to show a learner.

Never add: data/expected keys, hidden test ids, checker_config as a whole, solution text
(architecture §8). tests/test_hidden_data.py fails if a forbidden name appears in the OpenAPI.
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Literal

from pydantic import BaseModel, Field

ProblemStatus = Literal["todo", "attempted", "solved"]
Access = Literal["free", "premium"]  # "free": any signed-in learner; "premium": Premium plan


Course = Literal["sql", "sqli", "python", "excel", "foundations", "stats", "viz", "ct", "pyb", "pyi", "kpi", "story", "git", "pbi", "pbii", "ai", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"]  # foundations: theory-only (lesson + quiz)


class TopicListItem(BaseModel):
    slug: str
    title: str  # in the requested language (Accept-Language / ?lang), English fallback
    description: str
    course: Course = "sql"
    problem_count: int
    solved_count: int
    access: Access = "premium"
    has_lesson: bool = False  # theory lesson available (decision 2026-11-17)
    lesson_learned: bool = False
    quiz_count: int = 0


class ProblemListItem(BaseModel):
    slug: str
    title: str
    type: Literal["sql", "python", "excel", "git", "pbi"]
    difficulty: Literal["easy", "medium", "hard"]
    topic_slug: str
    tags: list[str]
    status: ProblemStatus
    best_score: float | None
    bookmarked: bool
    access: Access = "premium"


class TopicDetail(BaseModel):
    slug: str
    title: str
    description: str
    course: Course = "sql"
    problems: list[ProblemListItem]


class TopicRef(BaseModel):
    slug: str
    title: str
    course: Course = "sql"


class FunctionPublic(BaseModel):
    """Public part of checker.function (python problems graded as a plain function)."""

    entry: str
    args: dict[str, str]  # argument name -> kind (records, list, scalar, mapping, keyed, rows, array, matrix)


class PbiVisualPublic(BaseModel):
    rows: list[str] = []
    values: list[str] = []
    filters: dict[str, list[Any]] = {}


class PbiPublic(BaseModel):
    """checker.pbi of a Power BI problem: what the learner must build (never the expected output)."""

    mode: Literal["dax", "pq"]
    relationships: list[str] = []
    date_table: str | None = None
    visual: PbiVisualPublic | None = None


class CheckerPublic(BaseModel):
    order_matters: bool
    check_column_names: bool
    function: FunctionPublic | None = None
    pbi: PbiPublic | None = None  # Power BI problems: DAX visual / Power Query mode


class TimerOut(BaseModel):
    """Solve timer of the signed-in learner on one problem: running total, frozen at the first AC."""

    active_ms: int
    solve_ms: int | None  # set once the problem was first Accepted (the timer stops)


class TimerBeat(BaseModel):
    elapsed_ms: int = Field(ge=0, le=600_000)  # visible time since the previous beat


class TestCheck(BaseModel):
    """rule: a requirement of the statement this test case focuses on; trap: a known mistake it catches."""

    kind: Literal["rule", "trap"]
    text: str  # markdown, in the learner's language


class TestCaseInfo(BaseModel):
    """One test case as learners see it (decision 2026-11-17): its number and what it checks.

    Built by grader.testcases from the statement + the author's wrong solutions. Never test data,
    never bucket keys: safe for hidden tests too.
    """

    number: int  # "Test case N" in yaml order (internal test ids are not exposed)
    hidden: bool
    checks: list[TestCheck] = []


class ProblemDetail(BaseModel):
    slug: str
    version: str
    title: str
    type: Literal["sql", "python", "excel", "git", "pbi"]
    difficulty: Literal["easy", "medium", "hard"]
    topic: TopicRef
    tags: list[str]
    statement_md: str
    starter: str
    tables_schema: dict[str, dict[str, str]]
    timeout_s: int
    checker_public: CheckerPublic
    status: ProblemStatus
    best_score: float | None
    bookmarked: bool
    # Official solution opened before solving: the problem is now worth fewer ranking points.
    solution_revealed: bool = False
    prev_slug: str | None
    next_slug: str | None
    # The learner's latest Accepted submit (code they wrote themselves), shown when they come back.
    accepted_code: str | None = None
    accepted_at: dt.datetime | None = None
    test_cases: list[TestCaseInfo] = []
    timer: TimerOut | None = None


class TableData(BaseModel):
    columns: list[str]
    rows: list[list[str | None]]
    truncated: bool


class SampleTest(BaseModel):
    """A public test after Test 1 (decision 2026-11-18): its input tables + expected output."""

    number: int  # "Test case N"
    tables: dict[str, TableData]
    expected: TableData


class VisibleData(BaseModel):
    """Input tables + expected output of the PUBLIC tests (Test 1 + samples). Never a hidden test."""

    tables: dict[str, TableData]
    expected: TableData
    samples: list[SampleTest] = []


class BookmarkOut(BaseModel):
    bookmarked: bool
