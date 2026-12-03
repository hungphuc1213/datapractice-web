# apps/api/app/schemas/enrollments.py
from __future__ import annotations

import datetime as dt

from pydantic import BaseModel

from app.schemas.catalog import Course


class RecentEnrollment(BaseModel):
    course: Course
    name: str  # public name ("Thảo N." or the chosen display name), never the full name or email
    enrolled_at: dt.datetime


class EnrollmentsOut(BaseModel):
    counts: dict[str, int]  # course -> enrolled learners (every course key is present)
    mine: list[Course]  # courses the caller enrolled in (empty for guests)
    recent: list[RecentEnrollment]  # newest first; empty for guests


class EnrollOut(BaseModel):
    course: Course
    enrolled: bool
    count: int
