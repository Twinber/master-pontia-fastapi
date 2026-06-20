from datetime import datetime
from typing import Optional

from src.domain.task import Task
from src.schemas.task_create import TaskCreate
from src.storage.base_storage import BaseStorage


class TaskManager:
    """Service for manage tasks"""

    def __init__(self, storage: BaseStorage):
        self._storage = storage

    def create_task(self, task_data: TaskCreate) -> Task:
        """Crate a new task"""
        if task_data.deadline < datetime.now():
            raise ValueError("Task deadline cannot be in the future")

        new_task = Task(
            title=task_data.title,
            content=task_data.content,
            deadline=task_data.deadline,
        )

        return self._storage.save(new_task)

    def get_task(self, task_id: str) -> Optional[Task]:
        return self._storage.get_by_id(task_id)

    def complete_task(self, task_id: str) -> Optional[Task]:
        task = self._storage.get_by_id(task_id)
        if task:
            task.mark_as_completed()
            self._storage.save(task)
        return task

    def get_expired_tasks(self) -> list[Task]:
        all_tasks = self._storage.get_all()
        return [task for task in all_tasks if task.is_expired()]

    def get_all(self):
        return self._storage.get_all()

    def delete(self, task_id):
        return self._storage.delete(task_id)