from uuid import UUID
from sqlalchemy.orm import Session

from . import models


def get_task(db: Session, task_uuid: UUID):
    return db.query(models.Task).filter(models.Task.uuid == task_uuid).first()


def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Task).offset(skip).limit(limit).all()


def create_task(db: Session, task: models.TaskCreate):
    db_task = models.Task(**task.model_dump())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def update_task(db: Session, task_uuid: UUID, task_update: models.TaskUpdate):
    db_task = get_task(db, task_uuid)
    if not db_task:
        return None
    
    update_data = task_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_task, key, value)
    
    db.commit()
    db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_uuid: UUID):
    db_task = get_task(db, task_uuid)
    if not db_task:
        return None
    
    db.delete(db_task)
    db.commit()
    return db_task
