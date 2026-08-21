"""Unit tests for TaskService against an in-memory SQLite database."""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.models import Base
from app.services.task_service import TaskNotFound, TaskService


@pytest.fixture()
def session():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    yield sessionmaker(bind=engine)()
    Base.metadata.drop_all(engine)


def test_create_task_strips_whitespace(session):
    task = TaskService(session).create_task("  write tests  ", "  and mean it ")
    assert task.title == "write tests"
    assert task.description == "and mean it"


def test_list_hides_completed_by_default(session):
    service = TaskService(session)
    kept = service.create_task("open")
    done = service.create_task("closed")
    service.complete_task(done.id)

    assert [t.id for t in service.list_tasks()] == [kept.id]
    assert {t.id for t in service.list_tasks(include_done=True)} == {kept.id, done.id}


def test_completing_twice_is_a_no_op(session):
    service = TaskService(session)
    task = service.create_task("ship it")
    service.complete_task(task.id)
    assert service.complete_task(task.id).done is True


def test_missing_task_raises(session):
    with pytest.raises(TaskNotFound):
        TaskService(session).complete_task(4242)
