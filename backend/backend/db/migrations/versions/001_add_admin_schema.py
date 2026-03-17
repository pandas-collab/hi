"""Add admin schema and slot updates

Revision ID: 001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # Create admin_users table
    op.create_table(
        'admin_users',
        sa.Column('id', sa.Integer(), nullable=False, autoincrement=True),
        sa.Column('username', sa.String(50), nullable=False, unique=True),
        sa.Column('hashed_password', sa.String(255), nullable=False),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.func.now()),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Add columns to slots table
    op.add_column('slots', sa.Column('is_active', sa.Boolean(), default=True))
    op.add_column('slots', sa.Column('created_by_admin_id', sa.Integer(), nullable=True))
    op.create_foreign_key(
        'fk_slots_admin_user',
        'slots',
        'admin_users',
        ['created_by_admin_id'],
        ['id'],
        ondelete='SET NULL'
    )


def downgrade():
    op.drop_constraint('fk_slots_admin_user', 'slots', type_='foreignkey')
    op.drop_column('slots', 'created_by_admin_id')
    op.drop_column('slots', 'is_active')
    op.drop_table('admin_users')
