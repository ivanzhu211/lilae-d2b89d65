from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.routes import api_router
from app.core.database import init_db
from app.services.seed import seed_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    seed_database()
    yield


app = FastAPI(title="LinguaForge", version="0.1.0", lifespan=lifespan)
app.include_router(api_router)


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "LinguaForge", "status": "ready"}

