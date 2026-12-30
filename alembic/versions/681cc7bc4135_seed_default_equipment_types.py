"""seed default equipment types

Revision ID: 681cc7bc4135
Revises: 4ffed3a31c9d
"""

import sqlalchemy as sa

from alembic import op

revision = "681cc7bc4135"
down_revision = "4ffed3a31c9d"
branch_labels = None
depends_on = None

equipment_types = sa.table(
    "equipment_types",
    sa.column("name", sa.String),
    sa.column("code_prefix", sa.String),
)

DEFAULT_TYPES = [
    {"name": "Laptop", "code_prefix": "LAP"},
    {"name": "Headset", "code_prefix": "HS"},
    {"name": "Desktop", "code_prefix": "DT"},
]


def upgrade() -> None:
    op.bulk_insert(equipment_types, DEFAULT_TYPES)


def downgrade() -> None:
    names = [item["name"] for item in DEFAULT_TYPES]
    op.execute(equipment_types.delete().where(equipment_types.c.name.in_(names)))