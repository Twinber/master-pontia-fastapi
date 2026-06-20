from fastapi import FastAPI

from api.controllers.task_controller import TaskController
from api.routers.tasks_router import create_task_router
from services.task_manager import TaskManager
from storage.memory_storage import MemoryStorage

app = FastAPI(title="Task Management API", version="1.0.0")

storage_instance = MemoryStorage()
task_manager = TaskManager(storage=storage_instance)
task_controller = TaskController(task_manager)
tasks_router = create_task_router(task_controller)

app.include_router(tasks_router)

@app.get("/", tags=["Task Management API"])
def root():
    return {"message": "Task Management API"}
