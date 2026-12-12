from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []

def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "title": "Learn API testing",
            "priority": "High"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Learn API testing"
    assert data["priority"] == "High"
    assert data["status"] == "To Do" 

def test_get_task_by_id():
    create_response = client.post(
        "/tasks",
        json={
            "title": "Learn Python",
            "priority": "Medium"
        }
    )

    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Learn Python"
    assert response.json()["priority"] == "Medium"

def test_get_task_not_found():
    response = client.get("/tasks/999999")
    assert response.status_code == 404


def test_update_task():
    create_response = client.post(
        "/tasks",
        json={
            "title": "Old title",
            "priority": "Low"
        }
    )

    task_id = create_response.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "New title",
            "priority": "Critical"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == task_id
    assert data["title"] == "New title"
    assert data["priority"] == "Critical"

def test_update_task_not_found():
    response = client.put(
        "/tasks/99999",
        json={
            "title": "New title",
            "priority": "High"
        }
    )

    assert response.status_code == 404

def test_update_task_status():
    create_response = client.post(
        "/tasks",
        json={
            "title": "Learn FastAPI",
            "priority": "High"
        }
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": "Completed"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == task_id
    assert data["title"] == "Learn FastAPI"
    assert data["priority"] == "High"
    assert data["status"] == "Completed"

def test_update_status_not_found():
    response = client.patch(
        "/tasks/9999",
        json={"status": "Completed"}
    )

    assert response.status_code == 404

def test_delete_task():
    create_response = client.post(
        "/tasks",
        json={
            "title": "Task to delete",
            "priority": "Medium"
        }
    )

    task_id = create_response.json()["id"]
    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Task to delete"

    get_response = client.get(f"/tasks/{task_id}")

    assert get_response.status_code == 404

def test_delete_task_not_found():
    response = client.delete("/tasks/99999")

    assert response.status_code == 404

def test_search_tasks():
    client.post(
        "/tasks",
        json={"title": "Learn Python", "priority": "High"}
    )

    client.post(
        "/tasks",
        json={"title": "Learn Java", "priority": "Low"}
    )

    response = client.get("/tasks?search=Python")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Learn Python"    

def test_filter_tasks_by_priority():
    client.post(
        "/tasks",
        json={"title": "Task 1", "priority": "High"}
    )

    client.post(
        "/tasks",
        json={"title": "Task 2", "priority": "Low"}
    )

    client.post(
        "/tasks",
        json={"title": "Task 3", "priority": "High"}
    )

    response = client.get("/tasks?priority=High")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2

    for task in data:
        assert task["priority"] == "High"

def test_filter_tasks_by_status():
    client.post(
        "/tasks",
        json={"title": "Task 1", "priority": "High"}
    )

    client.post(
        "/tasks",
        json={"title": "Task 2", "priority": "Low"}
    )

    first_task = client.post(
        "/tasks",
        json={"title": "Task 1", "priority": "High"}
    )

    first_task_id = first_task.json()["id"]

    client.patch(
        f"/tasks/{first_task_id}",
        json={"status": "Completed"}
    )

    response = client.get("/tasks?status=Completed")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["status"] == "Completed"
    assert data[0]["title"] == "Task 1"

def test_filter_tasks_by_priority_and_status():
    first_task = client.post(
        "/tasks",
        json={"title": "Task 1", "priority": "High"}
    )

    second_task = client.post(
        "/tasks",
        json={"title": "Task 2", "priority": "High"}
    )

    client.post(
        "/tasks",
        json={"title": "Task 3", "priority": "Low"}
    )

    first_task_id = first_task.json()["id"]
    second_task_id = second_task.json()["id"]

    client.patch(
        f"/tasks/{first_task_id}",
        json={"status": "Completed"}
    )

    client.patch(
        f"/tasks/{second_task_id}",
        json={"status": "In Progress"}
    )

    response = client.get(
        "/tasks?priority=High&status=Completed"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Task 1"
    assert data[0]["priority"] == "High"
    assert data[0]["status"] == "Completed"

def test_sort_tasks_ascending():
    client.post(
        "/tasks",
        json={"title": "Python", "priority": "High"}
    )

    client.post(
        "/tasks",
        json={"title": "Java", "priority": "Low"}
    )

    client.post(
        "/tasks",
        json={"title": "C++", "priority": "Medium"}
    )

    response = client.get("/tasks?sort_order=asc")

    assert response.status_code == 200

    data = response.json()

    titles = [task["title"] for task in data]

    assert titles == ["C++", "Java", "Python"]

def test_sort_tasks_descending():
    client.post(
        "/tasks",
        json={"title": "Python", "priority": "High"}
    )

    client.post(
        "/tasks",
        json={"title": "Java", "priority": "Low"}
    )

    client.post(
        "/tasks",
        json={"title": "C++", "priority": "Medium"}
    )

    response = client.get("/tasks?sort_order=desc")

    assert response.status_code == 200

    data = response.json()

    titles = [task["title"] for task in data]

    assert titles == ["Python", "Java", "C++"]

def test_create_task_invalid_priority():
    response = client.post(
        "/tasks",
        json={
            "title": "Invalid task",
            "priority": "Urgent"
        }
    )

    assert response.status_code == 422