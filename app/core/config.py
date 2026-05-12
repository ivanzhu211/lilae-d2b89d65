from functools import lru_cache
import os


class Settings:
    app_name = "LinguaForge"
    database_url = os.getenv("DATABASE_URL", "sqlite:///./linguaforge.db")
    jwt_secret = os.getenv("JWT_SECRET", "dev-secret-key-change-me-please-32chars")
    jwt_algorithm = os.getenv("JWT_ALGORITHM", "HS256")
    access_token_minutes = int(os.getenv("ACCESS_TOKEN_MINUTES", "1440"))
    max_learners = 10


@lru_cache
def get_settings() -> Settings:
    return Settings()
