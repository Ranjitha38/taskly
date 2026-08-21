"""Task business rules.

The only place that decides what a task may do. Routes translate HTTP to calls
here; the ORM below only stores what this layer has already decided is valid.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Task


class TaskNotFound(Exception):
    """Raised when an operation names a task id that does not exist."""


class TaskService:
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_tasks(self, *, include_done: bool = False) -> list[Task]:
        """Open tasks, newest first. Completed ones are hidden unless asked for —
        a finished task is history, and history belongs behind a flag."""
        stmt = select(Task).order_by(Task.id.desc())
        if not include_done:
            stmt = stmt.where(Task.done.is_(False))
        return list(self._session.execute(stmt).scalars().all())

    def create_task(self, title: str, description: str = "") -> Task:
        task = Task(title=title.strip(), description=description.strip(), done=False)
        self._session.add(task)
        self._session.commit()
        self._session.refresh(task)
        return task

    def complete_task(self, task_id: int) -> Task:
        """Idempotent: completing an already-done task is a no-op, not an error.
        The caller is asking for a state, not for a transition."""
        task = self._get(task_id)
        if not task.done:
            task.done = True
            self._session.commit()
            self._session.refresh(task)
        return task

    def delete_task(self, task_id: int) -> None:
        self._session.delete(self._get(task_id))
        self._session.commit()

    def _get(self, task_id: int) -> Task:
        task = self._session.get(Task, task_id)
        if task is None:
            raise TaskNotFound(task_id)
        return task
