"""create tasks table

Revision ID: 0001_create_tasks
Revises:
Create Date: 2026-08-21
"""

import sqlalchemy as sa
from alembic import op

revision = "0001_create_tasks"
down_revision = None


def upgrade() -> None:
    op.create_table(
        "tasks",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("done", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
    )
    op.create_index("ix_tasks_done", "tasks", ["done"])


def downgrade() -> None:
    op.drop_index("ix_tasks_done", table_name="tasks")
    op.drop_table("tasks")
