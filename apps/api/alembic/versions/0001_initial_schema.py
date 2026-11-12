# apps/api/alembic/versions/0001_initial_schema.py
"""Initial schema (architecture §5): users, topics, problems, problem_tests, submissions,
submission_test_results, user_problem_progress, bookmarks.

Written as plain PostgreSQL DDL so it can be reviewed and run as-is. app/models.py mirrors it
(keep both in sync; later migrations can use `alembic revision --autogenerate` and be reviewed).

Revision ID: 0001
Revises:
Create Date: 2026-11-12
"""

from __future__ import annotations

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

UPGRADE_SQL = """
CREATE TABLE users (
    id              uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    email           text NOT NULL,
    password_hash   text NOT NULL,
    full_name       text NOT NULL DEFAULT '',
    role            text NOT NULL DEFAULT 'student',
    is_active       boolean NOT NULL DEFAULT true,
    created_at      timestamptz NOT NULL DEFAULT now(),
    last_login_at   timestamptz,
    CONSTRAINT uq_users_email UNIQUE (email),
    CONSTRAINT ck_users_email_lower CHECK (email = lower(email)),
    CONSTRAINT ck_users_role CHECK (role IN ('student', 'admin'))
);

CREATE TABLE topics (
    id              bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    slug            text NOT NULL,
    title           text NOT NULL,
    description     text NOT NULL DEFAULT '',
    ord             integer NOT NULL,
    is_published    boolean NOT NULL DEFAULT true,
    synced_at       timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT uq_topics_slug UNIQUE (slug)
);
CREATE INDEX ix_topics_ord ON topics (ord);

CREATE TABLE problems (
    id                bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    slug              text NOT NULL,
    version           text NOT NULL,
    topic_id          bigint NOT NULL,
    type              text NOT NULL,
    title             text NOT NULL,
    difficulty        text NOT NULL,
    tags              text[] NOT NULL DEFAULT '{}',
    statement_md      text NOT NULL,
    starter           text NOT NULL DEFAULT '',
    checker_config    jsonb NOT NULL,
    tables_schema     jsonb NOT NULL DEFAULT '{}',
    visible_data_key  text NOT NULL,
    timeout_s         integer NOT NULL,
    is_published      boolean NOT NULL DEFAULT true,
    synced_at         timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT uq_problems_slug UNIQUE (slug),
    CONSTRAINT fk_problems_topic FOREIGN KEY (topic_id) REFERENCES topics (id),
    CONSTRAINT ck_problems_type CHECK (type IN ('sql', 'python', 'excel')),
    CONSTRAINT ck_problems_difficulty CHECK (difficulty IN ('easy', 'medium', 'hard')),
    CONSTRAINT ck_problems_timeout CHECK (timeout_s > 0)
);
CREATE INDEX ix_problems_topic_slug ON problems (topic_id, slug);

-- Never mapped to an API schema (architecture §8).
CREATE TABLE problem_tests (
    id               bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    problem_id       bigint NOT NULL,
    problem_version  text NOT NULL,
    test_id          text NOT NULL,
    hidden           boolean NOT NULL,
    weight           integer NOT NULL,
    ord              integer NOT NULL,
    data_key         text NOT NULL,
    expected_key     text NOT NULL,
    CONSTRAINT uq_problem_tests_version_test UNIQUE (problem_id, problem_version, test_id),
    CONSTRAINT fk_problem_tests_problem FOREIGN KEY (problem_id) REFERENCES problems (id) ON DELETE CASCADE,
    CONSTRAINT ck_problem_tests_weight CHECK (weight > 0)
);

CREATE TABLE submissions (
    id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id          uuid NOT NULL,
    problem_id       bigint NOT NULL,
    problem_version  text NOT NULL,
    mode             text NOT NULL,
    code             text NOT NULL,
    status           text NOT NULL DEFAULT 'queued',
    verdict          text,
    score            double precision,
    runtime_ms       integer,
    error            text,
    created_at       timestamptz NOT NULL DEFAULT now(),
    started_at       timestamptz,
    finished_at      timestamptz,
    CONSTRAINT fk_submissions_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_submissions_problem FOREIGN KEY (problem_id) REFERENCES problems (id),
    CONSTRAINT ck_submissions_mode CHECK (mode IN ('run', 'submit')),
    CONSTRAINT ck_submissions_status CHECK (status IN ('queued', 'running', 'done', 'failed')),
    CONSTRAINT ck_submissions_verdict CHECK (verdict IN ('AC', 'WA', 'RE', 'TLE', 'MLE', 'CE', 'SE'))
);
CREATE INDEX ix_submissions_user_problem_created ON submissions (user_id, problem_id, created_at DESC);

CREATE TABLE submission_test_results (
    id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    submission_id  uuid NOT NULL,
    test_id        text NOT NULL,
    hidden         boolean NOT NULL,
    verdict        text NOT NULL,
    runtime_ms     integer,
    output         jsonb,
    error          text,
    CONSTRAINT uq_submission_test_results UNIQUE (submission_id, test_id),
    CONSTRAINT fk_submission_test_results_submission
        FOREIGN KEY (submission_id) REFERENCES submissions (id) ON DELETE CASCADE,
    CONSTRAINT ck_submission_test_results_verdict CHECK (verdict IN ('AC', 'WA', 'RE', 'TLE', 'MLE', 'CE', 'SE')),
    -- Hidden tests never store output or error text (architecture §8).
    CONSTRAINT ck_submission_test_results_hidden CHECK (NOT hidden OR (output IS NULL AND error IS NULL))
);

CREATE TABLE user_problem_progress (
    user_id             uuid NOT NULL,
    problem_id          bigint NOT NULL,
    status              text NOT NULL,
    best_score          double precision NOT NULL DEFAULT 0,
    attempts            integer NOT NULL DEFAULT 0,
    first_solved_at     timestamptz,
    last_submission_id  uuid,
    updated_at          timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_user_problem_progress PRIMARY KEY (user_id, problem_id),
    CONSTRAINT fk_user_problem_progress_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_user_problem_progress_problem FOREIGN KEY (problem_id) REFERENCES problems (id),
    CONSTRAINT fk_user_problem_progress_submission
        FOREIGN KEY (last_submission_id) REFERENCES submissions (id) ON DELETE SET NULL,
    CONSTRAINT ck_user_problem_progress_status CHECK (status IN ('attempted', 'solved'))
);

CREATE TABLE bookmarks (
    user_id     uuid NOT NULL,
    problem_id  bigint NOT NULL,
    created_at  timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_bookmarks PRIMARY KEY (user_id, problem_id),
    CONSTRAINT fk_bookmarks_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_bookmarks_problem FOREIGN KEY (problem_id) REFERENCES problems (id)
);
"""

DOWNGRADE_SQL = """
DROP TABLE IF EXISTS bookmarks;
DROP TABLE IF EXISTS user_problem_progress;
DROP TABLE IF EXISTS submission_test_results;
DROP TABLE IF EXISTS submissions;
DROP TABLE IF EXISTS problem_tests;
DROP TABLE IF EXISTS problems;
DROP TABLE IF EXISTS topics;
DROP TABLE IF EXISTS users;
"""


def _statements(script: str) -> list[str]:
    """Split into single statements: drivers that use prepared statements reject several at once.
    The DDL above has no ';' inside literals or comments, so splitting on ';' is safe."""
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
