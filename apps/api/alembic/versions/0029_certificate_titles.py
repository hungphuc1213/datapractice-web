# apps/api/alembic/versions/0029_certificate_titles.py
"""Course certificate titles follow the course name (owner request 2026-12-17): certificates of 'sql' issued as
"SQL for Data Analysis" now read "SQL Fundamentals" (the API also renders titles from COURSE_TITLES).

Revision ID: 0029
Revises: 0028
Create Date: 2026-12-17
"""

from __future__ import annotations

from alembic import op

revision = "0029"
down_revision = "0028"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("UPDATE certificates SET title = 'SQL Fundamentals' WHERE kind = 'course' AND ref = 'sql'")


def downgrade() -> None:
    op.execute("UPDATE certificates SET title = 'SQL for Data Analysis' WHERE kind = 'course' AND ref = 'sql'")
