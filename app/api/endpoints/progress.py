from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.schemas.progress import ProgressSummaryResponse, ReviewPlanRequest, ReviewPlanResponse
from app.services.progress import compute_review_plan, get_progress_summary


router = APIRouter()


@router.post("/review-plan", response_model=ReviewPlanResponse)
def review_plan(payload: ReviewPlanRequest, user=Depends(get_current_user)) -> ReviewPlanResponse:
    plan = compute_review_plan(payload.quality, payload.repetition, payload.ease_factor)
    return ReviewPlanResponse(**plan)


@router.get("/summary", response_model=ProgressSummaryResponse)
def summary(user=Depends(get_current_user), db: Session = Depends(get_db)) -> ProgressSummaryResponse:
    data = get_progress_summary(db, user.id)
    return ProgressSummaryResponse(**data)

