# apps/api/app/schemas/tutor.py
"""AI tutor of a problem (decision 2026-12-01): hints only, never a complete solution."""

from __future__ import annotations

import datetime as dt
from typing import Literal

from pydantic import BaseModel, Field


class TutorMessage(BaseModel):
    role: Literal["user", "assistant"]
    body: str
    created_at: dt.datetime


class TutorOut(BaseModel):
    enabled: bool  # False when ANTHROPIC_API_KEY is not configured
    limit: int  # messages per day for this learner (Free / Premium)
    remaining: int
    messages: list[TutorMessage]  # this learner's conversation on this problem, oldest first


class TutorIn(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    code: str | None = Field(default=None, max_length=20000)  # the learner's current editor content


class TutorReply(BaseModel):
    reply: TutorMessage
    limit: int
    remaining: int
