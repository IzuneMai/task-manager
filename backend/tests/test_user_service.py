import pytest
from app.services.user_service import create_user, authenticate_user
from app.models.user import User
from app.database.connection import TestSessionLocal
from sqlalchemy import select


def test_create_user():
    user = create_user(
        email="test@example.com",
        password="TestPAssword123"
    )

    db = TestSessionLocal()

    saved_user = db.scalar(
        select(User).where(User.email == "test@example.com")
    )

    assert saved_user is not None
    assert saved_user.hashed_password != "TestPassword123"
    assert user.hashed_password == saved_user.hashed_password

    db.close()

def test_create_user_with_existing_email():
    create_user(
    email="duplicate@example.com",
    password="TestPassword123"
    )

    with pytest.raises(ValueError):
        create_user(
            email="duplicate@example.com",
            password="AnotherPassword123"
        )

def test_authenticate_user():
    create_user(
        email="login@example.com",
        password="TestPassword123"
    )

    user = authenticate_user(
        email="login@example.com",
        password="TestPassword123"
    )

    assert user is not None
    assert user.email == "login@example.com"

def test_authenticate_user_wrong_password():
    create_user(
        email="wrongpass@example.com",
        password="TestPassword123"
    )

    user = authenticate_user(
        email="wrongpass@example.com",
        password="WrongPassword123"
    )

    assert user is None

def test_authenticate_user_not_found():
    user = authenticate_user(
        email="unknown@example.com",
        password="TestPassword123"
    )

    assert user is None