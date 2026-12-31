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
    LargeBinary,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import JSON, JSONB, UUID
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
        CheckConstraint("plan IN ('free', 'premium')", name="ck_users_plan"),
        CheckConstraint(
            "cover_template IN ('mountains', 'waves', 'aurora', 'grid', 'sunset', 'confetti')", name="ck_users_cover_template"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
    email: Mapped[str] = mapped_column(Text, nullable=False)
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    full_name: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    # Public name shown to other learners (migration 0022); "" = derived from full_name (services/names.py).
    display_name: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    name_confirmed_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))  # NULL = ask at sign-in
    # Consent to personal data processing (migration 0035): when, and which version of the notice was accepted.
    privacy_consent_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    privacy_consent_version: Mapped[str | None] = mapped_column(Text)
    role: Mapped[str] = mapped_column(Text, nullable=False, server_default="student")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("true"))
    created_at: Mapped[dt.datetime] = _now()
    last_login_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    plan: Mapped[str] = mapped_column(Text, nullable=False, server_default="free")
    premium_until: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))  # NULL + premium = no expiry
    # Session tokens issued before this moment are rejected (password reset / change signs out other devices).
    password_changed_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    # Profile photo version (migration 0025); NULL = no photo. The bytes live in user_avatars.
    avatar_updated_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    # Profile cover (migration 0026): drawn template name, and the uploaded image version (NULL = template shown).
    cover_template: Mapped[str] = mapped_column(Text, nullable=False, server_default="mountains")
    cover_updated_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))


class UserCover(Base):
    """Uploaded profile cover, one row per user (migration 0026). Re-encoded 3:1 image, ≤ 1.5 MB."""

    __tablename__ = "user_covers"
    __table_args__ = (CheckConstraint("mime IN ('image/jpeg', 'image/png', 'image/webp')", name="user_covers_mime_check"),)

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    mime: Mapped[str] = mapped_column(Text, nullable=False)
    image: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    updated_at: Mapped[dt.datetime] = _now()


class UserAvatar(Base):
    """Profile photo bytes, one row per user (migration 0025). Re-encoded square image, ≤ 512 KB."""

    __tablename__ = "user_avatars"
    __table_args__ = (CheckConstraint("mime IN ('image/jpeg', 'image/png', 'image/webp')", name="user_avatars_mime_check"),)

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    mime: Mapped[str] = mapped_column(Text, nullable=False)
    image: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    updated_at: Mapped[dt.datetime] = _now()


class Topic(Base):
    __tablename__ = "topics"
    __table_args__ = (
        UniqueConstraint("slug", name="uq_topics_slug"),
        Index("ix_topics_ord", "ord"),
        Index("ix_topics_course_ord", "course", "ord"),
        CheckConstraint("course IN ('sql', 'sqli', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi', 'pbii', 'ai', 'ecom', 'bank', 'scm', 'mkt', 'hr', 'mfg', 'saas', 'health')", name="ck_topics_course"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    slug: Mapped[str] = mapped_column(Text, nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    ord: Mapped[int] = mapped_column(Integer, nullable=False)
    course: Mapped[str] = mapped_column(Text, nullable=False, server_default="sql")
    title_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")  # "" = show English
    description_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    # Theory lesson (problems/<topic>/lesson.md, lesson.vi.md); "" = no lesson / no translation
    lesson_md: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    lesson_md_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("true"))
    synced_at: Mapped[dt.datetime] = _now()

    problems: Mapped[list[Problem]] = relationship(back_populates="topic")


class Problem(Base):
    __tablename__ = "problems"
    __table_args__ = (
        UniqueConstraint("slug", name="uq_problems_slug"),
        CheckConstraint("type IN ('sql', 'python', 'excel', 'git', 'pbi')", name="ck_problems_type"),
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
    editorial_md: Mapped[str] = mapped_column(Text, nullable=False, server_default="")  # learner-facing explanation
    insight_question: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    # Vietnamese versions ("" = show English)
    title_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    statement_md_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    editorial_md_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    insight_question_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    # What each test checks (bug notes of the wrong solutions it catches): no data, safe for hidden tests
    tests_info: Mapped[list[Any]] = mapped_column(JSONB, nullable=False, server_default=text("'[]'::jsonb"))
    starter: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    checker_config: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False)
    # json (not jsonb): keeps the column order of each table (migration 0002)
    tables_schema: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False, server_default="{}")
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

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )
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
    diagnosis: Mapped[dict[str, Any] | None] = mapped_column(JSONB)  # WA explanation (visible test only)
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
    # grader.explain {code, params}: why the test passed / failed, without any test data (hidden too)
    reason: Mapped[dict[str, Any] | None] = mapped_column(JSONB)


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


