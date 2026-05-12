import json

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.core.config import get_settings
from app.models.user import LearnerProfile, Role, User
from app.schemas.learner import LearnerProfileResponse, LearnerProfileUpdate


router = APIRouter()
settings = get_settings()


@router.get("/me", response_model=LearnerProfileResponse)
def read_my_profile(user=Depends(get_current_user), db: Session = Depends(get_db)) -> LearnerProfileResponse:
    profile = db.scalar(select(LearnerProfile).where(LearnerProfile.user_id == user.id))
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found")
    return LearnerProfileResponse(
        user_id=user.id,
        username=user.username,
        role=user.role.value,
        cefr_level=profile.cefr_level,
        learning_goals=profile.learning_goals,
        availability=json.loads(profile.availability_json or "{}"),
        preferences=json.loads(profile.preferences_json or "{}"),
        custom_fields=json.loads(profile.custom_fields_json or "{}"),
        xp=profile.xp,
        streak_days=profile.streak_days,
        level=profile.level,
    )


@router.patch("/me", response_model=LearnerProfileResponse)
def update_my_profile(
    payload: LearnerProfileUpdate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
) -> LearnerProfileResponse:
    profile = db.scalar(select(LearnerProfile).where(LearnerProfile.user_id == user.id))
    if not profile:
        profile = LearnerProfile(user_id=user.id)
    if payload.cefr_level:
        profile.cefr_level = payload.cefr_level
    if payload.learning_goals is not None:
        profile.learning_goals = payload.learning_goals
    if payload.availability is not None:
        profile.availability_json = json.dumps(payload.availability)
    if payload.preferences is not None:
        profile.preferences_json = json.dumps(payload.preferences)
    if payload.custom_fields is not None:
        profile.custom_fields_json = json.dumps(payload.custom_fields)
    if payload.display_name is not None:
        profile.display_name_encrypted = payload.display_name
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return read_my_profile(user=user, db=db)


@router.get("/count")
def learner_count(db: Session = Depends(get_db), user=Depends(get_current_user)) -> dict[str, int]:
    if user.role not in {Role.content_admin, Role.system_admin}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
    total = db.scalar(select(func.count()).select_from(User).where(User.role == Role.learner)) or 0
    return {"learners": int(total), "capacity": settings.max_learners}

