from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from exceptions import DatabaseError
from models import Base


class Database:
    """Handles SQLite database creation and session management."""

    def __init__(self, db_path: str | Path):
        self.db_path = Path(db_path)
        self.engine = create_engine(f"sqlite:///{self.db_path}")
        self.SessionLocal = sessionmaker(bind=self.engine)

    def create_tables(self) -> None:
        """Create all database tables, delete Existing."""
        try:
            Base.metadata.drop_all(self.engine)
            Base.metadata.create_all(self.engine)
        except SQLAlchemyError as exc:
            raise DatabaseError("Could not create database tables.") from exc

    def get_session(self) -> Session:
        """Return a new database session."""
        return self.SessionLocal()
    