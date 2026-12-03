# apps/api/app/schemas/account.py
"""Profile settings, password change, per-problem notes, editorials."""

from __future__ import annotations

import datetime as dt

from pydantic import BaseModel, Field


class ProfileUpdate(BaseModel):
    full_name: str = Field(min_length=1, max_length=120)
    display_name: str | None = Field(default=None, max_length=40)  # None = keep; "" = derive from full_name


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=256)
    new_password: str = Field(min_length=8, max_length=256)


class NoteIn(BaseModel):
    body: str = Field(max_length=20_000)  # empty = delete the note


class NoteOut(BaseModel):
    problem_slug: str
    body: str
    updated_at: dt.datetime | None


class NoteListItem(BaseModel):
    problem_slug: str
    problem_title: str
    topic_slug: str
    topic_title: str
    difficulty: str
    body: str
    updated_at: dt.datetime


class EditorialOut(BaseModel):
    """Learner-facing explanation written by the author (editorial.md). Not the grading solution file."""

    problem_slug: str
    editorial_md: str
