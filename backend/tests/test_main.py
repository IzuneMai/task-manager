import pytest
from app.services.task_service import (
    create_task,
    add_task,
    update_task_by_id,
    update_task_status,
    delete_task_by_id,
    get_tasks,
    get_task_by_id
)
from app.database.connection import Base, test_engine
from app.models.task import Task
from app.models.member import Member
import app.services.task_service as task_service
from app.database.connection import TestSessionLocal
from app.views.task import TaskCreate


@pytest.fixture(autouse=True)
def use_test_database(monkeypatch):
    monkeypatch.setattr(
        task_service,
        "SessionLocal",
        TestSessionLocal
    )

    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)
    
@pytest.fixture
def sample_tasks():
    return [
        {
            "title": "Fix login bug",
            "priority": "High"
        },
        {
            "title": "Update profile",
            "priority": "Medium"   
        }
    ]

@pytest.fixture
def clean_task():
    return [
        add_task("Fix login bug", "High"),
        add_task("Update profile", "Medium")
    ]

def test_sample_tasks(sample_tasks):
    assert len(sample_tasks) == 2
    assert sample_tasks[0]["title"] == "Fix login bug"

def test_update_task(clean_task):
    updated = update_task_by_id(
        clean_task[0].id,
        "Fix payment bug",
        "Critical"
    )

    assert updated.title == "Fix payment bug"
    assert updated.priority == "Critical"

def test_update_task_inavalid_index(clean_task):
    with pytest.raises(IndexError):
        update_task_by_id(10, "Fix password bug", "High")

def test_update_task_status(clean_task):
    updated = update_task_status(
        clean_task[0].id,
        "Completed"
    )

    assert updated.status == "Completed"
    assert updated.title == "Fix login bug"
    assert updated.priority == "High"

def test_update_task_status_invalid_id():
    with pytest.raises(IndexError):
        update_task_status(9999, "Completed")

def test_delete_task(clean_task):
    deleted = delete_task_by_id(clean_task[0].id)
    assert deleted.title == "Fix login bug"
    assert len(get_tasks()) == 1

def test_delete_task_invalid_index(clean_task):
    with pytest.raises(IndexError):
        delete_task_by_id(10)

def test_get_tasks(clean_task):
    get_task = get_tasks()
    assert len(get_task) == 2
    assert get_task[0].title == "Fix login bug"

def test_get_task_index(clean_task):
    task = get_task_by_id(clean_task[1].id)
    assert task.title == "Update profile"
    assert task.priority == "Medium"

def test_get_task_index_invalid_index():
    with pytest.raises(IndexError):
        get_task_by_id(9999)

def test_create_task():
    task = create_task("Fix login bug", "High")

    assert task["title"] == "Fix login bug"
    assert task["priority"] == "High"

def test_create_task_with_empty_title():
    with pytest.raises(ValueError):
        TaskCreate(title="", priority="High")    

def test_create_task_with_only_spaces():
    with pytest.raises(ValueError):
         TaskCreate(title="    ", priority="High")  

def test_create_task_with_invalid_priority():
    with pytest.raises(ValueError):
        create_task("Fix login bug", "Urgent")    

def test_add_task():
    task = add_task("Learn SQLAlchemy", "High")

    assert task.id is not None
    assert task.title == "Learn SQLAlchemy"
    assert task.priority == "High"

    