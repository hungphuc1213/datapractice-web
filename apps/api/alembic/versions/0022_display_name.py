# apps/api/alembic/versions/0022_display_name.py
"""Public display name + "name confirmed" flag (audit A2, decision 2026-12-03).

Rankings, Discuss, lesson comments and the enrollment feed show `display_name` when set, otherwise a short form of
`full_name` ("Hứa Lý Thị Thảo" -> "Thảo H."), never the full name or the email. `name_confirmed_at` is NULL until
the learner checks / edits their names once (first sign-in prompt), which fixes names reversed by Google / GitHub.

Revision ID: 0022
Revises: 0021
Create Date: 2026-12-03
"""

from __future__ import annotations

from alembic import op

revision = "0022"
down_revision = "0021"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE users ADD COLUMN display_name text NOT NULL DEFAULT ''")
    op.execute("ALTER TABLE users ADD COLUMN name_confirmed_at timestamptz")
    op.execute(
        "ALTER TABLE users ADD CONSTRAINT ck_users_display_name_len CHECK (char_length(display_name) <= 40)"
    )


def downgrade() -> None:
    op.execute("ALTER TABLE users DROP CONSTRAINT ck_users_display_name_len")
    op.execute("ALTER TABLE users DROP COLUMN name_confirmed_at")
    op.execute("ALTER TABLE users DROP COLUMN display_name")
