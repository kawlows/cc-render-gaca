from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "haie fo sry l8"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}