# apps/api/alembic/versions/0021_student_otp_goal.py
"""Student email OTP + "goal" field on Premium orders (decision 2026-12-02).

Revision ID: 0021
Revises: 0020
Create Date: 2026-12-02
"""

from __future__ import annotations

from alembic import op

revision = "0021"
down_revision = "0020"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE payment_orders ADD COLUMN buyer_goal text")
    op.execute(
        """
        CREATE TABLE student_email_otps (
            id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            user_id      uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
            email        text NOT NULL,
            code_hash    text NOT NULL,
            attempts     integer NOT NULL DEFAULT 0,
            created_at   timestamptz NOT NULL DEFAULT now(),
            expires_at   timestamptz NOT NULL,
            verified_at  timestamptz
        )
        """
    )
    op.execute("CREATE INDEX ix_student_email_otps_user_created ON student_email_otps (user_id, created_at)")


def downgrade() -> None:
    op.execute("DROP TABLE student_email_otps")
    op.execute("ALTER TABLE payment_orders DROP COLUMN buyer_goal")
