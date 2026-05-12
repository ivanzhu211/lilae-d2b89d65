from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.config import get_settings
from app.core.database import get_db
from app.schemas.auth import LoginRequest, TokenResponse, UserInfo
from app.services.auth import authenticate_user, issue_token


router = APIRouter()
settings = get_settings()


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)) -> TokenResponse:
    user = authenticate_user(db, payload.username, payload.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = issue_token(user)
    return TokenResponse(access_token=token, expires_in_minutes=settings.access_token_minutes)


@router.get("/me", response_model=UserInfo)
def me(user=Depends(get_current_user)) -> UserInfo:
    return UserInfo(id=user.id, username=user.username, role=user.role.value)