class ProblemTimer(Base):
    """Active time on a problem page (visible tab, heartbeats); frozen into solve_ms at the first AC."""

    __tablename__ = "problem_timers"
    __table_args__ = (
        CheckConstraint("active_ms >= 0", name="problem_timers_active_ms_check"),
        CheckConstraint("solve_ms IS NULL OR solve_ms >= 0", name="problem_timers_solve_ms_check"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="problem_timers_user_id_fkey", ondelete="CASCADE"), primary_key=True
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="problem_timers_problem_id_fkey"), primary_key=True
    )
    active_ms: Mapped[int] = mapped_column(BigInteger, nullable=False, server_default=text("0"))
    solve_ms: Mapped[int | None] = mapped_column(BigInteger)
    solved_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    updated_at: Mapped[dt.datetime] = _now()


class CourseEnrollment(Base):
    """A learner enrolled in a course (Enroll button); counts and "X just enrolled" notices (migration 0016)."""

    __tablename__ = "course_enrollments"
    __table_args__ = (
        CheckConstraint(
            "course IN ('sql', 'sqli', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi', 'pbii', 'ai', 'ecom', 'bank', 'scm', 'mkt', 'hr', 'mfg', 'saas', 'health')",
            name="ck_course_enrollments_course",
        ),
        Index("ix_course_enrollments_recent", "course", "enrolled_at"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="course_enrollments_user_id_fkey", ondelete="CASCADE"), primary_key=True
    )
    course: Mapped[str] = mapped_column(Text, primary_key=True)
    enrolled_at: Mapped[dt.datetime] = _now()


class SolutionReveal(Base):
    """Official solution opened before the problem was solved: the problem is worth fewer ranking points (0016)."""

    __tablename__ = "solution_reveals"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="solution_reveals_user_id_fkey", ondelete="CASCADE"), primary_key=True
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="solution_reveals_problem_id_fkey", ondelete="CASCADE"), primary_key=True
    )
    revealed_at: Mapped[dt.datetime] = _now()


class Quiz(Base):
    """problems/<topic>/quizzes/<slug>.yaml. `questions` holds the answer key: never returned as is."""

    __tablename__ = "quizzes"
    __table_args__ = (
        UniqueConstraint("slug", name="quizzes_slug_key"),
        Index("ix_quizzes_topic", "topic_id", "ord"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    slug: Mapped[str] = mapped_column(Text, nullable=False)
    topic_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("topics.id", name="quizzes_topic_id_fkey"), nullable=False)
    ord: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))
    title: Mapped[str] = mapped_column(Text, nullable=False)
    title_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    questions: Mapped[list[Any]] = mapped_column(JSONB, nullable=False)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("true"))
    synced_at: Mapped[dt.datetime] = _now()


class LessonProgress(Base):
    __tablename__ = "lesson_progress"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="lesson_progress_user_id_fkey", ondelete="CASCADE"), primary_key=True
    )
    topic_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("topics.id", name="lesson_progress_topic_id_fkey"), primary_key=True
    )
    learned_at: Mapped[dt.datetime] = _now()


