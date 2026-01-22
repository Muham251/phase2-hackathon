from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn # Not used in the snippet, but good to include if it was meant to be used for validation
from typing import Optional # Not used in the snippet

class Settings(BaseSettings):
    # App Config
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    TESTING: bool = False
    
    # Security
    BETTER_AUTH_SECRET: str
    
    # Database
    DATABASE_URL: str # Changed from PostgresDsn to str to match .env literal content, it can be parsed later

    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

# Ensure DATABASE_URL is correctly formatted for SQLAlchemy/Alembic - this logic was in env.py, but better here
if settings.DATABASE_URL.startswith("postgres://"):
    settings.DATABASE_URL = settings.DATABASE_URL.replace("postgres://", "postgresql://", 1)