# apps/api/alembic/versions/0027_pbi_course.py
"""Course Power BI Fundamentals ('pbi') and problem type 'pbi' (decision 2026-12-16): learners write DAX measures or
build Power Query steps on the web; grader/dax.py and grader/powerquery.py evaluate them in the sandbox. The model,
visual and mode live in problems.checker_config (checker.pbi): no column change.

Also brings course_enrollments.course up to date: 0017 added 'git' to topics but not to enrollments.

Revision ID: 0027
Revises: 0026
Create Date: 2026-12-16
"""

from __future__ import annotations

from alembic import op

revision = "0027"
down_revision = "0026"
branch_labels = None
depends_on = None

COURSES_NEW = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi')"
COURSES_OLD = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git')"
ENROLL_OLD = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story')"
TYPES_NEW = "('sql', 'python', 'excel', 'git', 'pbi')"
TYPES_OLD = "('sql', 'python', 'excel', 'git')"


def _set(table: str, name: str, column: str, values: str) -> None:
    op.execute(f"ALTER TABLE {table} DROP CONSTRAINT IF EXISTS {name}")
    op.execute(f"ALTER TABLE {table} ADD CONSTRAINT {name} CHECK ({column} IN {values})")


def upgrade() -> None:
    _set("topics", "ck_topics_course", "course", COURSES_NEW)
    _set("problems", "ck_problems_type", "type", TYPES_NEW)
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_NEW)


def downgrade() -> None:
    # Power BI problems / topics cannot exist under the old constraints: unpublish them and file them under
    # 'python' / 'ct' (keeps submissions and progress; nothing is deleted). Enrollments in 'pbi' are dropped.
    op.execute("UPDATE problems SET type = 'python', is_published = false WHERE type = 'pbi'")
    op.execute("UPDATE topics SET course = 'ct', is_published = false WHERE course = 'pbi'")
    op.execute("DELETE FROM course_enrollments WHERE course IN ('pbi', 'git')")
    _set("course_enrollments", "ck_course_enrollments_course", "course", ENROLL_OLD)
    _set("problems", "ck_problems_type", "type", TYPES_OLD)
    _set("topics", "ck_topics_course", "course", COURSES_OLD)
