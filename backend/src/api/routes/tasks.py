from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List, Optional
from uuid import UUID

from ...db.database import get_session
from ...models.task import Task
from ...models.user import User # Need to import User for the dependency
from ..schemas.task import TaskCreate, TaskRead
from ...api.dependencies import verify_user_ownership # Import the new dependency

router = APIRouter()

@router.post("/users/{user_id}/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task_for_user(
    user_id: UUID, # Keep user_id in path for dependency to check
    task_data: TaskCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(verify_user_ownership) # Add dependency
):
    # The verify_user_ownership already checks if user_id from path matches current_user.id
    # So we can safely use current_user.id for task creation.

    # 1. Create the Task object from the incoming data
    new_task = Task.from_orm(task_data)
    
    # 2. Explicitly link the task to the user from the URL
    new_task.user_id = current_user.id # Use current_user.id for better security/consistency

    # 3. Add it to the database 'session'
    session.add(new_task)
    
    # 4. Save it to Neon (This is where it hits the table you just created!)
    session.commit()
    
    # 5. Refresh to get the generated ID
    session.refresh(new_task)
    
    return new_task

@router.get("/users/{user_id}/tasks", response_model=List[TaskRead])
def read_tasks_for_user(
    user_id: UUID,
    session: Session = Depends(get_session),
    current_user: User = Depends(verify_user_ownership),
    is_completed: Optional[bool] = None,
    search: Optional[str] = None,
    sort_by: Optional[str] = None,
    sort_order: Optional[str] = "asc",
):
    query = select(Task).where(Task.user_id == current_user.id)

    if is_completed is not None:
        query = query.where(Task.is_completed == is_completed)

    if search:
        query = query.where(
            (Task.title.ilike(f"%{search}%")) |
            (Task.description.ilike(f"%{search}%"))
        )

    if sort_by:
        sort_column = getattr(Task, sort_by, None)
        if sort_column:
            if sort_order.lower() == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())

    return session.exec(query).all()