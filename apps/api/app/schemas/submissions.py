# apps/api/app/schemas/submissions.py
"""Submission request/response. Hidden tests expose ONLY verdict + runtime (architecture §6, §8)."""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.catalog import TableData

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


class TestResultOut(BaseModel):
    test_id: str
    hidden: bool
    verdict: VerdictStr
    runtime_ms: int | None
    output: TableData | None = None  # visible tests only
    error: str | None = None  # visible tests only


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


class SubmissionListItem(BaseModel):
    id: uuid.UUID
    mode: Mode
    status: Status
    verdict: VerdictStr | None
    score: float | None
    problem_slug: str
    created_at: dt.datetime
