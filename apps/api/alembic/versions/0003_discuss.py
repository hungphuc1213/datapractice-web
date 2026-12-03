# apps/api/alembic/versions/0003_discuss.py
"""Discuss board: posts (announcement / bug / idea / problem) and comments.

Revision ID: 0003
Revises: 0002
Create Date: 2026-11-16
"""

from __future__ import annotations

from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
CREATE TABLE discuss_posts (
    id              bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id         uuid NOT NULL,
    category        text NOT NULL,
    title           text NOT NULL,
    body            text NOT NULL,
    problem_slug    text,
    created_at      timestamptz NOT NULL DEFAULT now(),
    updated_at      timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT fk_discuss_posts_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT ck_discuss_posts_category CHECK (category IN ('announcement', 'bug', 'idea', 'problem')),
    CONSTRAINT ck_discuss_posts_title CHECK (char_length(title) BETWEEN 1 AND 200),
    CONSTRAINT ck_discuss_posts_body CHECK (char_length(body) BETWEEN 1 AND 10000)
);
CREATE INDEX ix_discuss_posts_category_created ON discuss_posts (category, created_at DESC);
CREATE INDEX ix_discuss_posts_created ON discuss_posts (created_at DESC);
CREATE TABLE discuss_comments (
    id              bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    post_id         bigint NOT NULL,
    user_id         uuid NOT NULL,
    body            text NOT NULL,
    created_at      timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT fk_discuss_comments_post FOREIGN KEY (post_id) REFERENCES discuss_posts (id) ON DELETE CASCADE,
    CONSTRAINT fk_discuss_comments_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT ck_discuss_comments_body CHECK (char_length(body) BETWEEN 1 AND 5000)
);
CREATE INDEX ix_discuss_comments_post ON discuss_comments (post_id, created_at)
"""

DOWNGRADE_SQL = """
DROP TABLE discuss_comments;
DROP TABLE discuss_posts
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
