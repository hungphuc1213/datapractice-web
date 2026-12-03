# apps/api/alembic/versions/0006_diagnosis_insights.py
"""Wrong-answer diagnosis + "query to insight".

- problem_mistakes: known wrong solutions per problem version (author's bug note + key of that
  wrong solution's output on the VISIBLE test in the grading bucket). Worker-only; never in the API.
- submissions.diagnosis: what the worker concluded for a WA submission (visible test only).
- problems.insight_question + user_insights: the business question answered in words after solving,
  with AI feedback.

Revision ID: 0006
Revises: 0005
Create Date: 2026-11-16
"""

from __future__ import annotations

from alembic import op

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
CREATE TABLE problem_mistakes (
    problem_id      bigint NOT NULL,
    problem_version text NOT NULL,
    name            text NOT NULL,
    bug             text NOT NULL,
    output_key      text NOT NULL,
    CONSTRAINT pk_problem_mistakes PRIMARY KEY (problem_id, problem_version, name),
    CONSTRAINT fk_problem_mistakes_problem FOREIGN KEY (problem_id) REFERENCES problems (id)
);
ALTER TABLE submissions ADD COLUMN diagnosis jsonb;
ALTER TABLE problems ADD COLUMN insight_question text NOT NULL DEFAULT '';
CREATE TABLE user_insights (
    user_id         uuid NOT NULL,
    problem_id      bigint NOT NULL,
    body            text NOT NULL,
    score           integer,
    feedback        jsonb,
    graded_count    integer NOT NULL DEFAULT 0,
    graded_at       timestamptz,
    updated_at      timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_user_insights PRIMARY KEY (user_id, problem_id),
    CONSTRAINT fk_user_insights_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_user_insights_problem FOREIGN KEY (problem_id) REFERENCES problems (id),
    CONSTRAINT ck_user_insights_body CHECK (char_length(body) BETWEEN 1 AND 2000),
    CONSTRAINT ck_user_insights_score CHECK (score IS NULL OR score BETWEEN 0 AND 100)
);
CREATE INDEX ix_user_insights_user_graded ON user_insights (user_id, graded_at DESC)
"""

DOWNGRADE_SQL = """
DROP TABLE user_insights;
ALTER TABLE problems DROP COLUMN insight_question;
ALTER TABLE submissions DROP COLUMN diagnosis;
DROP TABLE problem_mistakes
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
