import uuid
from typing import Optional
from sqlmodel import Field, SQLModel
from pydantic import EmailStr

# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True)

# Properties to receive via API on creation
class UserCreate(UserBase):
    password: str

# Properties to receive via API on update
class UserUpdate(SQLModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None

# Properties stored in DB
class UserInDB(UserBase):
    id: uuid.UUID
    hashed_password: str
    is_active: bool = True

# Properties to return via API
class UserRead(UserBase):
    id: uuid.UUID
    is_active: bool

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(SQLModel):
    user_id: Optional[uuid.UUID] = None
