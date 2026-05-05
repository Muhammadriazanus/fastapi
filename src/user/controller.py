from src.user.dto import UserSchema
from sqlalchemy.orm import Session
def register(body: UserSchema, db: Session):
    print(body)
    return {"status":"success","data":body}