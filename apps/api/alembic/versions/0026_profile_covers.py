# apps/api/alembic/versions/0026_profile_covers.py
"""Profile cover (owner request 2026-12-07): a built-in template or an uploaded image.

`users.cover_template` names the drawn template shown when no image is uploaded; `users.cover_updated_at` is the
cache-busting version of the uploaded image (NULL = no upload). Bytes live in `user_covers`, like avatars (0025).

Revision ID: 0026
Revises: 0025
Create Date: 2026-12-07
"""

from __future__ import annotations

from alembic import op

revision = "0026"
down_revision = "0025"
branch_labels = None
depends_on = None

TEMPLATES = ("mountains", "waves", "aurora", "grid", "sunset", "confetti")


def upgrade() -> None:
    allowed = ", ".join(f"'{t}'" for t in TEMPLATES)
    op.execute("ALTER TABLE users ADD COLUMN cover_template text NOT NULL DEFAULT 'mountains'")
    op.execute(f"ALTER TABLE users ADD CONSTRAINT ck_users_cover_template CHECK (cover_template IN ({allowed}))")
    op.execute("ALTER TABLE users ADD COLUMN cover_updated_at timestamptz")
    op.execute(
        """
        CREATE TABLE user_covers (
            user_id uuid PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
            mime text NOT NULL CHECK (mime IN ('image/jpeg', 'image/png', 'image/webp')),
            image bytea NOT NULL,
            updated_at timestamptz NOT NULL DEFAULT now()
        )
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE user_covers")
    op.execute("ALTER TABLE users DROP CONSTRAINT ck_users_cover_template")
    op.execute("ALTER TABLE users DROP COLUMN cover_updated_at")
    op.execute("ALTER TABLE users DROP COLUMN cover_template")
