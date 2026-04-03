from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.auth_schema import UserCreate, UserLogin
from app.services.auth_service import create_user, authenticate_user
from app.core.dependencies import get_db
from app.core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


# SIGNUP
@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    try:
        new_user = create_user(
            db=db,
            username=user.username,
            password=user.password,
            role=user.role
        )

        return {"message": "User created successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


#  LOGIN
@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = authenticate_user(
        db=db,
        username=user.username,
        password=user.password
    )

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "sub": db_user.username,
        "user_id": db_user.id,
        "role": db_user.role
    })

    return {"access_token": token, "token_type": "bearer"}