# apps/api/alembic/versions/0012_foundations_course.py
"""Data Foundations course: topics.course accepts 'foundations' (theory-only: lesson + quizzes, no problems).

Revision ID: 0012
Revises: 0011
Create Date: 2026-11-24
"""

from __future__ import annotations

from alembic import op

revision = "0012"
down_revision = "0011"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(
        "ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN ('sql', 'python', 'excel', 'foundations'))"
    )


def downgrade() -> None:
    # Theory-only topics cannot exist under the old constraint: drop them first.
    op.execute(
        "DELETE FROM quiz_attempts WHERE quiz_id IN "
        "(SELECT q.id FROM quizzes q JOIN topics t ON t.id = q.topic_id WHERE t.course = 'foundations')"
    )
    op.execute("DELETE FROM quizzes WHERE topic_id IN (SELECT id FROM topics WHERE course = 'foundations')")
    op.execute("DELETE FROM lesson_progress WHERE topic_id IN (SELECT id FROM topics WHERE course = 'foundations')")
    op.execute("DELETE FROM lesson_comments WHERE topic_id IN (SELECT id FROM topics WHERE course = 'foundations')")
    op.execute("DELETE FROM topics WHERE course = 'foundations'")
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute("ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN ('sql', 'python', 'excel'))")
