# apps/api/alembic/versions/0002_tables_schema_json.py
"""problems.tables_schema: jsonb -> json, so column order survives.

jsonb stores object keys sorted (by length, then bytes), so {"merchant_id", "merchant_name", "category"}
came back as {"category", "merchant_id", "merchant_name"}. The sandbox checks the CSV header against the
declared column order (and SELECT * must keep the problem's order), so every run became SE.
After upgrading, run `python scripts/sync_problems.py problems/ --db` once to restore the real order.

Revision ID: 0002
Revises: 0001
Create Date: 2026-11-12
"""

from __future__ import annotations

from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
ALTER TABLE problems ALTER COLUMN tables_schema DROP DEFAULT;
ALTER TABLE problems ALTER COLUMN tables_schema TYPE json USING tables_schema::json;
ALTER TABLE problems ALTER COLUMN tables_schema SET DEFAULT '{}'::json
"""

DOWNGRADE_SQL = """
ALTER TABLE problems ALTER COLUMN tables_schema DROP DEFAULT;
ALTER TABLE problems ALTER COLUMN tables_schema TYPE jsonb USING tables_schema::jsonb;
ALTER TABLE problems ALTER COLUMN tables_schema SET DEFAULT '{}'::jsonb
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
