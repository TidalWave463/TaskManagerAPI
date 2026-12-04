from sqlalchemy.orm import Session
from sqlalchemy import select
from .models import Task
from .schemas import TaskCreate, TaskUpdate
from fastapi import HTTPException

def get_tasks(db: Session, 
              current_user: int,
              status:str | None = None,
                  priority:str | None = None,
                  limit:int = 10,
                  search:str | None = None,
                  offset:int = 0, 
                  ):
    stmt = select(Task).where(current_user.id == Task.user_id)

    if status:
        stmt = stmt.where(Task.status.ilike(priority))

    if priority:
        stmt = stmt.where(Task.priority.ilike(priority))

    if limit:
        stmt = stmt.limit(limit)

    if offset:
        stmt = stmt.offset(offset)

    if search:
        stmt = stmt.where(Task.title.ilike(f"%{search}%"))

    stmt = stmt.order_by(Task.id)

    return list(db.scalars(stmt).all())
    
def get_task(db: Session, task_id, current_user: int):
    stmt = select(Task).where(current_user.id == Task.user_id).order_by(Task.id) 
    task = db.scalars(stmt).first()
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task

def create_task(db: Session, task: TaskCreate, current_user:int):
    user_id = current_user.id
    db_task = Task(**task.model_dump(exclude={"user_id"}), user_id=user_id)
    
    try:
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
    except Exception:
        db.rollback()
        raise Exception
    
    return db_task

def update_task(db: Session, task_id: int, task_data: TaskUpdate, current_user:int):
    db_task = get_task(db, task_id, current_user)
    
    if db_task is None:
        return None
    
    changes = task_data.model_dump(exclude_unset=True)

    for field, value in changes.items():
        setattr(db_task, field, value)
        
    try:
        db.commit()
        db.refresh(db_task)
    except Exception:
        db.rollback()
        raise Exception
    
    return db_task

def delete_task(db: Session, task_id, current_user: int, status, ):
    db_task = get_task(db, task_id, current_user)

    if db_task is None:
        raise HTTPException (status_code=404)
    
    try:
        db.delete(db_task)
        db.commit()
    except Exception:
        db.rollback()
        raise Exception


    