from uuid import UUID, uuid4
from pydantic import BaseModel, Field
from enum import Enum
from sqlalchemy import Column, String, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

from .database import Base

# SQLAlchemy Model
class Task(Base):
    __tablename__ = "tasks"

    uuid = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    title = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    status = Column(String, nullable=False, default="создано")


# Pydantic Models
class TaskStatus(str, Enum):
    CREATED = "создано"
    IN_PROGRESS = "в работе"
    COMPLETED = "завершено"

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="Название задачи")
    description: str | None = Field(None, max_length=500, description="Описание задачи")

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=100, description="Новое название задачи")
    description: str | None = Field(None, max_length=500, description="Новое описание задачи")
    status: TaskStatus | None = Field(None, description="Новый статус задачи")

class TaskInDB(TaskBase):
    uuid: UUID
    status: TaskStatus

    class Config:
        from_attributes = True
