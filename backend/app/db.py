import os

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://speky:speky_dev_password@db:5432/speky",
)


class Base(DeclarativeBase):
    pass


if DATABASE_URL.startswith("sqlite"):
    # SQLite is the low-memory option for a personal Linux laptop.
    # WAL allows readers while a write is in progress; writes remain serialized.
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False, "timeout": 10},
        pool_pre_ping=True,
        pool_size=2,
        max_overflow=0,
        pool_timeout=5,
    )

    @event.listens_for(engine, "connect")
    def configure_sqlite(dbapi_connection, _connection_record):
        cursor = dbapi_connection.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.execute("PRAGMA busy_timeout=10000")
            cursor.execute("PRAGMA journal_mode=WAL")
            cursor.execute("PRAGMA synchronous=NORMAL")
        finally:
            cursor.close()
else:
    # Small pool for the PostgreSQL deployment profile.
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True,
        pool_size=4,
        max_overflow=2,
        pool_timeout=5,
    )

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