class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"
    __table_args__ = (
        CheckConstraint("best_score BETWEEN 0 AND 100", name="quiz_attempts_best_score_check"),
        CheckConstraint("last_score BETWEEN 0 AND 100", name="quiz_attempts_last_score_check"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="quiz_attempts_user_id_fkey", ondelete="CASCADE"), primary_key=True
    )
    quiz_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("quizzes.id", name="quiz_attempts_quiz_id_fkey", ondelete="CASCADE"), primary_key=True
    )
    best_score: Mapped[int] = mapped_column(Integer, nullable=False)
    last_score: Mapped[int] = mapped_column(Integer, nullable=False)
    attempts: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("1"))
    updated_at: Mapped[dt.datetime] = _now()


class LessonComment(Base):
    __tablename__ = "lesson_comments"
    __table_args__ = (
        CheckConstraint(
            "char_length(body) <= 5000 AND (char_length(body) >= 1 OR attachment IS NOT NULL)",
            name="lesson_comments_body_check",
        ),
        Index("ix_lesson_comments_topic", "topic_id", "created_at"),
        Index("ix_lesson_comments_parent", "parent_id"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    topic_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("topics.id", name="lesson_comments_topic_id_fkey"), nullable=False
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="lesson_comments_user_id_fkey", ondelete="CASCADE"), nullable=False
    )
    parent_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("lesson_comments.id", name="fk_lesson_comments_parent", ondelete="CASCADE")
    )
    body: Mapped[str] = mapped_column(Text, nullable=False)  # "" only with an attachment
    attachment: Mapped[str | None] = mapped_column(Text)  # "sticker/<id>" | "gif/<id>" (app.media_ids)
    created_at: Mapped[dt.datetime] = _now()


class DiscussPost(Base):
    __tablename__ = "discuss_posts"
    __table_args__ = (
        CheckConstraint("category IN ('announcement', 'bug', 'idea', 'problem')", name="ck_discuss_posts_category"),
        CheckConstraint("char_length(title) BETWEEN 1 AND 200", name="ck_discuss_posts_title"),
        CheckConstraint("char_length(body) BETWEEN 1 AND 10000", name="ck_discuss_posts_body"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_discuss_posts_user", ondelete="CASCADE"), nullable=False
    )
    category: Mapped[str] = mapped_column(Text, nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    attachment: Mapped[str | None] = mapped_column(Text)
    problem_slug: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[dt.datetime] = _now()
    updated_at: Mapped[dt.datetime] = _now()


class DiscussComment(Base):
    __tablename__ = "discuss_comments"
    __table_args__ = (
        CheckConstraint(
            "char_length(body) <= 5000 AND (char_length(body) >= 1 OR attachment IS NOT NULL)",
            name="ck_discuss_comments_body",
        ),
        Index("ix_discuss_comments_parent", "parent_id"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    post_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("discuss_posts.id", name="fk_discuss_comments_post", ondelete="CASCADE"), nullable=False
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_discuss_comments_user", ondelete="CASCADE"), nullable=False
    )
    parent_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("discuss_comments.id", name="fk_discuss_comments_parent", ondelete="CASCADE")
    )
    body: Mapped[str] = mapped_column(Text, nullable=False)  # "" only with an attachment
    attachment: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[dt.datetime] = _now()


class Reaction(Base):
    """One emoji per person on a post, a comment or a lesson comment (exactly one target column is set)."""

    __tablename__ = "reactions"
    __table_args__ = (
        CheckConstraint("kind IN ('like', 'love', 'care', 'haha', 'wow', 'sad', 'angry')", name="ck_reactions_kind"),
        CheckConstraint("num_nonnulls(post_id, comment_id, lesson_comment_id) = 1", name="ck_reactions_target"),
        UniqueConstraint("post_id", "user_id", name="uq_reactions_post"),
        UniqueConstraint("comment_id", "user_id", name="uq_reactions_comment"),
        UniqueConstraint("lesson_comment_id", "user_id", name="uq_reactions_lesson_comment"),
        Index("ix_reactions_user", "user_id"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_reactions_user", ondelete="CASCADE"), nullable=False
    )
    kind: Mapped[str] = mapped_column(Text, nullable=False)
    post_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("discuss_posts.id", name="fk_reactions_post", ondelete="CASCADE")
    )
    comment_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("discuss_comments.id", name="fk_reactions_comment", ondelete="CASCADE")
    )
    lesson_comment_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("lesson_comments.id", name="fk_reactions_lesson_comment", ondelete="CASCADE")
    )
    created_at: Mapped[dt.datetime] = _now()


