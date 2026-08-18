"""Enable pgvector extension and add product_embeddings table

Revision ID: 002
Revises: 001
Create Date: 2026-08-18
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "002"
down_revision = "001"
branch_labels = None
depends_on = None

EMBEDDING_DIM = 1536  # text-embedding-3-small


def upgrade() -> None:
    # Enable pgvector extension — requires PostgreSQL superuser privilege
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")

    op.create_table(
        "product_embeddings",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "product_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("products.id", ondelete="CASCADE"),
            nullable=False,
            unique=True,
        ),
        # pgvector column — dimension must match the embedding model output
        sa.Column(
            "embedding",
            sa.Text,  # placeholder; actual column type set via raw SQL below
            nullable=False,
        ),
        sa.Column("embedding_model", sa.String, nullable=False),
        sa.Column("content_hash", sa.String(64), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
    )

    # Replace the placeholder Text column with a proper vector column
    op.execute(f"ALTER TABLE product_embeddings ALTER COLUMN embedding TYPE vector({EMBEDDING_DIM}) USING embedding::vector({EMBEDDING_DIM})")

    op.create_index("ix_product_embeddings_product_id", "product_embeddings", ["product_id"])

    # Cosine-distance HNSW index — add after data is loaded for best index quality.
    # Commented out here; run manually or in a separate migration once embeddings exist.
    # op.execute(
    #     "CREATE INDEX ON product_embeddings USING hnsw (embedding vector_cosine_ops)"
    #     " WITH (m = 16, ef_construction = 64)"
    # )


def downgrade() -> None:
    op.drop_table("product_embeddings")
    op.execute("DROP EXTENSION IF EXISTS vector")
