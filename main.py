from fastapi import FastAPI
from src.utils.db import Base , engine
# from src.task.modal import Task_modal
from src.task.router import task_routes

Base.metadata.create_all(engine)

app = FastAPI(title='My FastAPI App')
app.include_router(task_routes)