class Notification(Base):
    __tablename__ = "notifications"
    __table_args__ = (
        CheckConstraint("kind IN ('announcement', 'reply', 'system')", name="ck_notifications_kind"),
        Index("ix_notifications_user_created", "user_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_notifications_user", ondelete="CASCADE"), nullable=False
    )
    kind: Mapped[str] = mapped_column(Text, nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    link: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[dt.datetime] = _now()
    read_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))


class UserNote(Base):
    __tablename__ = "user_notes"
    __table_args__ = (
        CheckConstraint("char_length(body) BETWEEN 1 AND 20000", name="ck_user_notes_body"),
        Index("ix_user_notes_user_updated", "user_id", "updated_at"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_user_notes_user", ondelete="CASCADE"), primary_key=True
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="fk_user_notes_problem"), primary_key=True
    )
    body: Mapped[str] = mapped_column(Text, nullable=False)
    updated_at: Mapped[dt.datetime] = _now()


class ProblemMistake(Base):
    """Known wrong solution of a problem version (worker-only: never mapped to an API schema)."""

    __tablename__ = "problem_mistakes"

    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="fk_problem_mistakes_problem"), primary_key=True
    )
    problem_version: Mapped[str] = mapped_column(Text, primary_key=True)
    name: Mapped[str] = mapped_column(Text, primary_key=True)
    bug: Mapped[str] = mapped_column(Text, nullable=False)
    bug_vi: Mapped[str] = mapped_column(Text, nullable=False, server_default="")
    output_key: Mapped[str] = mapped_column(Text, nullable=False)


