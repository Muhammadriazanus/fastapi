from sqlaclhemy import Column, Integer, String , DateTime , Boolean
from src.utils.db import Base

class userModel (Base):
    __tablename__ = "users_table"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    username = Column(String,nullable=False)
    hash_passsword = Column(String,nullable=False)
    email = Column(String)

