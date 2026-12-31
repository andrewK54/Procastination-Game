import uuid

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities import Task, TaskStep, User
from app.schemas.task import TaskCreate, TaskUpdate, StepCreate

def _new_steps(steps_in: list[StepCreate]) -> list[TaskStep]:
    return [
        TaskStep(
            step_number=i,
            title=s.title,
            min_minutes=s.min_minutes,
            status="available" if i == 1 else "locked",    
        )
        for i, s in enumerate(steps_in, start=1)
    ]

def _get_owned(db: Session, user: User, task_id: uuid.UUID, lock: bool = False) -> Task:
    stmt = select(Task).where(Task.id == task_id, Task.user_id == user.id)
    if lock:
        stmt = stmt.with_for_update()                      
    task = db.scalar(stmt)
    if task is None:                                       
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=f"Task {task_id} not found")
    return task



def create_task(db: Session, user: User, payload: TaskCreate) -> Task:
    task = Task(
        user_id=user.id,
        title=payload.title,
        description=payload.description,
        difficulty=payload.difficulty,
        steps=_new_steps(payload.steps),
    )
    db.add(task)
    db.commit()                                            
    db.refresh(task)
    return task

def list_tasks(db: Session, user: User) -> list[Task]:
    stmt = select(Task).where(Task.user_id == user.id).order_by(Task.created_at.desc())
    return list(db.scalars(stmt))

def get_task(db: Session, user: User, task_id:uuid.UUID) -> Task:
    return _get_owned(db, user, task_id)

def update_task(db: Session, user: User, task_id: uuid.UUID, payload: TaskUpdate) -> Task:
    task = _get_owned(db, user, task_id, lock=True)

    if any(step.started_at is not None for step in task.steps):
        raise HTTPException(
            status.HTTP_409_CONFLICT,
            detail="Task can't be edited once a step has started",
        )

    for field, value in payload.model_dump(exclude_unset=True, exclude={"steps"}).items():
        setattr(task, field, value)

    if payload.steps is not None:
        task.steps.clear()
        db.flush()                                         
        task.steps.extend(_new_steps(payload.steps))

    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, user: User, task_id: uuid.UUID) -> None:
    task = _get_owned(db, user, task_id)
    db.delete(task)                                        
    db.commit()