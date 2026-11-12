# apps/api/app/models.py
"""SQLAlchemy models. Mirror of alembic/versions/0001_initial_schema.py (architecture §5).

The worker writes submissions / results / progress with plain SQL (no FastAPI dependency); these
models are used by the API (reads, auth, bookmarks) and by Alembic autogenerate.
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any

from sqlalchemy import (
    ARRAY,
    BigInteger,
    Boolean,
    CheckConstraint,
    DateTime,
    Double,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

VERDICTS = "('AC', 'WA', 'RE', 'TLE', 'MLE', 'CE', 'SE')"


class Base(DeclarativeBase):
    pass


def _now() -> Any:
    return mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint("email", name="uq_users_email"),
        CheckConstraint("email = lower(email)", name="ck_users_email_lower"),
        CheckConstraint("role IN ('student', 'admin')", name="ck_users_role"),
    )

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    email: Mapped[str] = mapped_column(Text, nullable=False)
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    full_name: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    role: Mapped[str] = mapped_column(Text, nullable=False, server_default="student")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("true"))
    created_at: Mapped[dt.datetime] = _now()
    last_login_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))


class Topic(Base):
    __tablename__ = "topics"
    __table_args__ = (UniqueConstraint("slug", name="uq_topics_slug"), Index("ix_topics_ord", "ord"))

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    slug: Mapped[str] = mapped_column(Text, nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    ord: Mapped[int] = mapped_column(Integer, nullable=False)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("true"))
    synced_at: Mapped[dt.datetime] = _now()

    problems: Mapped[list[Problem]] = relationship(back_populates="topic")


class Problem(Base):
    __tablename__ = "problems"
    __table_args__ = (
        UniqueConstraint("slug", name="uq_problems_slug"),
        CheckConstraint("type IN ('sql', 'python', 'excel')", name="ck_problems_type"),
        CheckConstraint("difficulty IN ('easy', 'medium', 'hard')", name="ck_problems_difficulty"),
        CheckConstraint("timeout_s > 0", name="ck_problems_timeout"),
        Index("ix_problems_topic_slug", "topic_id", "slug"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    slug: Mapped[str] = mapped_column(Text, nullable=False)
    version: Mapped[str] = mapped_column(Text, nullable=False)
    topic_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("topics.id", name="fk_problems_topic"), nullable=False)
    type: Mapped[str] = mapped_column(Text, nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    difficulty: Mapped[str] = mapped_column(Text, nullable=False)
    tags: Mapped[list[str]] = mapped_column(ARRAY(Text), nullable=False, server_default="{}")
    statement_md: Mapped[str] = mapped_column(Text, nullable=False)
    starter: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    checker_config: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False)
    tables_schema: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False, server_default="{}")
    visible_data_key: Mapped[str] = mapped_column(Text, nullable=False)
    timeout_s: Mapped[int] = mapped_column(Integer, nullable=False)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("true"))
    synced_at: Mapped[dt.datetime] = _now()

    topic: Mapped[Topic] = relationship(back_populates="problems")


class ProblemTest(Base):
    """Test list incl. hidden tests. NEVER map to an API schema (architecture §8)."""

    __tablename__ = "problem_tests"
    __table_args__ = (
        UniqueConstraint("problem_id", "problem_version", "test_id", name="uq_problem_tests_version_test"),
        CheckConstraint("weight > 0", name="ck_problem_tests_weight"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="fk_problem_tests_problem", ondelete="CASCADE"), nullable=False
    )
    problem_version: Mapped[str] = mapped_column(Text, nullable=False)
    test_id: Mapped[str] = mapped_column(Text, nullable=False)
    hidden: Mapped[bool] = mapped_column(Boolean, nullable=False)
    weight: Mapped[int] = mapped_column(Integer, nullable=False)
    ord: Mapped[int] = mapped_column(Integer, nullable=False)
    data_key: Mapped[str] = mapped_column(Text, nullable=False)
    expected_key: Mapped[str] = mapped_column(Text, nullable=False)


class Submission(Base):
    __tablename__ = "submissions"
    __table_args__ = (
        CheckConstraint("mode IN ('run', 'submit')", name="ck_submissions_mode"),
        CheckConstraint("status IN ('queued', 'running', 'done', 'failed')", name="ck_submissions_status"),
        CheckConstraint(f"verdict IN {VERDICTS}", name="ck_submissions_verdict"),
        Index("ix_submissions_user_problem_created", "user_id", "problem_id", text("created_at DESC")),
    )

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_submissions_user", ondelete="CASCADE"), nullable=False
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="fk_submissions_problem"), nullable=False
    )
    problem_version: Mapped[str] = mapped_column(Text, nullable=False)
    mode: Mapped[str] = mapped_column(Text, nullable=False)
    code: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default="queued")
    verdict: Mapped[str | None] = mapped_column(Text)
    score: Mapped[float | None] = mapped_column(Double)
    runtime_ms: Mapped[int | None] = mapped_column(Integer)
    error: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[dt.datetime] = _now()
    started_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))


class SubmissionTestResult(Base):
    __tablename__ = "submission_test_results"
    __table_args__ = (
        UniqueConstraint("submission_id", "test_id", name="uq_submission_test_results"),
        CheckConstraint(f"verdict IN {VERDICTS}", name="ck_submission_test_results_verdict"),
        CheckConstraint("NOT hidden OR (output IS NULL AND error IS NULL)", name="ck_submission_test_results_hidden"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    submission_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("submissions.id", name="fk_submission_test_results_submission", ondelete="CASCADE"),
        nullable=False,
    )
    test_id: Mapped[str] = mapped_column(Text, nullable=False)
    hidden: Mapped[bool] = mapped_column(Boolean, nullable=False)
    verdict: Mapped[str] = mapped_column(Text, nullable=False)
    runtime_ms: Mapped[int | None] = mapped_column(Integer)
    output: Mapped[dict[str, Any] | None] = mapped_column(JSONB)
    error: Mapped[str | None] = mapped_column(Text)


class UserProblemProgress(Base):
    __tablename__ = "user_problem_progress"
    __table_args__ = (CheckConstraint("status IN ('attempted', 'solved')", name="ck_user_problem_progress_status"),)

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", name="fk_user_problem_progress_user", ondelete="CASCADE"),
        primary_key=True,
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="fk_user_problem_progress_problem"), primary_key=True
    )
    status: Mapped[str] = mapped_column(Text, nullable=False)
    best_score: Mapped[float] = mapped_column(Double, nullable=False, server_default=text("0"))
    attempts: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    first_solved_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    last_submission_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("submissions.id", name="fk_user_problem_progress_submission", ondelete="SET NULL"),
    )
    updated_at: Mapped[dt.datetime] = _now()


class Bookmark(Base):
    __tablename__ = "bookmarks"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_bookmarks_user", ondelete="CASCADE"), primary_key=True
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="fk_bookmarks_problem"), primary_key=True
    )
    created_at: Mapped[dt.datetime] = _now()
