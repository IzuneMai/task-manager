# uvicorn app.main:app --reload - запуск сервера
# python backend/app/main.py - запуск терминал

from fastapi import FastAPI, HTTPException
from app.services.task_service import (
    create_task,
    add_task,
    tasks,
    get_tasks, 
    get_task_index, 
    delete_task, 
    update_task
)
from app.views.task import TaskCreate

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Task Manager API is running"}

@app.get("/tasks")
def read_tasks():
    return get_tasks()

@app.get("/tasks/{task_index}")
def read_task(task_index: int):
    try:
        return get_task_index(task_index)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.post("/tasks")
def create_new_task(task: TaskCreate):
    return add_task(task.title, task.priority)

@app.put("/tasks/{task_index}")
def update_existing_task(task_index: int, task: TaskCreate):
    try:
        return update_task(
            task_index,
            task.title,
            task.priority
        )
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.delete("/tasls/{task_index}")
def delete_existing_task(task_index: int):
    try:
        return delete_task(task_index)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


task1 = create_task("Fix login bug", "High")
task2 = create_task("Update documentation", "Medium")
task3 = create_task("Write API tests", "Critical")

tasks.append(task1)
tasks.append(task2)
tasks.append(task3)
