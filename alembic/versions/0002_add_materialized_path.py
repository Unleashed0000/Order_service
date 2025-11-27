"""add materialized path to categories

Revision ID: 0002_add_materialized_path
Revises: 0001_initial
Create Date: 2025-10-17 21:31:01.112989 
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0002_add_materialized_path'
down_revision = '0001_initial'
branch_labels = None
depends_on = None


def upgrade():
    # add materialized path columns
    op.add_column('categories', sa.Column('path', sa.Text(), nullable=True))
    op.add_column('categories', sa.Column('depth', sa.Integer(), nullable=False, server_default='0'))
    op.create_index('ix_categories_path', 'categories', ['path'])


def downgrade():
    op.drop_index('ix_categories_path', table_name='categories')
    op.drop_column('categories', 'depth')
    op.drop_column('categories', 'path')
