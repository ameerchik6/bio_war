"""Add chat_id column for group isolation

Revision ID: 001_add_chat_id
Revises: 
Create Date: 2026-06-13
"""
from alembic import op
import sqlalchemy as sa

revision = '001_add_chat_id'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column('users', sa.Column('chat_id', sa.BigInteger(), nullable=True))
    op.create_index('ix_users_chat_id', 'users', ['chat_id'])
    op.create_unique_constraint('uq_user_telegram_chat', 'users', ['telegram_id', 'chat_id'])


def downgrade() -> None:
    op.drop_constraint('uq_user_telegram_chat', 'users', type_='unique')
    op.drop_index('ix_users_chat_id', table_name='users')
    op.drop_column('users', 'chat_id')
