from logging.config import fileConfig

from alembic import context

import app.entities  # noqa: F401  (loads the entities so Alembic can see them)
from app.database import Base, engine

if context.config.config_file_name is not None:
    fileConfig(context.config.config_file_name)

if context.is_offline_mode():
    raise SystemExit("Offline mode (--sql) is not set up in this project.")

with engine.connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
