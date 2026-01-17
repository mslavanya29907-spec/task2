from sqlalchemy.orm import Session
from app.models.task import Task
from models.pydantic import TaskCreate

def create_task(db: Session, task: TaskCreate):
    new_task = Task(
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        priority=task.priority
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskUpdate

def update_task(db: Session, task_id: int, task_data: TaskUpdate, user_id: int):
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()

    if not task:
        return None

    db.commit()
    db.refresh(task)
    return task

from sqlalchemy.orm import Session
from app.models.task import Task

def delete_task(db: Session, task_id: int, user_id: int):
    task = db.query(Task).filter(Task.id == task_id,Task.user_id == user_id).first()

    if not task:
        return False

    db.delete(task)
    db.commit()
    return True
