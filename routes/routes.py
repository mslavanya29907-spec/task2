from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.pydantic import TaskCreate
from services.data import create_task

router = APIRouter()

@router.post("/")
def create_task_route(task: TaskCreate, db: Session = Depends()):
    return create_task(db, task)

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.task import TaskUpdate
from app.services.task_service import update_task


@router.put("tasks/{task_id}")
def update_task_route(task_id: int,task: TaskUpdate,user_id: int, db: Session = Depends(get_db)):
    updated_task = update_task(db, task_id, task, user_id)

    if not updated_task:
        return("Task not found")

    return updated_task



from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.services.task_service import delete_task


@router.delete("/{task_id}")
def delete_task_route(task_id: int,user_id: int,db: Session = Depends(get_db)):
    success = delete_task(db, task_id, user_id)

    if not success:
        return{"message":"Task not found"}

    return {"message": "Task deleted successfully"}
