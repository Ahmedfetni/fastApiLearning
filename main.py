from fastapi import FastAPI, Body
import sechemas
import models 
from database import Base, engine, get_session
from fastapi import FastAPI, Body, Depends
from sqlalchemy.orm import Session


app = FastAPI()

#@app.get("/")
#async def root():
#    return {'message':'hello'}
@app.get("/")
def getItems(session: Session = Depends(get_session)):
    items = session.query(models.Item).all()
    return items

@app.post("/")
def addItem(item:sechemas.Item, session = Depends(get_session)):
    item = models.Item(task = item.task)
    session.add(item)
    session.commit()
    session.refresh(item)
    return f"{item}"

#@app.post("/")
#async def addItem(item: sechemas.Item):
#    newID = len(fakeDatabase.keys()) + 1
#
#     fakeDatabase[newID] = {"task": item.task}
#   return fakeDatabase

