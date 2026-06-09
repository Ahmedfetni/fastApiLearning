from fastapi import FastAPI

# this is the tresting database 
fakeDatabase = {
    1: {'task1': 'Clean Car'},
    2: {'task2': 'write blog'},
    3: {'tasl3': 'start a stram'},
}

app = FastAPI()

@app.get("//")
async def root():
    return {'message':'hello'}


@app.get("/{id}")
async def getItem(id: int):
    return fakeDatabase[id]

@app.post("/")
async def addItem(task: str):
    newID = len(fakeDatabase.keys()) + 1
    fakeDatabase[newID] = {"task": task}
    return fakeDatabase
