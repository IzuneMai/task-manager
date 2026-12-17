from pydantic import BaseModel, Field, ConfigDict, field_validator, EmailStr

class WorkspaceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value:str):
        if not value.strip():
            raise ValueError("Workspace name cannot be empty")
        return value.strip()

class WorkspaceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_by: int

class WorkspaceMemberAdd(BaseModel):
    email: EmailStr