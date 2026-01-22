import uuid
from typing import List, TYPE_CHECKING
from sqlmodel import Field, SQLModel, Relationship
from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import UUID as pgUUID

if TYPE_CHECKING:
    from .task import Task

class User(SQLModel, table=True):
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(pgUUID(as_uuid=True), primary_key=True, index=True, nullable=False),
    )
    email: str = Field(unique=True, index=True, nullable=False)
    hashed_password: str = Field(nullable=False, index=False)
    is_active: bool = Field(default=True)

    tasks: List["Task"] = Relationship(back_populates="user")
