from datetime import datetime
import uuid;

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    CheckConstraint,
    DateTime,
    func,
    ForeignKey,
    Index,
    UniqueConstraint,
    Text,

)

from app.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id : Mapped[uuid.UUID] = mapped_column(primary_key = True, default = uuid.uuid4)
    user_id : Mapped[uuid.UUID] = mapped_column(ForeignKey( "users.id", ondelete = "CASCADE"))
    title : Mapped[str]
    description: Mapped[str | None]
    difficulty: Mapped[int]
    status: Mapped[str] = mapped_column(default = "not_started", server_default = "not_started")
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    steps: Mapped[list["TaskStep"]] = relationship(
        back_populates="task",
        cascade="all, delete-orphan",
        passive_deletes=True,
        order_by="TaskStep.step_number"
        )
class TaskStep(Base):
    __tablename__ = "task_steps"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    task_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tasks.id", ondelete="CASCADE"))
    step_number: Mapped[int]
    title: Mapped[str]
    min_minutes: Mapped[int] = mapped_column(default = 0, server_default = "0") 
    status: Mapped[str] = mapped_column(default="locked", server_default="locked")
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    task: Mapped["Task"] = relationship(back_populates="steps")