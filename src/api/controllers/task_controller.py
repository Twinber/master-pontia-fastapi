from fastapi import HTTPException, status

from domain.task import Task
from schemas.task_create import TaskCreate
from services.task_manager import TaskManager


class TaskController:
    def __init__(self, task_manager: TaskManager):
        self._task_manager = task_manager

    def create(self, payload: TaskCreate) -> Task:
        try:
            return self._task_manager.create_task(payload)
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def get_by_id(self, task_id: str) -> Task:
        task = self._task_manager.get_task(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        return task

    def complete(self, task_id: str) -> Task:
        task = self._task_manager.complete_task(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        return task

    def get_expired(self) -> list[Task]:
        return self._task_manager.get_expired_tasks()

    def get_all(self) -> list[Task]:
        return self._task_manager.get_all()

    def delete_by_id(self, task_id) -> Task:
        task = self._task_manager.delete(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        return task

    def clean_all_tasks(self):
        return self._task_manager.clean_tasks()
