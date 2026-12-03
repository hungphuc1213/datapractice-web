# apps/api/alembic/versions/0019_payment_orders.py
"""Premium checkout by bank transfer (decision 2026-12-01): one row per order; an admin confirms it.

Revision ID: 0019
Revises: 0018
Create Date: 2026-12-01
"""

from __future__ import annotations

from alembic import op

revision = "0019"
down_revision = "0018"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        CREATE TABLE payment_orders (
            id              bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            code            text NOT NULL,
            user_id         uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
            audience        text NOT NULL,
            months          integer NOT NULL,
            amount          integer NOT NULL,
            bank_code       text NOT NULL,
            student_proof   text,
            status          text NOT NULL DEFAULT 'pending',
            note            text,
            created_at      timestamptz NOT NULL DEFAULT now(),
            expires_at      timestamptz NOT NULL,
            transferred_at  timestamptz,
            decided_at      timestamptz,
            decided_by      uuid REFERENCES users (id) ON DELETE SET NULL,
            CONSTRAINT uq_payment_orders_code UNIQUE (code),
            CONSTRAINT ck_payment_orders_audience CHECK (audience IN ('individual', 'student')),
            CONSTRAINT ck_payment_orders_months CHECK (months IN (1, 3, 6, 12)),
            CONSTRAINT ck_payment_orders_amount CHECK (amount > 0),
            CONSTRAINT ck_payment_orders_status
                CHECK (status IN ('pending', 'transferred', 'paid', 'rejected', 'cancelled'))
        )
        """
    )
    op.execute("CREATE INDEX ix_payment_orders_user_created ON payment_orders (user_id, created_at)")
    op.execute("CREATE INDEX ix_payment_orders_status_created ON payment_orders (status, created_at)")


def downgrade() -> None:
    op.execute("DROP TABLE payment_orders")
