from pydantic import BaseModel, Field, field_validator

class MemberCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value:str):
        if not value.strip():
            raise ValueError("Member name cannot be empty")
        return value

class MemberResponse(BaseModel):
    id: int
    name: str