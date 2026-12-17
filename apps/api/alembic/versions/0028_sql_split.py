# apps/api/alembic/versions/0028_sql_split.py
"""Split "SQL for Data Analysis" into SQL Fundamentals ('sql', topics 1-3, free) and Intermediate SQL ('sqli',
topics 4-7, Premium) (owner decision 2026-12-17).

Topics move between courses through topic.yaml (`course: sqli`) and sync_problems; problems, submissions,
progress, notes and certificates are keyed by problem / topic / user, so nothing of the learners' work changes.
Here: allow 'sqli' and copy every 'sql' enrollment to 'sqli' (same enrolled_at), so a learner enrolled in the old
course is enrolled in both new ones. Issued certificates keep their stored title ("SQL for Data Analysis").

Revision ID: 0028
Revises: 0027
Create Date: 2026-12-17
"""

from __future__ import annotations

from alembic import op

revision = "0028"
down_revision = "0027"
branch_labels = None
depends_on = None

COURSES_NEW = "('sql', 'sqli', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi')"
COURSES_OLD = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git', 'pbi')"


def _set(table: str, name: str, column: str, values: str) -> None:
    op.execute(f"ALTER TABLE {table} DROP CONSTRAINT IF EXISTS {name}")
    op.execute(f"ALTER TABLE {table} ADD CONSTRAINT {name} CHECK ({column} IN {values})")


def upgrade() -> None:
    _set("topics", "ck_topics_course", "course", COURSES_NEW)
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_NEW)
    op.execute(
        """
        INSERT INTO course_enrollments (user_id, course, enrolled_at)
        SELECT user_id, 'sqli', enrolled_at FROM course_enrollments WHERE course = 'sql'
        ON CONFLICT DO NOTHING
        """
    )


def downgrade() -> None:
    # Back to one course: Intermediate SQL topics return to 'sql' (sync would move them again from topic.yaml).
    op.execute("UPDATE topics SET course = 'sql' WHERE course = 'sqli'")
    op.execute("DELETE FROM course_enrollments WHERE course = 'sqli'")
    _set("course_enrollments", "ck_course_enrollments_course", "course", COURSES_OLD)
    _set("topics", "ck_topics_course", "course", COURSES_OLD)
