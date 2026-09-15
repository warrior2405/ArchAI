"""
Database engine and session management.

Phase 0 note: PostgreSQL only, per the locked decision in the build plan
(Section 2.1) — no SQLite anywhere in this project. The UPP's JSONB/GIN
design and the generated columns in models.py both depend on Postgres-
specific features that don't exist in SQLite.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency — yields a session, always closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
