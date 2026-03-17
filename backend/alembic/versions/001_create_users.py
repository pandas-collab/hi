from alembic import op
import sqlalchemy as sa
revision = "001"
down_revision = None
def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("email", sa.String(256), unique=True, nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("mobile", sa.String(20)),
        sa.Column("hashed_password", sa.String(60), nullable=False),
        sa.Column("email_verified", sa.Boolean, default=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
def downgrade():
    op.drop_table("users")
