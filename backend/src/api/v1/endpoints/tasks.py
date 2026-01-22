from fastapi import APIRouter, status, Depends, HTTPException
from uuid import UUID
from typing import List
from sqlmodel import Session, select

from ...db.database import get_session
from ...models.task import Task
from ...models.user import User
from ...api.schemas.task import TaskCreate, TaskRead

router = APIRouter()

@router.post("/users/{user_id}/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task_for_user(
    user_id: UUID,
    task_data: TaskCreate,
    db: Session = Depends(get_session)
):
    """
    Create a new task for a specific user.

    This endpoint creates a new task associated with the provided user ID.
    The task details are specified in the request body.
    """
    # Verify user exists (ensuring strict isolation)
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # 1. Create the Task object from the incoming data
    new_task = Task.from_orm(task_data)
    
    # 2. Explicitly link the task to the user from the URL
    new_task.user_id = user_id

    # 3. Add it to the database 'session'
    db.add(new_task)
    
    # 4. Save it to Neon (This is where it hits the table you just created!)
    db.commit()
    
    # 5. Refresh to get the generated ID and other defaults
    db.refresh(new_task)
    
    return new_task

@router.get("/users/{user_id}/tasks", response_model=List[TaskRead])
def get_tasks_for_user(
    user_id: UUID,
    db: Session = Depends(get_session)
):
    """
    Get all tasks for a specific user.

    Ensures that tasks are only returned for the user specified in the path.
    """
    # First, verify the user exists.
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # This is the critical security step:
    # The query is filtered by the user_id from the path.
    tasks = db.exec(select(Task).where(Task.user_id == user_id)).all()
    
    return tasks
