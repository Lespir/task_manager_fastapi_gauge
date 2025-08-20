from uuid import UUID
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from . import crud, models
from .database import SessionLocal, engine, get_db

# Создаем таблицы в базе данных при запуске
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API with PostgreSQL",
    description="API для управления задачами с хранением данных в PostgreSQL.",
    version="2.0.0"
)

@app.post("/tasks/", response_model=models.TaskInDB, status_code=status.HTTP_201_CREATED)
def create_task(task: models.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db=db, task=task)

@app.get("/tasks/", response_model=list[models.TaskInDB])
def read_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tasks = crud.get_tasks(db, skip=skip, limit=limit)
    return tasks

@app.get("/tasks/{task_uuid}", response_model=models.TaskInDB)
def read_task(task_uuid: UUID, db: Session = Depends(get_db)):
    db_task = crud.get_task(db, task_uuid=task_uuid)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

@app.patch("/tasks/{task_uuid}", response_model=models.TaskInDB)
def update_task(task_uuid: UUID, task_update: models.TaskUpdate, db: Session = Depends(get_db)):
    db_task = crud.update_task(db, task_uuid=task_uuid, task_update=task_update)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

@app.delete("/tasks/{task_uuid}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_uuid: UUID, db: Session = Depends(get_db)):
    db_task = crud.delete_task(db, task_uuid=task_uuid)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return
