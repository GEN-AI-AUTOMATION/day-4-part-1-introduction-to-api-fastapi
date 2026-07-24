from fastapi import FastAPI

app = FastAPI(
    title="My First FastAPI App",
    description="A simple API with a welcome message and greeting endpoints.",
    version="1.0.0",
)

@app.get("/")
def read_root():
    return {"message": "Welcome to my first FastAPI app!"}

@app.get("/greet/{name}")
def greet_name(name: str):
    return {"message": f"Hello, {name}!"}