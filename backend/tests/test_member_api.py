from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_members():
    response = client.get("/members")

    assert response.status_code == 200
    assert response.json() == []

def test_create_member():
    response = client.post(
        "/members",
        json={"name": "Alex"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Alex"
    assert "id" in data

def test_get_member_by_id():
    create_response = client.post(
        "/members",
        json={"name": "Alex"}
    )

    member_id = create_response.json()["id"]
    response = client.get(f"/members/{member_id}")

    assert response.status_code == 200
    assert response.json()["id"] == member_id
    assert response.json()["name"] == "Alex"

def test_get_member_not_found():
    response = client.get("/members/99999")

    assert response.status_code == 404

def test_update_member():
    create_response = client.post(
        "/members",
        json={"name": "Max"}
    )

    member_id = create_response.json()["id"]

    response = client.put(
        f"/members/{member_id}",
        json={"name": "Max"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == member_id
    assert data["name"] == "Max"

def test_update_member_not_found():
    response = client.put(
        "/members/9999",
        json={"name": "Max"}
    )

    assert response.status_code == 404

def test_delete_member():
    create_response = client.post(
        "/members",
        json={"name": "Alex"}
    )

    member_id = create_response.json()["id"]

    response = client.delete(f"/members/{member_id}")

    assert response.status_code == 200
    assert response.json()["id"] == member_id
    assert response.json()["name"] == "Alex"

    get_response = client.get(f"/members/{member_id}")

    assert get_response.status_code == 404

def test_delete_member_not_found():
    response = client.delete("/members/999999")

    assert response.status_code == 404

def test_create_member_empty_name():
    response = client.post(
        "/members",
        json={"name": ""}
    )

    assert response.status_code == 422

def test_create_member_only_spaces():
    response = client.post(
        "/members",
        json={"name": "    "}
    )

    assert response.status_code == 422
    