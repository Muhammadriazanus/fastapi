from src.task.dto import TaskSchema
from sqlalchemy.orm import Session
from src.task.modal import Task_modal
from fastapi import HTTPException
def create_task(body: TaskSchema, db: Session):
    data = body.model_dump()
    new_task = Task_modal(title_name=data["title_name"], description=data["description"],is_completed=data["is_completed"])
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task
    # return {"status":"Task created successfully","data":new_task}
    # print("body=========>", data)
    # return {"status": "success",
    # "data": data
    # }


def get_task(db:Session):
    tasks = db.query(Task_modal).all()
    return tasks

def get_one_task(task_id:int, db:Session):
    one_task = db.query(Task_modal).filter(Task_modal.id == task_id).first()
    if not one_task:
        return HTTPException(status_code=404, detail="Task not found")
    return {"status":"success","data":one_task}


def update_task(task_id: int, body: TaskSchema, db: Session):
    one_task = db.query(Task_modal).filter(Task_modal.id == task_id).first()  # ✅ task_id is now int

    if not one_task:
        raise HTTPException(status_code=404, detail="Task not found")

    one_task.title_name = body.title_name
    one_task.description = body.description
    one_task.is_completed = body.is_completed
    db.add(one_task)
    db.commit()
    db.refresh(one_task)

    return one_task

def delete_task(task_id:int,db:Session):
    one_task = db.query(Task_modal).get(task_id)

    if not one_task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(one_task)
    db.commit()
    return None