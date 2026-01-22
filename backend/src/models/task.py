import uuid
from datetime import datetime, timezone
from typing import Optional, TYPE_CHECKING, List
from enum import Enum
from sqlmodel import Field, SQLModel, Relationship
from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy.types import JSON

if TYPE_CHECKING:
    from .user import User

class Priority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

class Task(SQLModel, table=True):
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(pgUUID(as_uuid=True), primary_key=True, index=True, nullable=False),
    )
    title: str = Field(index=True)
    description: Optional[str] = Field(default=None, index=True)
    is_completed: bool = Field(default=False)
    
    priority: Priority = Field(default=Priority.MEDIUM)
    tags: Optional[List[str]] = Field(default=None, sa_column=Column(JSON))
    due_date: Optional[datetime] = Field(default=None)

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)}
    )

    user_id: uuid.UUID = Field(
        sa_column=Column(pgUUID(as_uuid=True), ForeignKey("user.id"), index=True, nullable=False),
    )
    user: "User" = Relationship(back_populates="tasks")