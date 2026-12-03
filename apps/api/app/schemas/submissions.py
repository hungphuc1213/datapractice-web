# apps/api/app/schemas/submissions.py
"""Submission request/response. Hidden tests expose verdict + runtime + a data-free `reason`
(column names / direction only), never output or error text (architecture §6, §8).

Run only executes the query on the sample data: AC/WA are never returned for runs (verdict = None);
execution errors (CE/RE/TLE/MLE/SE) are still reported so learners can fix their query.
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Literal

from pydantic import BaseModel, Field

from app.schemas.catalog import TableData, TestCheck

Mode = Literal["run", "submit"]
Status = Literal["queued", "running", "done", "failed"]
VerdictStr = Literal["AC", "WA", "RE", "TLE", "MLE", "CE", "SE"]


class SubmissionCreate(BaseModel):
    problem_slug: str = Field(min_length=1, max_length=200)
    code: str = Field(min_length=1)
    mode: Mode


class SubmissionAccepted(BaseModel):
    id: uuid.UUID
    status: Status
    poll_after_ms: int


class TestReason(BaseModel):
    """Why one test passed / failed (grader.explain). The web renders `code` + `params` in EN/VI.

    code: ok | column_count | column_names | column_order | row_count | row_order | values | row_mix.
    params may hold column names (public, from the statement) and a direction; never test data.
    """

    code: str
    params: dict[str, Any] = {}


class TestResultOut(BaseModel):
    test_id: str
    hidden: bool
    verdict: VerdictStr | None  # None for Run: only Submit is graded
    runtime_ms: int | None
    output: TableData | None = None  # visible tests only
    error: str | None = None  # visible tests only
    reason: TestReason | None = None  # submit only; every test, hidden included (no data inside)
    number: int | None = None  # "Test case N" (yaml order)
    checks: list[TestCheck] = []  # what this test case checks: a rule + the traps it catches (no data)


class DiagnosisHint(BaseModel):
    code: str
    message: str  # English; the web renders `code` + `params` in the learner's language
    params: dict[str, str] = {}


class Diagnosis(BaseModel):
    """Why a submit is wrong, computed by the worker from the VISIBLE test only.

    kind: "mistake" (output equals a known wrong solution -> `mistake` is the author's note),
    "visible" (plain-language hints from output vs expected on the sample data),
    "hidden" (sample passes, a hidden dataset fails: generic checklist + common `pitfalls`).
    """

    kind: Literal["mistake", "visible", "hidden"]
    mistake: str | None = None
    hints: list[DiagnosisHint] = []
    pitfalls: list[str] = []


class SubmissionOut(BaseModel):
    id: uuid.UUID
    mode: Mode
    status: Status
    verdict: VerdictStr | None
    score: float | None
    runtime_ms: int | None
    error: str | None
    problem_slug: str
    problem_version: str
    code: str
    created_at: dt.datetime
    finished_at: dt.datetime | None
    tests: list[TestResultOut]
    poll_after_ms: int | None  # set while status is queued/running
    diagnosis: Diagnosis | None = None  # submit + wrong answer only


class SubmissionListItem(BaseModel):
    id: uuid.UUID
    mode: Mode
    status: Status
    verdict: VerdictStr | None
    score: float | None
    problem_slug: str
    problem_title: str
    difficulty: Literal["easy", "medium", "hard"]
    topic_slug: str
    topic_title: str
    runtime_ms: int | None
    created_at: dt.datetime
