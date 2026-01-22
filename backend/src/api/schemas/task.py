import uuid
from typing import Optional, List
from sqlmodel import SQLModel
from src.models.task import Priority
from datetime import datetime

class TaskBase(SQLModel):
    title: str
    description: Optional[str] = None
    priority: Optional[Priority] = Priority.MEDIUM
    tags: Optional[List[str]] = None
    due_date: Optional[datetime] = None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None
    priority: Optional[Priority] = None
    tags: Optional[List[str]] = None
    due_date: Optional[datetime] = None

class TaskRead(TaskBase):
    id: uuid.UUID
    is_completed: bool
    user_id: uuid.UUID
