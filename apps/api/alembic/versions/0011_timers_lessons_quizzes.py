# apps/api/alembic/versions/0011_timers_lessons_quizzes.py
"""Solve timer per problem, theory lessons, quizzes and lesson comments.

- problem_timers: active time a learner spent on a problem page (visible tab only, added by heartbeats);
  frozen into solve_ms at the first Accepted submit. Ranking tie-break = sum of solve_ms.
- topics.lesson_md / lesson_md_vi: theory lesson of the topic (problems/<topic>/lesson.md, lesson.vi.md).
- quizzes: problems/<topic>/quizzes/*.yaml. `questions` holds the answer key: never returned as is,
  the API strips answers and grades attempts server-side.
- lesson_progress ("I have learned this"), quiz_attempts (best / last score), lesson_comments.

Revision ID: 0011
Revises: 0010
Create Date: 2026-11-17
"""

from __future__ import annotations

from alembic import op

revision = "0011"
down_revision = "0010"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
CREATE TABLE problem_timers (
    user_id uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    problem_id bigint NOT NULL REFERENCES problems (id),
    active_ms bigint NOT NULL DEFAULT 0 CHECK (active_ms >= 0),
    solve_ms bigint CHECK (solve_ms IS NULL OR solve_ms >= 0),
    solved_at timestamptz,
    updated_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (user_id, problem_id)
);
ALTER TABLE topics ADD COLUMN lesson_md text NOT NULL DEFAULT '';
ALTER TABLE topics ADD COLUMN lesson_md_vi text NOT NULL DEFAULT '';
CREATE TABLE quizzes (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    slug text NOT NULL UNIQUE,
    topic_id bigint NOT NULL REFERENCES topics (id),
    ord integer NOT NULL DEFAULT 0,
    title text NOT NULL,
    title_vi text NOT NULL DEFAULT '',
    questions jsonb NOT NULL,
    is_published boolean NOT NULL DEFAULT true,
    synced_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ix_quizzes_topic ON quizzes (topic_id, ord);
CREATE TABLE lesson_progress (
    user_id uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    topic_id bigint NOT NULL REFERENCES topics (id),
    learned_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (user_id, topic_id)
);
CREATE TABLE quiz_attempts (
    user_id uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    quiz_id bigint NOT NULL REFERENCES quizzes (id) ON DELETE CASCADE,
    best_score integer NOT NULL CHECK (best_score BETWEEN 0 AND 100),
    last_score integer NOT NULL CHECK (last_score BETWEEN 0 AND 100),
    attempts integer NOT NULL DEFAULT 1,
    updated_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (user_id, quiz_id)
);
CREATE TABLE lesson_comments (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    topic_id bigint NOT NULL REFERENCES topics (id),
    user_id uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    body text NOT NULL CHECK (char_length(body) BETWEEN 1 AND 5000),
    created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ix_lesson_comments_topic ON lesson_comments (topic_id, created_at)
"""

DOWNGRADE_SQL = """
DROP TABLE lesson_comments;
DROP TABLE quiz_attempts;
DROP TABLE lesson_progress;
DROP TABLE quizzes;
ALTER TABLE topics DROP COLUMN lesson_md_vi;
ALTER TABLE topics DROP COLUMN lesson_md;
DROP TABLE problem_timers
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
