from pydantic import BaseModel


class ReviewPlanRequest(BaseModel):
    quality: int
    repetition: int = 0
    ease_factor: float = 2.5


class ReviewPlanResponse(BaseModel):
    interval_days: int
    ease_factor: float
    repetition: int
    next_review_in_days: int


class ProgressSummaryResponse(BaseModel):
    user_id: int
    xp_total: int
    streak_days: int
    level: int
    radar: dict

