from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 5},
)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Every entity inherits from this class."""


def get_db() -> Generator[Session, None, None]:
    """Give a request its own database session, and close it afterwards.

    Use it in a controller with: db: Session = Depends(get_db)
    Saving is not automatic: call db.commit() when your changes are ready.
    """
    with SessionLocal() as db:
        yield db
