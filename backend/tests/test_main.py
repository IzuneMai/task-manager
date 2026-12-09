import pytest
from app.main import create_task, update_task, delete_task, get_tasks, get_task_index, tasks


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
    tasks.clear()

    tasks.extend([
        create_task("Fix login bug","High"),
        create_task("Update profile","Medium")
    ])

    return tasks

def test_sample_tasks(sample_tasks):
    assert len(sample_tasks) == 2
    assert sample_tasks[0]["title"] == "Fix login bug"

def test_update_task(clean_task):
    updated = update_task(0, "Fix payment bug", "Critical")

    assert updated["title"] == "Fix payment bug"
    assert updated["priority"] == "Critical"

def test_delete_task(clean_task):
    deleted = delete_task(0)
    assert deleted["title"] == "Fix login bug"
    assert len(clean_task) == 1

def test_update_task_inavalid_index(clean_task):
    with pytest.raises(IndexError):
        update_task(10, "Fix password bug", "High")

def test_delete_task_invalid_index(clean_task):
    with pytest.raises(IndexError):
        delete_task(10)

def test_get_tasks(clean_task):
    get_task = get_tasks()
    assert len(get_task) == 2
    assert get_task[0]["title"] == "Fix login bug"

def test_get_task_index(clean_task):
    task = get_task_index(1)
    assert task["title"] == "Update profile"
    assert task["priority"] == "Medium"

def test_get_task_index_invalid_index(clean_task):
    with pytest.raises(IndexError):
        get_task_index(10)


#----------------------------------------
def test_create_task():
    task = create_task("Fix login bug", "High")

    assert task["title"] == "Fix login bug"
    assert task["priority"] == "High"

def test_create_task_with_empty_title():
    with pytest.raises(ValueError):
        create_task("", "High")    

def test_create_task_with_invalid_priority():
    with pytest.raises(ValueError):
        create_task("Fix login bug", "Urgent")    