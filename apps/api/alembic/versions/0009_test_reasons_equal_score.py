# apps/api/alembic/versions/0009_test_reasons_equal_score.py
"""Show every test with a reason; score = share of passed tests.

- submission_test_results.reason (jsonb): grader.explain {code, params}. Column names / direction only,
  never test data, so it is stored and returned for hidden tests too (decision 2026-11-17).
- Existing submit scores are recomputed with the new rule floor(100 * passed / tests) (weights ignored),
  and user_problem_progress.best_score follows.

Revision ID: 0009
Revises: 0008
Create Date: 2026-11-17
"""

from __future__ import annotations

from alembic import op

revision = "0009"
down_revision = "0008"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
ALTER TABLE submission_test_results ADD COLUMN reason jsonb;
UPDATE submissions s
SET score = t.score
FROM (
    SELECT submission_id, floor(100.0 * count(*) FILTER (WHERE verdict = 'AC') / count(*)) AS score
    FROM submission_test_results GROUP BY submission_id
) t
WHERE t.submission_id = s.id AND s.mode = 'submit' AND s.status = 'done' AND s.verdict <> 'SE';
UPDATE user_problem_progress p
SET best_score = b.best
FROM (
    SELECT user_id, problem_id, max(score) AS best
    FROM submissions WHERE mode = 'submit' AND status = 'done' AND verdict <> 'SE' AND score IS NOT NULL
    GROUP BY user_id, problem_id
) b
WHERE b.user_id = p.user_id AND b.problem_id = p.problem_id
"""

DOWNGRADE_SQL = """
ALTER TABLE submission_test_results DROP COLUMN reason
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
