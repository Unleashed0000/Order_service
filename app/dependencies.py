"""Database dependency for FastAPI routes."""

from .database import SessionLocal


def get_db():
    """Get database session. Closes connection after request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
