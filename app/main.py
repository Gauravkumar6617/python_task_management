from fastapi import FastAPI
from app.router import task
from app.db.session import Base, engine

# 1. Create tables in the database 
# Note the '.metadata' and '.create_all'
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

# 2. Include your routers
app.include_router(task.router)