from typing import Generator
import uuid
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from pydantic import ValidationError
from sqlmodel import Session

from src.core.config import settings
from src.db.database import get_session
from src.models.user import User
from src.api.schemas.user import TokenData
from src.core.security import ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def get_current_user(
    session: Session = Depends(get_session), token: str = Depends(oauth2_scheme)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(
            token, settings.BETTER_AUTH_SECRET, algorithms=[ALGORITHM]
        )
        token_data = TokenData(user_id=payload.get("sub"))
    except (jwt.JWTError, ValidationError):
        raise credentials_exception
    user = session.get(User, uuid.UUID(str(token_data.user_id)))
    if not user:
        raise credentials_exception
    return user

def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user")
    return current_user

def verify_user_ownership(path_user_id: uuid.UUID, current_user: User = Depends(get_current_active_user)) -> User:
    if str(path_user_id) != str(current_user.id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return current_user
