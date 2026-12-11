# uvicorn app.main:app --reload - запуск сервера
# python -m pytest - запуск тестов
# python backend/app/main.py - запуск терминал
# brew services start postgresql@15 - запуск сервера постгре
# cd ~/task-manager/frontend
# npm run dev - запуск фронтенд
# http://localhost:5173/ - front
# http://127.0.0.1:8000 - back

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.services.task_service import (
    create_task,
    add_task,
    get_tasks, 
    get_task_by_id, 
    delete_task_by_id, 
    update_task_by_id,
    update_task_status
)
from app.views.task import TaskCreate, TaskResponse, TaskStatusUpdate
from app.models.task import Task
from app.models.member import Member

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Task Manager API is running"}

@app.get("/tasks", response_model=list[TaskResponse])
def read_tasks(
    search: str | None = None, 
    priority: str | None = None,
    status: str | None = None,
    sort_order: str = "asc"
    ):
    return get_tasks(
        search=search, 
        priority=priority, 
        status=status, 
        sort_order=sort_order
        )

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def read_task(task_id: int):
    try:
        return get_task_by_id(task_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.post("/tasks", response_model=TaskResponse)
def create_new_task(task: TaskCreate):
    return add_task(task.title, task.priority)

@app.put("/tasks/{task_id}", response_model=TaskResponse)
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

@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task_status_route(
    task_id: int,
    task: TaskStatusUpdate
):
    try:
        return update_task_status(task_id, task.status)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
    
@app.delete("/tasks/{task_id}", response_model=TaskResponse)
def delete_existing_task(task_id: int):
    try:
        return delete_task_by_id(task_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
