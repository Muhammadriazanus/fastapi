from pydantic import BaseModel

class TaskSchema(BaseModel):
    title_name : str
    description : str
    is_completed : bool = False


class TaskResponseSchema(BaseModel):
    id :int
    title_name : str
    description : str
    is_completed : bool = False


