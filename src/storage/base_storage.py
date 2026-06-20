from abc import ABC, abstractmethod
from typing import Optional
from domain.task import Task

class BaseStorage(ABC):
    """Abstract interface for storage"""

    @abstractmethod
    def save(self, task: Task) -> Task:
        pass

    @abstractmethod
    def get_by_id(self, task_id: str) -> Optional[Task]:
        pass

    @abstractmethod
    def get_all(self) -> list[Task]:
        pass

    @abstractmethod
    def delete(self, task_id):
        pass

    @abstractmethod
    def clean(self):
        pass