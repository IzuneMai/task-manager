from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://izune_mai@/task_manager?host=/tmp&port=5432"
TEST_DATABASE_URL = "postgresql+psycopg2://izune_mai@/task_manager_test?host=/tmp&port=5432"

engine = create_engine(DATABASE_URL)
test_engine = create_engine(TEST_DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

#бд для тестов
TestSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)

Base = declarative_base()

from app.models.user import User
from app.models.workspace import Workspace
from app.models.workspace_member import WorkspaceMember