from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from src.utils.settings import settings

Base = declarative_base()

engine = create_engine(
    url=settings.DB_CONNECTION,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DB_CONNECTION else {},
)
LocalSession = sessionmaker(bind=engine)
def get_db():
    session = LocalSession()
    try:
        yield session
    finally:  
        session.close()