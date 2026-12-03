# apps/api/alembic/versions/0010_problem_tests_info.py
"""What each test case checks, shown to learners.

problems.tests_info (jsonb): [{"test_id", "hidden", "checks": [{"bug", "bug_vi"}]}] built by
scripts/sync_problems.py: the author's notes of the wrong solutions each test catches. No test data
and no bucket keys, so it may be returned for hidden tests (decision 2026-11-17).

Revision ID: 0010
Revises: 0009
Create Date: 2026-11-17
"""

from __future__ import annotations

from alembic import op

revision = "0010"
down_revision = "0009"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE problems ADD COLUMN tests_info jsonb NOT NULL DEFAULT '[]'::jsonb")


def downgrade() -> None:
    op.execute("ALTER TABLE problems DROP COLUMN tests_info")
