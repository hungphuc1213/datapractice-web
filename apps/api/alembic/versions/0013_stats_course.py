# apps/api/alembic/versions/0013_stats_course.py
"""Statistics course: topics.course accepts 'stats' (python problems + lessons + quizzes).

Revision ID: 0013
Revises: 0012
Create Date: 2026-11-24
"""

from __future__ import annotations

from alembic import op

revision = "0013"
down_revision = "0012"
branch_labels = None
depends_on = None

COURSES_NEW = "('sql', 'python', 'excel', 'foundations', 'stats')"
COURSES_OLD = "('sql', 'python', 'excel', 'foundations')"


def upgrade() -> None:
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_NEW})")


def downgrade() -> None:
    # Stats topics cannot exist under the old constraint: unpublish them and file them under 'python'
    # (their problems are python problems; rows, submissions and progress are kept).
    op.execute("UPDATE topics SET course = 'python', is_published = false WHERE course = 'stats'")
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_OLD})")
