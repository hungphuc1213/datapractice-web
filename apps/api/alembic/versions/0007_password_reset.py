# apps/api/alembic/versions/0007_password_reset.py
"""Forgot password.

- password_reset_tokens: one row per emailed reset link. Only the SHA-256 of the token is stored,
  so a leaked DB dump cannot be used to reset passwords. Single use, short expiry.
- users.password_changed_at: session tokens (JWT) issued before this moment are rejected, so a
  password reset signs the account out everywhere.

Revision ID: 0007
Revises: 0006
Create Date: 2026-11-17
"""

from __future__ import annotations

from alembic import op

revision = "0007"
down_revision = "0006"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
CREATE TABLE password_reset_tokens (
    id          bigint GENERATED ALWAYS AS IDENTITY,
    user_id     uuid NOT NULL,
    token_hash  text NOT NULL,
    expires_at  timestamptz NOT NULL,
    used_at     timestamptz,
    created_at  timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_password_reset_tokens PRIMARY KEY (id),
    CONSTRAINT uq_password_reset_tokens_hash UNIQUE (token_hash),
    CONSTRAINT fk_password_reset_tokens_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);
CREATE INDEX ix_password_reset_tokens_user_created ON password_reset_tokens (user_id, created_at DESC);
ALTER TABLE users ADD COLUMN password_changed_at timestamptz
"""

DOWNGRADE_SQL = """
ALTER TABLE users DROP COLUMN password_changed_at;
DROP TABLE password_reset_tokens
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
