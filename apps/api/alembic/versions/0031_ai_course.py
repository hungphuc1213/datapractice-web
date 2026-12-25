# apps/api/alembic/versions/0031_ai_course.py
"""Course AI for Data Analyst ('ai', owner request 2026-12-24): lessons, quizzes and sql problems. No new problem type.

Revision ID: 0031
Revises: 0030
Create Date: 2026-12-24
"""

from __future__ import annotations

from alembic import op

revision = "0031"
down_revision = "0030"
branch_labels = None
depends_on = None

COURSES_NEW = "('sql', 'sqli', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi', 'ai')"
COURSES_OLD = "('sql', 'sqli', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi')"


def _set(table: str, name: str, column: str, values: str) -> None:
    op.execute(f"ALTER TABLE {table} DROP CONSTRAINT IF EXISTS {name}")
    op.execute(f"ALTER TABLE {table} ADD CONSTRAINT {name} CHECK ({column} IN {values})")


def upgrade() -> None:
    _set("topics", "ck_topics_course", "course", COURSES_NEW)
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_NEW)


def downgrade() -> None:
    # Nothing is deleted from the content: topics are unpublished and filed under 'ct'. Enrollments in 'ai' are dropped.
    op.execute("UPDATE topics SET course = 'ct', is_published = false WHERE course = 'ai'")
    op.execute("DELETE FROM course_enrollments WHERE course = 'ai'")
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_OLD)
    _set("topics", "ck_topics_course", "course", COURSES_OLD)
