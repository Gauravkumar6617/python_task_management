from sqlalchemy.orm import Session
from app.model.task import Tasks
from app.schema.task import TaskCreate ,TaskRead

def create_task(db: Session, task_in: TaskCreate):
    # 1. Create the SQLAlchemy model instance
    # We unpack the Pydantic model into the SQLAlchemy model
    new_task = Tasks(
        task=task_in.task  # Mapping the Pydantic field to the DB column
    )
    
    # 2. Add to the session
    db.add(new_task)
    
    # 3. Commit the transaction to the database
    db.commit()
    
    # 4. Refresh to get the generated ID from the database
    db.refresh(new_task)
    
    return new_task

def read_task(db:Session ):
    return db.query(Tasks).all()

def get_task_by_id(db:Session,get_by_id:TaskRead):
    return db.query(Tasks).filter(get_by_id==Tasks.id).first()

def delete_task(db:Session,delete_tasks:int):
    # task= db.query(Tasks).filter(delete_tasks==Tasks.id)
    # if task:
    #   db.delete(task)
    #   db.commit()
    #   return True
    # return False

   task_instance = db.query(Tasks).filter(Tasks.id == delete_tasks).first()
   if task_instance:
        db.delete(task_instance)
        db.commit()
        return True
   return False

