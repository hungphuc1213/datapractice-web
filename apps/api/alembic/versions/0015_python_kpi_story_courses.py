# apps/api/alembic/versions/0015_python_kpi_story_courses.py
"""Courses Python for Beginner ('pyb'), Python for Intermediate ('pyi'), KPI Metrics ('kpi') and Data
Storytelling ('story'). pyb / pyi hold python problems graded as plain functions (checker.function, stored
in problems.checker_config: no column change); kpi / story mix lesson-only topics and sql problems.

Revision ID: 0015
Revises: 0014
Create Date: 2026-11-24
"""

from __future__ import annotations

from alembic import op

revision = "0015"
down_revision = "0014"
branch_labels = None
depends_on = None

COURSES_NEW = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story')"
COURSES_OLD = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct')"


def upgrade() -> None:
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_NEW})")


def downgrade() -> None:
    # Topics of the new courses cannot exist under the old constraint: unpublish them and file their
    # problems under 'python' / 'sql' (keeps submissions and progress); lesson-only topics move to 'ct'.
    op.execute("UPDATE topics SET course = 'python', is_published = false WHERE course IN ('pyb', 'pyi')")
    op.execute("UPDATE topics SET course = 'sql', is_published = false WHERE course IN ('kpi', 'story')")
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_OLD})")
