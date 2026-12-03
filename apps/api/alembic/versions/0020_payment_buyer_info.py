# apps/api/alembic/versions/0020_payment_buyer_info.py
"""Registration form on Premium orders (decision 2026-12-02): name, email, phone, occupation.

Revision ID: 0020
Revises: 0019
Create Date: 2026-12-02
"""

from __future__ import annotations

from alembic import op

revision = "0020"
down_revision = "0019"
branch_labels = None
depends_on = None

COLUMNS = ("buyer_name", "buyer_email", "buyer_phone", "buyer_occupation")


def upgrade() -> None:
    for column in COLUMNS:
        op.execute(f"ALTER TABLE payment_orders ADD COLUMN {column} text")


def downgrade() -> None:
    for column in COLUMNS:
        op.execute(f"ALTER TABLE payment_orders DROP COLUMN {column}")
