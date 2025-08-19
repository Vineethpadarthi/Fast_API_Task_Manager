from typing import List
from .schemas import Task, TaskCreate

tasks: List[Task] = [{
  "title": "Finish FastAPI project",
  "description": "Complete all CRUD endpoints"
}
]
current_id = 1

def create_task(task_data: TaskCreate) -> Task:
    global current_id
    task = Task(id=current_id, **task_data.dict())
    tasks.append(task)
    current_id += 1
    return task

def get_tasks() -> List[Task]:
    return tasks

def get_task(task_id: int) -> Task:
    for task in tasks:
        if task.id == task_id:
            return task
    return None

def delete_task(task_id: int) -> bool:
    for i, task in enumerate(tasks):
        if task.id == task_id:
            del tasks[i]
            return True
    return False

def update_task(task_id: int, task_data: TaskCreate) -> Task:
    for task in tasks:
        if task.id == task_id:
            task.title = task_data.title
            task.description = task_data.description
            return task
    return None
