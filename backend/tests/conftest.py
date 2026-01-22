import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine, Session
from src.main import app
from src.db import database # Import the module for monkeypatching
from src.core.config import settings

# Use an in-memory SQLite for speed and total isolation
TEST_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})

@pytest.fixture(scope="function")
def session():
    """Provides a clean database session for every test."""
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.fixture(scope="function")
def client(session, monkeypatch):
    """Provides a TestClient with a patched session dependency."""
    def get_session_override():
        yield session

    # Set TESTING mode and auth secret directly on the settings object
    monkeypatch.setattr(settings, "TESTING", True)
    monkeypatch.setattr(settings, "BETTER_AUTH_SECRET", "test-secret")

    # Global patch: catches calls even outside of FastAPI's DI
    monkeypatch.setattr(database, "get_session", get_session_override)
    
    # FastAPI internal patch
    app.dependency_overrides[database.get_session] = get_session_override
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()