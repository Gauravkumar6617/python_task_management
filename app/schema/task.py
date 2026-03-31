from pydantic import BaseModel
from typing import Optional

class TaskBase(BaseModel):
    task:str

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    task:Optional[str]=None

class TaskRead(TaskBase):
    id:int

    class conifg:
        from_attributes=True