class UserInsight(Base):
    __tablename__ = "user_insights"
    __table_args__ = (
        CheckConstraint("char_length(body) BETWEEN 1 AND 2000", name="ck_user_insights_body"),
        CheckConstraint("score IS NULL OR score BETWEEN 0 AND 100", name="ck_user_insights_score"),
        Index("ix_user_insights_user_graded", "user_id", "graded_at"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_user_insights_user", ondelete="CASCADE"), primary_key=True
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", name="fk_user_insights_problem"), primary_key=True
    )
    body: Mapped[str] = mapped_column(Text, nullable=False)
    score: Mapped[int | None] = mapped_column(Integer)
    feedback: Mapped[dict[str, Any] | None] = mapped_column(JSONB)
    graded_count: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    graded_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    updated_at: Mapped[dt.datetime] = _now()


class PasswordResetToken(Base):
    """One emailed reset link. Only the SHA-256 of the token is stored (migration 0007)."""

    __tablename__ = "password_reset_tokens"
    __table_args__ = (
        UniqueConstraint("token_hash", name="uq_password_reset_tokens_hash"),
        Index("ix_password_reset_tokens_user_created", "user_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", name="fk_password_reset_tokens_user", ondelete="CASCADE"), nullable=False
    )
    token_hash: Mapped[str] = mapped_column(Text, nullable=False)
    expires_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    used_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[dt.datetime] = _now()


class AiTutorMessage(Base):
    """One message of a learner's AI tutor conversation on a problem (migration 0018). Quota = role 'user' rows."""

    __tablename__ = "ai_tutor_messages"
    __table_args__ = (
        CheckConstraint("role IN ('user', 'assistant')", name="ck_ai_tutor_messages_role"),
        CheckConstraint("char_length(body) BETWEEN 1 AND 8000", name="ck_ai_tutor_messages_body"),
        Index("ix_ai_tutor_messages_thread", "user_id", "problem_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    problem_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("problems.id", ondelete="CASCADE"), nullable=False)
    role: Mapped[str] = mapped_column(Text, nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[dt.datetime] = _now()


class PaymentOrder(Base):
    """Premium bought by bank transfer (migration 0019). Confirmed by an admin once the money arrives."""

    __tablename__ = "payment_orders"
    __table_args__ = (
        UniqueConstraint("code", name="uq_payment_orders_code"),
        CheckConstraint("audience IN ('individual', 'student')", name="ck_payment_orders_audience"),
        CheckConstraint("months IN (1, 3, 6, 12)", name="ck_payment_orders_months"),
        CheckConstraint("amount > 0", name="ck_payment_orders_amount"),
        CheckConstraint(
            "status IN ('pending', 'transferred', 'paid', 'rejected', 'cancelled')", name="ck_payment_orders_status"
        ),
        Index("ix_payment_orders_user_created", "user_id", "created_at"),
        Index("ix_payment_orders_status_created", "status", "created_at"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    code: Mapped[str] = mapped_column(Text, nullable=False)  # transfer memo, e.g. LYD7K2QXM
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    audience: Mapped[str] = mapped_column(Text, nullable=False)
    months: Mapped[int] = mapped_column(Integer, nullable=False)
    amount: Mapped[int] = mapped_column(Integer, nullable=False)  # VND
    bank_code: Mapped[str] = mapped_column(Text, nullable=False)
    student_proof: Mapped[str | None] = mapped_column(Text)  # school email / student ID (student plan)
    # Registration form filled in before paying (migration 0020; NULL on older orders).
    buyer_name: Mapped[str | None] = mapped_column(Text)
    buyer_email: Mapped[str | None] = mapped_column(Text)
    buyer_phone: Mapped[str | None] = mapped_column(Text)
    buyer_occupation: Mapped[str | None] = mapped_column(Text)
    buyer_goal: Mapped[str | None] = mapped_column(Text)  # "goal when joining the program" (migration 0021)
    status: Mapped[str] = mapped_column(Text, nullable=False, server_default="pending")
    note: Mapped[str | None] = mapped_column(Text)  # admin note (reason when rejected)
    created_at: Mapped[dt.datetime] = _now()
    expires_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    transferred_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    decided_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))
    decided_by: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL")
    )


class StudentEmailOtp(Base):
    """6-digit code sent to a school email to unlock the Student price (migration 0021). Stored hashed."""

    __tablename__ = "student_email_otps"
    __table_args__ = (Index("ix_student_email_otps_user_created", "user_id", "created_at"),)

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    email: Mapped[str] = mapped_column(Text, nullable=False)  # lower-case
    code_hash: Mapped[str] = mapped_column(Text, nullable=False)
    attempts: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    created_at: Mapped[dt.datetime] = _now()
    expires_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    verified_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))



class Certificate(Base):
    """Issued course certificate, checkable by anyone at /verify/<id> (migrations 0023, 0024: courses only)."""

    __tablename__ = "certificates"
    __table_args__ = (
        UniqueConstraint("user_id", "kind", "ref", name="uq_certificates_user_ref"),
        CheckConstraint("kind = 'course'", name="certificates_kind_check"),
    )

    id: Mapped[str] = mapped_column(Text, primary_key=True)  # e.g. LY-7K3M9QX2
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    kind: Mapped[str] = mapped_column(Text, nullable=False)  # always "course" (topic certificates withdrawn)
    ref: Mapped[str] = mapped_column(Text, nullable=False)  # course key
    title: Mapped[str] = mapped_column(Text, nullable=False)
    issued_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_at: Mapped[dt.datetime] = _now()
