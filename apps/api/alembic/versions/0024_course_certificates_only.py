# apps/api/alembic/versions/0024_course_certificates_only.py
"""Certificates are issued for whole courses only (owner decision 2026-12-03, round 3).

Topic certificates are withdrawn: existing ones are deleted (their /verify links answer "not found") and the
kind check only allows 'course'. Downgrade restores the wider check; deleted rows are not recreated (a learner
who finished a topic can no longer be re-issued one anyway).

Revision ID: 0024
Revises: 0023
Create Date: 2026-12-03
"""

from __future__ import annotations

from alembic import op

revision = "0024"
down_revision = "0023"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("DELETE FROM certificates WHERE kind <> 'course'")
    op.execute("ALTER TABLE certificates DROP CONSTRAINT IF EXISTS certificates_kind_check")
    op.execute("ALTER TABLE certificates ADD CONSTRAINT certificates_kind_check CHECK (kind = 'course')")


def downgrade() -> None:
    op.execute("ALTER TABLE certificates DROP CONSTRAINT IF EXISTS certificates_kind_check")
    op.execute("ALTER TABLE certificates ADD CONSTRAINT certificates_kind_check CHECK (kind IN ('course', 'topic'))")
