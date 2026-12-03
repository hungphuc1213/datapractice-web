# apps/api/app/schemas/insight.py
"""Query to insight: the learner answers a business question in words after solving a problem."""

from __future__ import annotations

import datetime as dt

from pydantic import BaseModel, Field


class InsightIn(BaseModel):
    body: str = Field(min_length=20, max_length=2000)


class InsightFeedback(BaseModel):
    accuracy: int = Field(ge=0, le=2)  # facts and numbers match the result
    relevance: int = Field(ge=0, le=2)  # answers the business question directly
    action: int = Field(ge=0, le=2)  # a clear implication or recommendation
    strengths: str
    improve: str
    model_answer: str


class MyInsight(BaseModel):
    body: str
    score: int | None  # 0-100, None when AI feedback is not configured
    feedback: InsightFeedback | None
    updated_at: dt.datetime
    graded_at: dt.datetime | None


class InsightOut(BaseModel):
    problem_slug: str
    question: str
    ai_enabled: bool
    unlocked: bool  # the learner has solved the problem
    rubric: list[str]
    mine: MyInsight | None
