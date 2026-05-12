from fastapi import APIRouter

from app.api.endpoints import admin, auth, content, conversations, health, learners, progress


api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(learners.router, prefix="/learners", tags=["learners"])
api_router.include_router(content.router, prefix="/content", tags=["content"])
api_router.include_router(conversations.router, prefix="/conversations", tags=["conversations"])
api_router.include_router(progress.router, prefix="/progress", tags=["progress"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])

