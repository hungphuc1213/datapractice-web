# apps/api/app/schemas/learning.py
"""Theory lessons, quizzes and lesson comments (decision 2026-11-17).

Quiz questions are returned WITHOUT the answer key; attempts are graded server-side and only then
the right answers + explanations are returned.
"""

from __future__ import annotations

import datetime as dt

from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.catalog import Course
from app.schemas.community import CommentOut


class QuizSummary(BaseModel):
    slug: str
    title: str
    question_count: int
    best_score: int | None  # None = never attempted
    attempts: int


class LessonOut(BaseModel):
    topic_slug: str
    topic_title: str
    course: Course
    # "full": the whole lesson. "locked": Premium topic opened by a guest / Free learner (audit A1 + owner decision
    # 2026-12-03): lesson_md is "", comments are empty and the quizzes answer 403 premium_required.
    access: Literal["full", "locked"] = "full"
    lesson_md: str  # "" = this topic has no lesson yet
    learned: bool
    learned_at: dt.datetime | None
    quizzes: list[QuizSummary]
    comments: list[CommentOut]


class LearnedOut(BaseModel):
    learned: bool


class QuizQuestionOut(BaseModel):
    kind: Literal["choice", "order"] = "choice"
    prompt: str
    image: str = ""  # picture of the question (site path)
    image_alt: str = ""
    # choice: the options, shuffled per learner (audit A3); order: the items, shuffled (code: without indentation).
    # Answers are sent back as indexes into this shown list.
    options: list[str]
    code: bool = False  # order + code: Parsons problem, the learner also sets each line's indentation


class QuizOut(BaseModel):
    slug: str
    title: str
    topic_slug: str
    topic_title: str
    course: Course
    questions: list[QuizQuestionOut]
    best_score: int | None
    attempts: int


class OrderAnswer(BaseModel):
    """Answer to an order question: shown positions (indexes into `options`) in the learner's sequence."""

    order: list[int] = Field(max_length=12)
    indents: list[int] | None = Field(default=None, max_length=12)  # code questions: level per line


Answer = int | OrderAnswer


class QuizAttemptIn(BaseModel):
    # choice: option index; order: OrderAnswer; None = skipped
    answers: list[Answer | None] = Field(max_length=20)


class QuizQuestionResult(BaseModel):
    correct: bool
    chosen: Answer | None
    # choice: shown option index; order: shown positions in the right sequence.
    # None = the learner skipped this question: its answer and explanation stay hidden (audit A3).
    answer: int | list[int] | None
    answer_indents: list[int] | None = None  # order + code: right indentation level per line
    explanation: str


class QuizAttemptOut(BaseModel):
    score: int  # 0-100, rounded down
    correct_count: int
    total: int
    best_score: int
    attempts: int
    results: list[QuizQuestionResult]
