from fastapi import APIRouter,Depends,status
from src.utils.db import get_db
from src.task import controller
from src.task.dto import TaskSchema,TaskResponseSchema
from typing import List
task_routes = APIRouter(prefix="/tasks")

@task_routes.post("/create",response_model=TaskResponseSchema,status_code = status.HTTP_201_CREATED)
def create_task(body : TaskSchema,db=Depends(get_db)):
    data = body.model_dump()
    print("body=========>",data)
    return controller.create_task(body,db)

@task_routes.get("/get_all_tasks",response_model=list[TaskResponseSchema],status_code = status.HTTP_200_OK)
def get_task(db=Depends(get_db)):
    return controller.get_task(db)

@task_routes.put("/update_task/{task_id}",response_model=TaskResponseSchema,status_code = status.HTTP_201_CREATED)
def update_task(body: TaskSchema, task_id: int, db=Depends(get_db)):
    return controller.update_task(task_id=task_id, body=body, db=db)

@task_routes.delete("/delete_task/{task_id}",response_model=None,status_code = status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,db=Depends(get_db)):
    return controller.delete_task(task_id,db)