from pydantic import BaseModel
from fastapi import FastAPI
from typing import List

class Task(BaseModel):
    title: str
    description: str = ""


app = FastAPI()

tasks: List[Task] = [
    Task(title="Buy groceries", description="Milk, eggs, bread"),
    Task(title="Read a book", description="Finish chapter 4 of Clean Code"),
    Task(title="Write FastAPI app", description="Add CRUD for tasks"),
    Task(title="Play Chess", description="Win the game against the computer"),
]

@app.get("/")
def read_root():
    return {"message": "FastAPI is running. Use /docs to explore, or /tasks/."}

@app.post("/tasks/")
def create_task(task: Task):
    tasks.append(task)
    return task

@app.get("/tasks/")
def get_tasks():
    return tasks
