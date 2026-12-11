from app.database.connection import SessionLocal
from app.models.task import Task
from sqlalchemy import select

def create_task(title, priority):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    if priority not in ["Low", "Medium", "High", "Critical"]:
        raise ValueError("Invalid task priority")

    return {
        "title": title,
        "priority": priority
    }

def add_task(title, priority):
    data = create_task(title, priority)
    db = SessionLocal()

    task = Task(
        title=title,
        priority=priority
    )
    db.add(task)
    db.commit()
    db.refresh(task)

    db.close()

    return task

def get_tasks(
        search:str | None = None, 
        priority: str | None = None,
        status: str | None = None,
        sort_order: str = "asc"
        ):
    db = SessionLocal()
    query = select(Task)
    if search:
        query = query.where(Task.title.contains(search))
    if priority:
        query = query.where(Task.priority == priority)
    if status:
        query = query.where(Task.status == status)

    if sort_order == "asc":
        query = query.order_by(Task.title)
    else:
        query = query.order_by(Task.title.desc())
    result = db.scalars(query).all()

    db.close()
    return result

def get_task_by_id(task_id):
    db = SessionLocal()
    task = db.scalars(
        select(Task).where(Task.id == task_id)
    ).first()

    db.close()

    if task is None:
        raise IndexError("Task not found")

    return task

def delete_task_by_id(task_id):
    db = SessionLocal()
    task = db.scalars(
            select(Task).where(Task.id == task_id)
        ).first()
    
    if task is None:
        db.close()
        raise IndexError("Task not found")
    
    db.delete(task)
    db.commit()
    db.close()
    return task


def update_task_by_id(task_id, title, priority):
    db = SessionLocal()
    task = db.scalars(
            select(Task).where(Task.id == task_id)
        ).first()
    
    if task is None:
        db.close()
        raise IndexError("Task not found")
    
    new_task = create_task(title, priority)
    task.title = new_task["title"]
    task.priority = new_task["priority"]

    db.commit()
    db.refresh(task)
    db.close()

    return task

def update_task_status(task_id, status):
    db = SessionLocal()
    task = db.scalars(
            select(Task).where(Task.id == task_id)
        ).first()
        
    if task is None:
        db.close()
        raise IndexError("Task not found")
    
    task.status = status

    db.commit()
    db.refresh(task)
    db.close()
    
    return task

def search_tasks(search):
    db = SessionLocal()
    query = select(Task).where(Task.title.contains(search))
    result = db.scalars(query).all()
    db.close()

    return result