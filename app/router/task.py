from app.repository.taskRespository import create_task
from app.schema.task import TaskRead ,TaskCreate
from fastapi import APIRouter,HTTPException,status ,Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
router=APIRouter()

@router.post("/taskcreate",response_model=TaskRead)
def add_new_task(task_in: TaskCreate, db: Session = Depends(get_db)):
    return create_task(db=db,task_in=task_in)