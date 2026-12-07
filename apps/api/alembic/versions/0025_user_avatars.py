# apps/api/alembic/versions/0025_user_avatars.py
"""Profile photo (owner request 2026-12-03).

The image lives in its own table so that loading the signed-in user (every request) never reads the bytes.
`users.avatar_updated_at` is the cache-busting version the web puts in the image URL.

Revision ID: 0025
Revises: 0024
Create Date: 2026-12-03
"""

from __future__ import annotations

from alembic import op

revision = "0025"
down_revision = "0024"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE users ADD COLUMN avatar_updated_at timestamptz")
    op.execute(
        """
        CREATE TABLE user_avatars (
            user_id uuid PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
            mime text NOT NULL CHECK (mime IN ('image/jpeg', 'image/png', 'image/webp')),
            image bytea NOT NULL,
            updated_at timestamptz NOT NULL DEFAULT now()
        )
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE user_avatars")
    op.execute("ALTER TABLE users DROP COLUMN avatar_updated_at")
