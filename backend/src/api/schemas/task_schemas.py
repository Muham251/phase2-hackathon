import uuid
from typing import Optional
from sqlmodel import SQLModel

# Shared properties
class TaskBase(SQLModel):
    title: str
    description: Optional[str] = None

# Properties to receive on task creation
class TaskCreate(TaskBase):
    pass

# Properties to receive on task update
class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

# Properties to return to client
class TaskRead(TaskBase):
    id: int
    completed: bool
    user_id: uuid.UUID

# Properties stored in DB
class TaskInDB(TaskRead):
    pass