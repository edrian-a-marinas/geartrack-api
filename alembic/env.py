from sqlalchemy import create_engine

import app.models  # noqa: F401
from alembic import context
from app.core.database import Base
from app.core.settings import settings

engine = create_engine(settings.DATABASE_URL)

with engine.connect() as connection:
    context.configure(
        connection=connection,
        target_metadata=Base.metadata,
        render_as_batch=True,
    )
    with context.begin_transaction():
        context.run_migrations()