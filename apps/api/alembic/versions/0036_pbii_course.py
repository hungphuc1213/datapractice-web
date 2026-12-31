# apps/api/alembic/versions/0036_pbii_course.py
"""Intermediate Power BI (owner request 2026-12-28): 'pbii'. Premium; lessons, quizzes, Power Query and DAX problems.

Revision ID: 0036
Revises: 0035
Create Date: 2026-12-28
"""

from __future__ import annotations

from alembic import op

revision = "0036"
down_revision = "0035"
branch_labels = None
depends_on = None

COURSES_OLD = "('sql', 'sqli', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi', 'ai', 'ecom', 'bank', 'scm', 'mkt', 'hr', 'mfg', 'saas', 'health')"
COURSES_NEW = COURSES_OLD[:-1] + ", 'pbii')"


def _set(table: str, name: str, column: str, values: str) -> None:
    op.execute(f"ALTER TABLE {table} DROP CONSTRAINT IF EXISTS {name}")
    op.execute(f"ALTER TABLE {table} ADD CONSTRAINT {name} CHECK ({column} IN {values})")


def upgrade() -> None:
    _set("topics", "ck_topics_course", "course", COURSES_NEW)
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_NEW)


def downgrade() -> None:
    # Nothing is deleted from the content: topics are unpublished and filed under 'pbi'. Enrollments are dropped.
    op.execute("UPDATE topics SET course = 'pbi', is_published = false WHERE course = 'pbii'")
    op.execute("DELETE FROM course_enrollments WHERE course = 'pbii'")
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_OLD)
    _set("topics", "ck_topics_course", "course", COURSES_OLD)
