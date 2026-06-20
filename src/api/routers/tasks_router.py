from fastapi import APIRouter, status

from api.controllers.task_controller import TaskController
from schemas.task_create import TaskCreate
from schemas.task_response import TaskResponse

def create_task_router(controller: TaskController) -> APIRouter:

    router = APIRouter(
        prefix="/tasks",
        tags=["Tasks"]
    )

    @router.get("", response_model=list[TaskResponse])
    def get_tasks():
        """Get all tasks"""
        return controller.get_all()

    @router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
    def create_task(payload: TaskCreate):
        """Add a new task"""
        return controller.create(payload)

    @router.get("/expired", response_model=list[TaskResponse])
    def get_expired_tasks():
        """Get expired tasks"""
        return controller.get_expired()

    @router.get("/clean")
    def clean_all_tasks():
        """Clean all tasks"""
        return controller.clean_all_tasks()

    @router.get("/{task_id}", response_model=TaskResponse)
    def get_task_by_id(task_id: str):
        """Get a task by ID"""
        return controller.get_by_id(task_id)

    @router.put("/{task_id}/complete", response_model=TaskResponse)
    def complete_task(task_id: str):
        """Complete a task"""
        return controller.complete(task_id)

    @router.delete("/{task_id}", response_model=TaskResponse)
    def delete_task_by_id(task_id: str):
        """Delete a task by ID"""
        return controller.delete_by_id(task_id)



    return router