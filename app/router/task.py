from app.repository.taskRespository import create_task ,get_task_by_id ,read_task,delete_task
from app.schema.task import TaskRead ,TaskCreate
from fastapi import APIRouter,HTTPException,status ,Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from typing import List
router=APIRouter()

@router.post("/taskcreate",response_model=TaskRead)
def add_new_task(task_in: TaskCreate, db: Session = Depends(get_db)):
    return create_task(db=db,task_in=task_in)

@router.get("/gettaskbyid/{task_id}", response_model=TaskRead)
# 1. 'task_id' must match the name in the @router path decorator
def get_task_id(task_id: int, db: Session = Depends(get_db)):
    
    # 2. Pass 'task_id' into your repository function
    task = get_task_by_id(db, get_by_id=task_id)
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Task not found"
        )
    return task

@router.get("/altask",response_model=List[TaskRead])
def get_all_tsk(db:Session=Depends(get_db)):
    return read_task(db)

@router.post("/deleteTask/{task_id}")
def remove_task(task_id:int,db:Session=Depends(get_db)):
    task=delete_task(db,delete_tasks=task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Task not found"
        )
    return task
