from typing import Optional

from domain.task import Task
from storage.base_storage import BaseStorage


class MemoryStorage(BaseStorage):
    """ In Memory storage implementation"""



    def __init__(self):
        self._storage: dict[str, Task] = {}

    def save(self, task: Task) -> Task:
        self._storage[task.task_id] = task
        return task

    def get_by_id(self, task_id: str) -> Optional[Task]:
        return self._storage.get(task_id)

    def get_all(self) -> list[Task]:
        return list(self._storage.values())

    def delete(self, task_id):
        return self._storage.pop(task_id, None)

    def clean(self):
        return self._storage.clear()

