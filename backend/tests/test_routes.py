"""API-level tests: status codes and payload shapes."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.models import Base
from app.db.session import get_session
from app.main import app


@pytest.fixture()
def client():
    # StaticPool + check_same_thread: an in-memory SQLite database belongs to its
    # CONNECTION, and TestClient serves requests on another thread. Without both,
    # create_all() and the request handler get two different empty databases.
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine)

    def override():
        session = TestingSession()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_session] = override
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_health_is_cheap_and_green(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_create_then_list(client):
    created = client.post("/api/tasks", json={"title": "buy milk"})
    assert created.status_code == 201
    assert [t["title"] for t in client.get("/api/tasks").json()] == ["buy milk"]


def test_completing_an_unknown_task_is_404(client):
    assert client.post("/api/tasks/999/complete").status_code == 404
