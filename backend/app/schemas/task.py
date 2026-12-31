import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class StepCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    min_minutes: int = Field(default=0, ge=0, le=1440)


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    difficulty: int = Field(ge=1, le=5)
    steps: list[StepCreate] = Field(min_length=1)


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    difficulty: int | None = Field(default=None, ge=1, le=5)
    steps: list[StepCreate] | None = Field(default=None, min_length=1)   


class StepOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    step_number: int
    title: str
    min_minutes: int
    status: str
    started_at: datetime | None
    completed_at: datetime | None


class TaskSummary(BaseModel):          
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    title: str
    description: str | None
    difficulty: int
    status: str
    created_at: datetime
    started_at: datetime | None
    completed_at: datetime | None


class TaskOut(TaskSummary):
    steps: list[StepOut]