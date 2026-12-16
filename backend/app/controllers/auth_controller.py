from fastapi import APIRouter, HTTPException
from app.services.user_service import create_user
from app.views.user import UserCreate, UserResponse

router = APIRouter()

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate):
    try:
        return create_user(user.email, user.password)
    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )
    