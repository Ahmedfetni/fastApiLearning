from fastapi import FastAPI, Body
import sechemas

# this is the tresting database 
fakeDatabase = {
    1: {'task': 'Clean Car'},
    2: {'task': 'write blog'},
    3: {'task': 'start a stram'},
}

app = FastAPI()

@app.get("/")
async def root():
    return {'message':'hello'}
@app.post("/")

def addItem(body = Body()):
   newId = len(fakeDatabase.keys()) + 1
   fakeDatabase[newId] = {"task":body['task']}
   return fakeDatabase

#@app.post("/")
#async def addItem(item: sechemas.Item):
#    newID = len(fakeDatabase.keys()) + 1
#
#     fakeDatabase[newID] = {"task": item.task}
#   return fakeDatabase


@app.get("/{id}")
async def getItem(id: int):
    return fakeDatabase[id]


@app.put("/{id}")

def updateItem(id: int, item:sechemas.Item):
    fakeDatabase[id]['task'] = item.task
    return fakeDatabase