import os
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import jwt
from src.core.config import settings

ALGORITHM = "HS256"

if settings.TESTING:
    def hash_password(password: str) -> str:
        return f"hashed_{password}"
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return f"hashed_{plain_password}" == hashed_password
else:
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    def hash_password(password: str) -> str:
        return pwd_context.hash(password)
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm=ALGORITHM)
