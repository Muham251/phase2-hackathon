import os
from sqlmodel import create_engine, Session
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("No DATABASE_URL environment variable set")

# The `echo=True` flag will print all SQL statements executed by the engine.
# This is useful for debugging but can be verbose in production.
engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    """
    Dependency to get a database session.
    Ensures that the session is properly closed after the request is finished.
    """
    with Session(engine) as session:
        yield session
