# apps/api/alembic/versions/0035_privacy_consent.py
"""Consent to personal data processing (owner request 2026-12-28): when, and to which version of the notice.

NULL = never asked: every account, old or new, is asked once after signing in.

Revision ID: 0035
Revises: 0034
Create Date: 2026-12-28
"""

from __future__ import annotations

from alembic import op

revision = "0035"
down_revision = "0034"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE users ADD COLUMN privacy_consent_at timestamptz")
    op.execute("ALTER TABLE users ADD COLUMN privacy_consent_version text")


def downgrade() -> None:
    op.execute("ALTER TABLE users DROP COLUMN privacy_consent_version")
    op.execute("ALTER TABLE users DROP COLUMN privacy_consent_at")
