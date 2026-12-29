import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://speky:speky_dev_password@db:5432/speky",
)

class Base(DeclarativeBase):
    pass

# Keep the connection pool small: one API process is enough for the MVP.
# This caps the usual pool at six database connections (4 + 2 overflow).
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
