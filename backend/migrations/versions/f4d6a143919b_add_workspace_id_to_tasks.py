"""add workspace_id to tasks

Revision ID: f4d6a143919b
Revises: 70a0e9894775
Create Date: 2026-12-17 23:14:21.086107

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f4d6a143919b'
down_revision: Union[str, Sequence[str], None] = '70a0e9894775'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    # Удаляем старые задачи
    op.execute("DELETE FROM tasks")

    # Добавляем обязательную связь с Workspace
    op.add_column(
        'tasks',
        sa.Column('workspace_id', sa.Integer(), nullable=False)
    )

    # Создаём внешний ключ
    op.create_foreign_key(
        'fk_tasks_workspace_id_workspaces',
        'tasks',
        'workspaces',
        ['workspace_id'],
        ['id']
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_tasks_workspace_id_workspaces',
        'tasks',
        type_='foreignkey'
    )

    op.drop_column('tasks', 'workspace_id')

