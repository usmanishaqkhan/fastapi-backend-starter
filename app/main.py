"""FastAPI application entry point.

Run with:  uvicorn app.main:app --reload
Docs at:   http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI

from . import models  # noqa: F401  (ensures tables are registered)
from .database import Base, engine
from .routers import auth, tasks

# For this sample, tables are created on startup.
# A production service would use Alembic migrations instead.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Backend Starter",
    description="Portfolio sample: JWT auth + MySQL + REST CRUD.",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}
