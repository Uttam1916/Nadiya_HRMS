"""Add is_admin column

Revision ID: 1a9570616288
Revises: 
Create Date: 2025-10-01 21:07:15.022834
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '1a9570616288'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # Add is_admin column to user table with default False
    op.add_column(
        'user',
        sa.Column('is_admin', sa.Boolean(), nullable=False, server_default=sa.false())
    )


def downgrade():
    # Remove the is_admin column if downgrading
    op.drop_column('user', 'is_admin')
