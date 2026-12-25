# apps/api/alembic/versions/0034_saas_health_courses.py
"""Two more domain knowledge courses (owner request 2026-12-25): 'saas', 'health'. Lessons, quizzes, sql / python / excel problems.

Revision ID: 0034
Revises: 0033
Create Date: 2026-12-25
"""

from __future__ import annotations

from alembic import op

revision = "0034"
down_revision = "0033"
branch_labels = None
depends_on = None

COURSES_OLD = "('sql', 'sqli', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi', 'ai', 'ecom', 'bank', 'scm', 'mkt', 'hr', 'mfg')"
COURSES_NEW = COURSES_OLD[:-1] + ", 'saas', 'health')"


def _set(table: str, name: str, column: str, values: str) -> None:
    op.execute(f"ALTER TABLE {table} DROP CONSTRAINT IF EXISTS {name}")
    op.execute(f"ALTER TABLE {table} ADD CONSTRAINT {name} CHECK ({column} IN {values})")


def upgrade() -> None:
    _set("topics", "ck_topics_course", "course", COURSES_NEW)
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_NEW)


def downgrade() -> None:
    # Nothing is deleted from the content: topics are unpublished and filed under 'ct'. Enrollments are dropped.
    op.execute("UPDATE topics SET course = 'ct', is_published = false WHERE course IN ('saas', 'health')")
    op.execute("DELETE FROM course_enrollments WHERE course IN ('saas', 'health')")
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_OLD)
    _set("topics", "ck_topics_course", "course", COURSES_OLD)
