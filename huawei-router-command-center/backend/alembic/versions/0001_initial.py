"""initial schema"""
from alembic import op
import sqlalchemy as sa
revision = "0001"
down_revision = None

def upgrade():
    op.create_table("users", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("email", sa.String(255), unique=True, nullable=False), sa.Column("password_hash", sa.String(255), nullable=False), sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("router_profiles", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False), sa.Column("name", sa.String(100), nullable=False), sa.Column("base_url", sa.String(255), nullable=False), sa.Column("username", sa.String(100), nullable=False), sa.Column("encrypted_password", sa.Text(), nullable=False), sa.Column("model_hint", sa.String(100)), sa.Column("verify_tls", sa.Boolean(), nullable=False, server_default=sa.false()), sa.Column("is_default", sa.Boolean(), nullable=False, server_default=sa.false()), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_index("ix_router_profiles_user_id", "router_profiles", ["user_id"])
    op.create_table("metrics", sa.Column("id", sa.BigInteger(), primary_key=True), sa.Column("router_profile_id", sa.Integer(), sa.ForeignKey("router_profiles.id", ondelete="CASCADE"), nullable=False), sa.Column("recorded_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.Column("download_bps", sa.BigInteger(), nullable=False, server_default="0"), sa.Column("upload_bps", sa.BigInteger(), nullable=False, server_default="0"), sa.Column("total_download_bytes", sa.BigInteger(), nullable=False, server_default="0"), sa.Column("total_upload_bytes", sa.BigInteger(), nullable=False, server_default="0"), sa.Column("rsrp", sa.Float()), sa.Column("rsrq", sa.Float()), sa.Column("sinr", sa.Float()), sa.Column("payload", sa.JSON(), nullable=False, server_default=sa.text("'{}'::json")))
    op.create_index("ix_metrics_router_time", "metrics", ["router_profile_id", "recorded_at"])
    op.create_table("alerts", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("router_profile_id", sa.Integer(), sa.ForeignKey("router_profiles.id", ondelete="CASCADE"), nullable=False), sa.Column("kind", sa.String(50), nullable=False), sa.Column("severity", sa.String(20), nullable=False), sa.Column("message", sa.Text(), nullable=False), sa.Column("is_read", sa.Boolean(), nullable=False, server_default=sa.false()), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))

def downgrade():
    op.drop_table("alerts"); op.drop_index("ix_metrics_router_time", table_name="metrics"); op.drop_table("metrics"); op.drop_index("ix_router_profiles_user_id", table_name="router_profiles"); op.drop_table("router_profiles"); op.drop_table("users")
