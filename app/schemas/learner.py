from pydantic import BaseModel, Field


class LearnerProfileResponse(BaseModel):
    user_id: int
    username: str
    role: str
    cefr_level: str
    learning_goals: str
    availability: dict
    preferences: dict
    custom_fields: dict
    xp: int
    streak_days: int
    level: int


class LearnerProfileUpdate(BaseModel):
    cefr_level: str | None = None
    learning_goals: str | None = None
    availability: dict | None = None
    preferences: dict | None = None
    custom_fields: dict | None = None
    display_name: str | None = Field(default=None, max_length=128)

