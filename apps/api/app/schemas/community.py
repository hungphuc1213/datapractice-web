# apps/api/app/schemas/community.py
"""Rankings and Discuss board."""

from __future__ import annotations

import datetime as dt
from typing import Literal

from pydantic import BaseModel, Field

Period = Literal["week", "month", "all"]
Category = Literal["announcement", "bug", "idea", "problem"]


class RankingEntry(BaseModel):
    rank: int
    name: str
    points: int
    solved: int
    total_ms: int | None  # sum of solve times (tie-break after submits)
    submits: int = 0  # Submit runs in the period (tie-break on equal points: fewer ranks higher)
    revealed: int = 0  # solved after opening the official solution (reduced points, see the rules)
    last_solved_at: dt.datetime | None = None  # latest first-solve in the period (shown under the name)
    is_me: bool


class RankingsOut(BaseModel):
    period: Period
    since: dt.datetime | None  # start of the period in the learner's time zone (None = all time)
    total_learners: int  # active learners on the platform
    ranked_learners: int  # learners with points in this period
    points_rule: dict[str, int]  # difficulty -> points per solved problem
    entries: list[RankingEntry]  # top N, highest first
    me: RankingEntry | None  # the caller (also when outside the top N); None if no points yet


class Author(BaseModel):
    name: str
    is_admin: bool


class PostCreate(BaseModel):
    category: Category
    title: str = Field(min_length=3, max_length=200)
    body: str = Field(min_length=1, max_length=10_000)
    problem_slug: str | None = Field(default=None, max_length=200)


class CommentCreate(BaseModel):
    body: str = Field(min_length=1, max_length=5_000)


class PostListItem(BaseModel):
    id: int
    category: Category
    title: str
    excerpt: str  # "" when locked
    locked: bool = False  # problem thread: opens after the viewer solved the problem (spoilers)
    problem_slug: str | None
    author: Author
    created_at: dt.datetime
    comment_count: int
    last_activity_at: dt.datetime


class PostList(BaseModel):
    items: list[PostListItem]
    counts: dict[str, int]  # per category + "all"


class CommentOut(BaseModel):
    id: int
    body: str
    author: Author
    created_at: dt.datetime
    can_delete: bool


class LinkedProblem(BaseModel):
    slug: str
    topic_slug: str


class PostOut(BaseModel):
    id: int
    category: Category
    title: str
    body: str  # "" when locked
    locked: bool = False  # problem thread: body and comments hidden until the viewer solved the problem
    problem_slug: str | None  # as chosen by the author: a topic slug or a problem slug
    problem: LinkedProblem | None = None  # the published problem the post is about (None: a whole topic)
    author: Author
    created_at: dt.datetime
    can_delete: bool
    comments: list[CommentOut]
