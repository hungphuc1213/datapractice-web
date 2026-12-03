# apps/api/alembic/versions/0023_certificates.py
"""Issued certificates with a public verification id (audit B7, decision 2026-12-03).

A certificate is issued once per learner and course / topic, when the server confirms the work is complete.
`issued_at` is the moment the last required problem was first solved (or the last lesson marked as learned),
not the day the learner opened the page. Anyone can check `/verify/<id>`.

Revision ID: 0023
Revises: 0022
Create Date: 2026-12-03
"""

from __future__ import annotations

from alembic import op

revision = "0023"
down_revision = "0022"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        CREATE TABLE certificates (
            id text PRIMARY KEY,
            user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            kind text NOT NULL CHECK (kind IN ('course', 'topic')),
            ref text NOT NULL,
            title text NOT NULL,
            issued_at timestamptz NOT NULL,
            created_at timestamptz NOT NULL DEFAULT now(),
            CONSTRAINT uq_certificates_user_ref UNIQUE (user_id, kind, ref)
        )
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE certificates")
