from sqlmodel import create_engine, Session
from src.core.config import settings

# Create the database engine from the URL in the config
engine = create_engine(settings.DATABASE_URL, echo=True)

def get_session():
    """
    FastAPI dependency to get a database session.
    Yields a session and ensures it's closed after the request.
    """
    with Session(engine) as session:
        yield session
