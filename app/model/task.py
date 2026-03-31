from sqlalchemy import String,Column,Integer
from app.db.session import Base


class Tasks(Base):
    __tablename__="tasks"

    id=Column(Integer,index=True,primary_key=True)
    task=Column(String,nullable=False)
    