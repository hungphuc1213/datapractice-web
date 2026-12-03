# apps/api/alembic/versions/0014_viz_ct_courses.py
"""Data Visualization ('viz') and Critical Thinking & Problem Solving ('ct'): theory-only courses (lessons + quizzes).

Revision ID: 0014
Revises: 0013
Create Date: 2026-11-24
"""

from __future__ import annotations

from alembic import op

revision = "0014"
down_revision = "0013"
branch_labels = None
depends_on = None

COURSES_NEW = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct')"
COURSES_OLD = "('sql', 'python', 'excel', 'foundations', 'stats')"
THEORY = "('viz', 'ct')"


def upgrade() -> None:
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_NEW})")


def downgrade() -> None:
    # Theory-only topics cannot exist under the old constraint: delete them and their children first.
    op.execute(
        "DELETE FROM quiz_attempts WHERE quiz_id IN "
        f"(SELECT q.id FROM quizzes q JOIN topics t ON t.id = q.topic_id WHERE t.course IN {THEORY})"
    )
    op.execute(f"DELETE FROM quizzes WHERE topic_id IN (SELECT id FROM topics WHERE course IN {THEORY})")
    op.execute(f"DELETE FROM lesson_progress WHERE topic_id IN (SELECT id FROM topics WHERE course IN {THEORY})")
    op.execute(f"DELETE FROM lesson_comments WHERE topic_id IN (SELECT id FROM topics WHERE course IN {THEORY})")
    op.execute(f"DELETE FROM topics WHERE course IN {THEORY}")
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_OLD})")
