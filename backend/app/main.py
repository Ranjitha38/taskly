"""Taskly API entry point.

Wires the FastAPI application: CORS for the SPA, the task router, and a health
probe the compose stack polls before marking the container ready.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router as task_router

app = FastAPI(title="Taskly", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_router, prefix="/api/tasks", tags=["tasks"])


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness probe. Deliberately does not touch the database: a slow query
    must not make the container look dead."""
    return {"status": "ok"}
