# apps/api/alembic/versions/0017_git_course.py
"""Course Git for Data Analysts ('git') and problem type 'git' (decision 2026-12-01): learners type git
commands, the sandbox runs them on a starting repository and grades the repository state. The checks
live in problems.checker_config (checker.git): no column change.

Revision ID: 0017
Revises: 0016
Create Date: 2026-12-01
"""

from __future__ import annotations

from alembic import op

revision = "0017"
down_revision = "0016"
branch_labels = None
depends_on = None

COURSES_NEW = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story', 'git')"
COURSES_OLD = "('sql', 'python', 'excel', 'foundations', 'stats', 'viz', 'ct', 'pyb', 'pyi', 'kpi', 'story')"
TYPES_NEW = "('sql', 'python', 'excel', 'git')"
TYPES_OLD = "('sql', 'python', 'excel')"


def upgrade() -> None:
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_NEW})")
    op.execute("ALTER TABLE problems DROP CONSTRAINT ck_problems_type")
    op.execute(f"ALTER TABLE problems ADD CONSTRAINT ck_problems_type CHECK (type IN {TYPES_NEW})")


def downgrade() -> None:
    # Git problems / topics cannot exist under the old constraints: unpublish them and file them under
    # 'python' / 'ct' (keeps submissions and progress; nothing is deleted).
    op.execute("UPDATE problems SET type = 'python', is_published = false WHERE type = 'git'")
    op.execute("UPDATE topics SET course = 'ct', is_published = false WHERE course = 'git'")
    op.execute("ALTER TABLE problems DROP CONSTRAINT ck_problems_type")
    op.execute(f"ALTER TABLE problems ADD CONSTRAINT ck_problems_type CHECK (type IN {TYPES_OLD})")
    op.execute("ALTER TABLE topics DROP CONSTRAINT ck_topics_course")
    op.execute(f"ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN {COURSES_OLD})")
