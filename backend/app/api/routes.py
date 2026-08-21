"""HTTP surface for tasks.

Thin by design: every route validates its input, delegates to the service layer,
and maps a domain error onto a status code. No business rules live here.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.services.task_service import TaskNotFound, TaskService

router = APIRouter()


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = ""


class TaskRead(BaseModel):
    id: int
    title: str
    description: str
    done: bool

    model_config = {"from_attributes": True}


@router.get("", response_model=list[TaskRead])
def list_tasks(include_done: bool = False, db: Session = Depends(get_session)):
    return TaskService(db).list_tasks(include_done=include_done)


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, db: Session = Depends(get_session)):
    return TaskService(db).create_task(payload.title, payload.description)


@router.post("/{task_id}/complete", response_model=TaskRead)
def complete_task(task_id: int, db: Session = Depends(get_session)):
    try:
        return TaskService(db).complete_task(task_id)
    except TaskNotFound:
        raise HTTPException(status_code=404, detail="task_not_found") from None


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_session)) -> None:
    try:
        TaskService(db).delete_task(task_id)
    except TaskNotFound:
        raise HTTPException(status_code=404, detail="task_not_found") from None
