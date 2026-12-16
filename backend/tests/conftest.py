import pytest

from app.database.connection import Base, test_engine, TestSessionLocal
from app.models.task import Task
from app.models.member import Member

import app.services.task_service as task_service
import app.services.member_service as member_service
import app.services.user_service as user_service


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
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)
