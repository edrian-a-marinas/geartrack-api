from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import COOKIE_NAME, get_current_user
from app.core.security import create_access_token
from app.core.settings import settings
from app.models import User
from app.schemas.auth import LoginRequest, UserResponse
from app.services.auth import login_user as _login_user, logout_user as _logout_user

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=UserResponse)
def login_user(data: LoginRequest, response: Response, db: Session = Depends(get_db)):
    try:
        user = _login_user(data, db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e)) from None

    response.set_cookie(
        key=COOKIE_NAME,
        value=create_access_token(user.id),
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        httponly=True,
        samesite="strict",
    )
    return user


@router.post("/logout")
def logout_user(response: Response):
    response.delete_cookie(COOKIE_NAME)
    _logout_user()
    return {"message": "Logged out successfully"}


@router.get("/me", response_model=UserResponse)
def me(current_user: User = Depends(get_current_user)):
    return current_user