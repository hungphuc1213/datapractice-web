# apps/api/app/schemas/community.py
"""Rankings and Discuss board."""

from __future__ import annotations

import datetime as dt
from typing import Literal

from pydantic import BaseModel, Field, field_validator

from app.media_ids import MEDIA_IDS

Period = Literal["week", "month", "all"]
Category = Literal["announcement", "bug", "idea", "problem"]
ReactionKind = Literal["like", "love", "care", "haha", "wow", "sad", "angry"]


class WithAttachment(BaseModel):
    """A sticker or GIF of the site's own collection ("sticker/thanks"); never a URL typed by a user."""

    attachment: str | None = Field(default=None, max_length=60)

    @field_validator("attachment")
    @classmethod
    def known(cls, value: str | None) -> str | None:
        if value is not None and value not in MEDIA_IDS:
            raise ValueError("Unknown sticker or GIF")
        return value


class ReactionIn(BaseModel):
    kind: ReactionKind | None  # None removes the reaction


class ReactionsOut(BaseModel):
    counts: dict[ReactionKind, int] = Field(default_factory=dict)
    total: int = 0
    mine: ReactionKind | None = None
    names: list[str] = Field(default_factory=list)  # public names, oldest first, capped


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


class PostCreate(WithAttachment):
    category: Category
    title: str = Field(min_length=3, max_length=200)
    body: str = Field(min_length=1, max_length=10_000)
    problem_slug: str | None = Field(default=None, max_length=200)


class CommentCreate(WithAttachment):
    body: str = Field(default="", max_length=5_000)  # may be empty with a sticker or GIF
    parent_id: int | None = None  # reply to this comment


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
    reactions: ReactionsOut = Field(default_factory=ReactionsOut)
    last_activity_at: dt.datetime


class PostList(BaseModel):
    items: list[PostListItem]
    counts: dict[str, int]  # per category + "all"


class CommentOut(BaseModel):
    id: int
    parent_id: int | None = None  # the first-level comment this reply belongs to
    body: str
    attachment: str | None = None
    reactions: ReactionsOut = Field(default_factory=ReactionsOut)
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
    attachment: str | None = None
    reactions: ReactionsOut = Field(default_factory=ReactionsOut)
    locked: bool = False  # problem thread: body and comments hidden until the viewer solved the problem
    problem_slug: str | None  # as chosen by the author: a topic slug or a problem slug
    problem: LinkedProblem | None = None  # the published problem the post is about (None: a whole topic)
    author: Author
    created_at: dt.datetime
    can_delete: bool
    comments: list[CommentOut]
