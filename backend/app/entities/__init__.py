"""Entities: Python classes that map to database tables.

user.py is a finished example. To add another, create a file in this folder
with a class that inherits from app.database.Base, then import it below.
Otherwise Alembic won't see it when it generates a migration.
"""

from app.entities.user import User

__all__ = ["User"]
