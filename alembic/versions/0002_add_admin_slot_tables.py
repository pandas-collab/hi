"""Add admin slot tables

Revision ID: 0002
Revises: 0001
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '0002'
down_revision = '0001'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'slots',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('date', sa.String(10), nullable=False),
        sa.Column('time', sa.String(5), nullable=False),
        sa.Column('location', sa.String(128), nullable=False),
        sa.Column('max_capacity', sa.Integer(), nullable=False),
        sa.Column('available', sa.Integer(), nullable=False),
        sa.Column('status', sa.String(20), nullable=False, server_default='active'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_slot_date', 'slots', ['date'])
    op.create_index('idx_slot_location', 'slots', ['location'])
    op.create_index('idx_slot_date_location', 'slots', ['date', 'location'])


def downgrade():
    op.drop_index('idx_slot_date_location', table_name='slots')
    op.drop_index('idx_slot_location', table_name='slots')
    op.drop_index('idx_slot_date', table_name='slots')
    op.drop_table('slots')
