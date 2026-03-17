"""create admin_users table"""
from alembic import op
import sqlalchemy as sa
import bcrypt

def upgrade():
    op.create_table(
        'admin_users',
        sa.Column('id', sa.Integer, primary_key=True, index=True),
        sa.Column('username', sa.String, unique=True, index=True, nullable=False),
        sa.Column('password_hash', sa.String, nullable=False)
    )
    
    # Seed admin user
    hashed = bcrypt.hashpw("admin".encode('utf-8'), bcrypt.gensalt()).decode()
    op.execute(
        sa.text("INSERT INTO admin_users (username, password_hash) VALUES (:username, :password_hash)")
        .bindparams(username='admin', password_hash=hashed)
    )

def downgrade():
    op.drop_table('admin_users')
