from fastapi import APIRouter, HTTPException
from app.services.user_service import create_user
from app.views.user import UserCreate, UserResponse, TokenResponse
from app.services.user_service import authenticate_user
from app.services.token_service import create_access_token

router = APIRouter(tags=["Authenticate"])

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate):
    try:
        return create_user(user.email, user.password)
    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

@router.post("/login", response_model=TokenResponse)
def login(user: UserCreate):
    authenticated_user = authenticate_user(
        user.email,
        user.password
    )

    if authenticated_user is None:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )

    access_token = create_access_token({"sub": str(authenticated_user.id)})

    return{
        "access_token": access_token,
        "token_type": "bearer"
    }