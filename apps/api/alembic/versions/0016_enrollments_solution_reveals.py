# apps/api/alembic/versions/0016_enrollments_solution_reveals.py
"""Course enrollments (Enroll button, learner counts, "X just enrolled") and solution reveals (opening the
official solution before solving a problem lowers the ranking points that problem is worth).

Revision ID: 0016
Revises: 0015
Create Date: 2026-11-27
"""

from __future__ import annotations

from alembic import op

revision = "0016"
down_revision = "0015"
branch_labels = None
depends_on = None

COURSES = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story')"


def upgrade() -> None:
    op.execute(
        f"""
        CREATE TABLE course_enrollments (
            user_id     uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
            course      text NOT NULL,
            enrolled_at timestamptz NOT NULL DEFAULT now(),
            PRIMARY KEY (user_id, course),
            CONSTRAINT ck_course_enrollments_course CHECK (course IN {COURSES})
        )
        """
    )
    op.execute("CREATE INDEX ix_course_enrollments_recent ON course_enrollments (course, enrolled_at DESC)")
    op.execute(
        """
        CREATE TABLE solution_reveals (
            user_id     uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
            problem_id  bigint NOT NULL REFERENCES problems (id) ON DELETE CASCADE,
            revealed_at timestamptz NOT NULL DEFAULT now(),
            PRIMARY KEY (user_id, problem_id)
        )
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE solution_reveals")
    op.execute("DROP TABLE course_enrollments")
