import pytest

from app.main import app
from app.core.auth import get_current_user
from app.database.connection import Base, test_engine, TestSessionLocal
from app.models.task import Task
from app.models.member import Member
from types import SimpleNamespace

import app.services.task_service as task_service
import app.services.member_service as member_service
import app.services.user_service as user_service
import app.core.auth as auth

test_user = SimpleNamespace(
    id = 1,
    email = "test@example.com"
)
@pytest.fixture(autouse=True)
def override_auth():
    app.dependency_overrides[get_current_user] = lambda: test_user

    yield

    app.dependency_overrides.clear()

@pytest.fixture(autouse=True)
def use_test_database(monkeypatch):
    monkeypatch.setattr(
        task_service,
        "SessionLocal",
        TestSessionLocal
    )

    monkeypatch.setattr(
        member_service,
        "SessionLocal",
        TestSessionLocal
    )

    monkeypatch.setattr(
        user_service,
        "SessionLocal",
        TestSessionLocal
    )

    monkeypatch.setattr(
        auth,
        "SessionLocal",
        TestSessionLocal
    )
    
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)
