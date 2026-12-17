# uvicorn app.main:app --reload - запуск сервера
# python -m pytest - запуск тестов
# python backend/app/main.py - запуск терминал
# brew services start postgresql@15 - запуск сервера постгре
# cd ~/task-manager/frontend
# npm run dev - запуск фронтенд
# http://localhost:5173/ - front
# http://127.0.0.1:8000 - back

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.services.task_service import (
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
from app.views.member import MemberCreate, MemberResponse
from app.services.member_service import (
    create_member,
    get_members,
    get_member_by_id,
    update_member_by_id,
    delete_member_by_id
)
from app.controllers.auth_controller import router as auth_router
from app.core.auth import get_current_user
from app.controllers.workspace_controller import router as workspace_router

app = FastAPI()

app.include_router(auth_router, prefix="/auth")
app.include_router(workspace_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Tasks
@app.get("/")
def home():
    return {"message": "Task Manager API is running"}

@app.get("/tasks", response_model=list[TaskResponse])
def read_tasks(
    search: str | None = None, 
    priority: str | None = None,
    status: str | None = None,
    sort_order: str = "asc",
    current_user = Depends(get_current_user)
    ):
    return get_tasks(
        search=search, 
        priority=priority, 
        status=status, 
        sort_order=sort_order
        )

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def read_task(task_id: int, current_user = Depends(get_current_user)):
    try:
        return get_task_by_id(task_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.post("/tasks", response_model=TaskResponse)
def create_new_task(task: TaskCreate, current_user = Depends(get_current_user)):
    return add_task(task.title, task.priority)

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_existing_task(task_id: int, 
    task: TaskCreate, 
    current_user = Depends(get_current_user)
):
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
    task: TaskStatusUpdate,
    current_user = Depends(get_current_user)
):
    try:
        return update_task_status(task_id, task.status)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
    
@app.delete("/tasks/{task_id}", response_model=TaskResponse)
def delete_existing_task(task_id: int, current_user = Depends(get_current_user)):
    try:
        return delete_task_by_id(task_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

#Members
@app.get("/members", response_model=list[MemberResponse])
def read_members(current_user = Depends(get_current_user)):
    return get_members()

@app.post("/members", response_model=MemberResponse)
def create_new_member(member: MemberCreate, current_user = Depends(get_current_user)):
    return create_member(member.name)

@app.delete("/members/{member_id}", response_model=MemberResponse)
def delete_member(member_id: int, current_user = Depends(get_current_user)):
    try:
        return delete_member_by_id(member_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.get("/members/{member_id}", response_model=MemberResponse)
def read_member(member_id: int, current_user = Depends(get_current_user)):
    try:
        return get_member_by_id(member_id)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@app.put("/members/{member_id}", response_model=MemberResponse)
def update_member(
    member_id: int, 
    member: MemberCreate, 
    current_user = Depends(get_current_user)
):
    try:
        return update_member_by_id(member_id, member.name)
    except IndexError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )