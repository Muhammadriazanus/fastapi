from sqlalchemy import Column, Integer, String, DateTime,Boolean
from src.utils.db import Base

class Task_modal(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title_name = Column(String)
    description = Column(String)
    is_completed = Column(Boolean, default=False)


