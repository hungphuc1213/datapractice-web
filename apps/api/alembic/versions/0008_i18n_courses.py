# apps/api/alembic/versions/0008_i18n_courses.py
"""Vietnamese problem content + several courses (SQL, Python).

- topics.course: which course a topic belongs to (sql | python | excel); existing topics are SQL.
- topics.title_vi / description_vi, problems.title_vi / statement_md_vi / editorial_md_vi /
  insight_question_vi, problem_mistakes.bug_vi: Vietnamese versions from problems/ (statement.vi.md,
  editorial.vi.md, insight.vi.md, `-- Bug (vi):`). Empty string = no translation, show English.

Revision ID: 0008
Revises: 0007
Create Date: 2026-11-17
"""

from __future__ import annotations

from alembic import op

revision = "0008"
down_revision = "0007"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
ALTER TABLE topics ADD COLUMN course text NOT NULL DEFAULT 'sql';
ALTER TABLE topics ADD CONSTRAINT ck_topics_course CHECK (course IN ('sql', 'python', 'excel'));
ALTER TABLE topics ADD COLUMN title_vi text NOT NULL DEFAULT '';
ALTER TABLE topics ADD COLUMN description_vi text NOT NULL DEFAULT '';
CREATE INDEX ix_topics_course_ord ON topics (course, ord);
ALTER TABLE problems ADD COLUMN title_vi text NOT NULL DEFAULT '';
ALTER TABLE problems ADD COLUMN statement_md_vi text NOT NULL DEFAULT '';
ALTER TABLE problems ADD COLUMN editorial_md_vi text NOT NULL DEFAULT '';
ALTER TABLE problems ADD COLUMN insight_question_vi text NOT NULL DEFAULT '';
ALTER TABLE problem_mistakes ADD COLUMN bug_vi text NOT NULL DEFAULT ''
"""

DOWNGRADE_SQL = """
ALTER TABLE problem_mistakes DROP COLUMN bug_vi;
ALTER TABLE problems DROP COLUMN insight_question_vi;
ALTER TABLE problems DROP COLUMN editorial_md_vi;
ALTER TABLE problems DROP COLUMN statement_md_vi;
ALTER TABLE problems DROP COLUMN title_vi;
DROP INDEX ix_topics_course_ord;
ALTER TABLE topics DROP COLUMN description_vi;
ALTER TABLE topics DROP COLUMN title_vi;
ALTER TABLE topics DROP CONSTRAINT ck_topics_course;
ALTER TABLE topics DROP COLUMN course
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
