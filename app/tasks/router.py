from fastapi import APIRouter, Depends, HTTPException, status
from .models import Task
from sqlalchemy.orm import Session
from ..users.service import get_db
from .schemas import TaskResponse
from .service import get_tasks,create_task,update_task,delete_task
from ..users.service import get_current_user
from ..users.models import User
from .schemas import TaskCreate, TaskUpdate

tasksRouter = APIRouter(
    prefix="/api",
    tags=["tasks"]
)

@tasksRouter.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if task is None or task.user_id != current_user.id::
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task, {"task_id": task_id}

@tasksRouter.get("/tasks", response_model=list[TaskResponse])
def get_all_tasks(status:str | None = None,
                  priority:str | None = None,
                  limit:int = 20,
                  search:str | None = None,
                  offset:int = 0, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return get_tasks(db=db, current_user=current_user)

@tasksRouter.post("/tasks", response_model=TaskResponse)
def create_new_task(task: TaskCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_task(db=db, task=task, current_user=current_user)

@tasksRouter.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_old_task(task: TaskUpdate, task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_update = update_task(db=db, task_id = task_id, task_data=task, current_user=current_user)
    return task_update, {"task_id": task_id}
    
@tasksRouter.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_old_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task_delete = delete_task(db=db, task_id = task_id, current_user=current_user)
    return task_delete, {"task_id": task_id}
