from sqlalchemy.orm import Session
from app.model.task import Tasks
from app.schema.task import TaskCreate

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

