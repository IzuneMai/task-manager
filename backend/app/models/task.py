from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.connection import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    priority = Column(String(20), nullable=False)
    status = Column(String(30), nullable=False, default="To Do")
    assigned_member_id = Column(Integer, ForeignKey("members.id"), nullable=True)
    workspace_id = Column(Integer, ForeignKey("workspaces.id"), nullable=False)