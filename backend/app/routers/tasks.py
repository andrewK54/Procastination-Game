import uuid

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.entities import User
from app.schemas.task import TaskCreate, TaskOut, TaskSummary, TaskUpdate
from app.services import task_service

router = APIRouter(tags=["Tasks"])

@router.post("/tasks", response_model=TaskOut)
def create_task(
    task_id: uuid.UUID,
    payload: TaskCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return task_service.create_task(db, user, payload)

@router.get("/tasks/{task_id}", response_model=TaskOut)
def get_task(
    task_id: uuid.UUID,
    db : Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return task_service.get_task(db, user, task_id)

@router.get("/tasks", response_model=list[TaskSummary])
def list_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    """All of the player's tasks, newest first."""
    return task_service.list_tasks(db, user)


@router.patch("/tasks/{task_id}", response_model=TaskOut)
def update_task(
    task_id: uuid.UUID,
    payload: TaskUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Edit a task or replace its steps. Locked once any step has started."""
    return task_service.update_task(db, user, task_id, payload)


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: uuid.UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    task_service.delete_task(db, user, task_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)