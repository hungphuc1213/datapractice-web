# apps/api/alembic/versions/0005_notes_editorials.py
"""Learner notes per problem + public editorial (explained solution) per problem.

The editorial is written for learners (problems/<topic>/<slug>/editorial.md). The grading
solution.sql still never reaches the DB or the API (architecture §8, updated).

Revision ID: 0005
Revises: 0004
Create Date: 2026-11-16
"""

from __future__ import annotations

from alembic import op

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
ALTER TABLE problems ADD COLUMN editorial_md text NOT NULL DEFAULT '';
CREATE TABLE user_notes (
    user_id         uuid NOT NULL,
    problem_id      bigint NOT NULL,
    body            text NOT NULL,
    updated_at      timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_user_notes PRIMARY KEY (user_id, problem_id),
    CONSTRAINT fk_user_notes_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_user_notes_problem FOREIGN KEY (problem_id) REFERENCES problems (id),
    CONSTRAINT ck_user_notes_body CHECK (char_length(body) BETWEEN 1 AND 20000)
);
CREATE INDEX ix_user_notes_user_updated ON user_notes (user_id, updated_at DESC)
"""

DOWNGRADE_SQL = """
DROP TABLE user_notes;
ALTER TABLE problems DROP COLUMN editorial_md
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
