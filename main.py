from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}

@app.post("/message")
def message_user(name: str):
    return {"message": f"Hello, {name}"}
