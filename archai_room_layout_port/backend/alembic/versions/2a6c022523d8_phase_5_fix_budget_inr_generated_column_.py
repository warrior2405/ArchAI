"""phase 5: fix budget_inr generated column path

Revision ID: 2a6c022523d8
Revises: 067bc5735fa6
Create Date: 2026-08-07 07:45:45.647770

Autogenerate produced an empty migration here — Alembic's diffing
doesn't inspect a Computed() expression's actual SQL text, only
whether a column is generated at all, so a path change inside the
expression is invisible to it. Hand-written instead.

PostgreSQL has no ALTER-in-place for a generated column's expression;
changing it requires dropping and re-adding the column. This fixes the
real bug documented in models.py: the column was reading
upp->'budget'->>'amount_inr', but the actual question bank (Q44)
writes budget to upp.project.budget_inr — a path that diverged
silently since Phase 0, since nothing before Phase 5 ever compared the
generated column's expression against question_bank.py's real paths.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '2a6c022523d8'
down_revision: Union[str, Sequence[str], None] = '067bc5735fa6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("ALTER TABLE projects DROP COLUMN budget_inr")
    op.execute(
        "ALTER TABLE projects ADD COLUMN budget_inr NUMERIC "
        "GENERATED ALWAYS AS (((upp->'project'->>'budget_inr'))::numeric) STORED"
    )


def downgrade() -> None:
    op.execute("ALTER TABLE projects DROP COLUMN budget_inr")
    op.execute(
        "ALTER TABLE projects ADD COLUMN budget_inr NUMERIC "
        "GENERATED ALWAYS AS (((upp->'budget'->>'amount_inr'))::numeric) STORED"
    )
