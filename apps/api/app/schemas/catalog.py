# apps/api/app/schemas/catalog.py
"""Catalog responses. WHITELIST ONLY: every field here is safe to show a learner.

Never add: data/expected keys, hidden test ids, checker_config as a whole, solution text
(architecture §8). tests/test_hidden_data.py fails if a forbidden name appears in the OpenAPI.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel

ProblemStatus = Literal["todo", "attempted", "solved"]


class TopicListItem(BaseModel):
    slug: str
    title: str
    description: str
    problem_count: int
    solved_count: int


class ProblemListItem(BaseModel):
    slug: str
    title: str
    type: Literal["sql", "python", "excel"]
    difficulty: Literal["easy", "medium", "hard"]
    topic_slug: str
    tags: list[str]
    status: ProblemStatus
    best_score: float | None
    bookmarked: bool


class TopicDetail(BaseModel):
    slug: str
    title: str
    description: str
    problems: list[ProblemListItem]


class TopicRef(BaseModel):
    slug: str
    title: str


class CheckerPublic(BaseModel):
    order_matters: bool
    check_column_names: bool


class ProblemDetail(BaseModel):
    slug: str
    version: str
    title: str
    type: Literal["sql", "python", "excel"]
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
    prev_slug: str | None
    next_slug: str | None


class TableData(BaseModel):
    columns: list[str]
    rows: list[list[str | None]]
    truncated: bool


class VisibleData(BaseModel):
    """Sample input tables + expected output of the VISIBLE test only."""

    tables: dict[str, TableData]
    expected: TableData


class BookmarkOut(BaseModel):
    bookmarked: bool
