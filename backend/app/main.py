# uvicorn app.main:app --reload - запуск сервера
# python backend/app/main.py - запуск терминал
# brew services start postgresql@15 - запуск сервера постгрес

from fastapi import FastAPI, HTTPException
from app.services.task_service import (
    create_task,
    add_task,
    tasks,
    get_tasks, 
    get_task_by_id, 
    delete_task_by_id, 
    update_task_by_id
)
from app.views.task import TaskCreate
from app.models.task import Task
from app.models.member import Member

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Task Manager API is running"}

@app.get("/tasks")
def read_tasks():
    return get_tasks()

@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    try:
        return get_task_by_id(task_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.post("/tasks")
def create_new_task(task: TaskCreate):
    return add_task(task.title, task.priority)

@app.put("/tasks/{task_id}")
def update_existing_task(task_id: int, task: TaskCreate):
    try:
        return update_task_by_id(
            task_id,
            task.title,
            task.priority
        )
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.delete("/tasls/{task_id}")
def delete_existing_task(task_id: int):
    try:
        return delete_task_by_id(task_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
