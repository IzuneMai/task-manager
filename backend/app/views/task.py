from pydantic import BaseModel, Field, field_validator
from typing import Literal

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    priority: Literal["Low", "Medium", "High", "Critical"]

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str):
        if not value.strip():
            raise ValueError("Task title cannot be empty")
        return value

class TaskResponse(BaseModel):
    id : int
    title: str
    priority: str
    status: str
    assigned_member_id: int | None

class TaskStatusUpdate(BaseModel):
    status: Literal["To Do", "In Progress", "Completed"]