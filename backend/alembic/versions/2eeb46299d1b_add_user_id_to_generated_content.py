"""Add user_id to generated_content

Revision ID: 2eeb46299d1b
Revises: 6e729692a249
Create Date: 2026-07-11 11:06:56.394444
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "2eeb46299d1b"
down_revision: Union[str, Sequence[str], None] = "6e729692a249"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column(
        "generated_content",
        sa.Column(
            "user_id",
            sa.UUID(),
            nullable=True,
        ),
    )

    op.create_index(
        op.f("ix_generated_content_user_id"),
        "generated_content",
        ["user_id"],
        unique=False,
    )

    op.create_foreign_key(
        None,
        "generated_content",
        "users",
        ["user_id"],
        ["id"],
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_constraint(
        None,
        "generated_content",
        type_="foreignkey",
    )

    op.drop_index(
        op.f("ix_generated_content_user_id"),
        table_name="generated_content",
    )

    op.drop_column(
        "generated_content",
        "user_id",
    )
