from sqlalchemy import select
from app.database.connection import SessionLocal
from app.models.user import User
from app.core.security import hash_password, verify_password

def create_user(email: str, password: str):
    db = SessionLocal()

    existing_user = db.scalar(select(User).where(User.email == email))

    if existing_user:
        db.close()
        raise ValueError("Email already registered")
    hashed_password = hash_password(password)

    user = User(
        email=email,
        hashed_password=hashed_password
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()

    return user

def authenticate_user(email: str, password: str):
    db = SessionLocal()

    user = db.scalar(select(User).where(User.email == email))

    if user is None:
        db.close()
        return None
    
    if not verify_password(password, user.hashed_password):
        db.close()
        return None
    
    db.close()
    return user