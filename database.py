from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
# thats the  sqlite engine 

engine = create_engine("sqlite:///todo.db")

# meta instant of the base 
Base = declarative_base()

SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    