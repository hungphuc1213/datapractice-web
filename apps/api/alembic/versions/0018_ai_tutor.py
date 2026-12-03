# apps/api/alembic/versions/0018_ai_tutor.py
"""AI tutor conversations per learner and problem (decision 2026-12-01): hints only, daily quota counted
on the learner's questions (role = 'user').

Revision ID: 0018
Revises: 0017
Create Date: 2026-12-01
"""

from __future__ import annotations

from alembic import op

revision = "0018"
down_revision = "0017"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        CREATE TABLE ai_tutor_messages (
            id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            user_id     uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
            problem_id  bigint NOT NULL REFERENCES problems (id) ON DELETE CASCADE,
            role        text NOT NULL,
            body        text NOT NULL,
            created_at  timestamptz NOT NULL DEFAULT now(),
            CONSTRAINT ck_ai_tutor_messages_role CHECK (role IN ('user', 'assistant')),
            CONSTRAINT ck_ai_tutor_messages_body CHECK (char_length(body) BETWEEN 1 AND 8000)
        )
        """
    )
    op.execute("CREATE INDEX ix_ai_tutor_messages_thread ON ai_tutor_messages (user_id, problem_id, created_at)")
    op.execute("CREATE INDEX ix_ai_tutor_messages_quota ON ai_tutor_messages (user_id, created_at) WHERE role = 'user'")


def downgrade() -> None:
    op.execute("DROP TABLE ai_tutor_messages")
