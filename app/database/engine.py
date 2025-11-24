import os

from sqlmodel import create_engine, SQLModel

engine = create_engine(os.getenv("DATABASE_ENGINE"), pool_size=10)

def create_db():
    SQLModel.metadata.create_all(engine)

def check_db_available():
    try:
        engine.connect()
        return True
    except Exception:
        return False
