import uuid
from datetime import date, datetime
from dataclasses import dataclass, field

@dataclass
class Task:
    """Task domain model"""
    title: str
    content: str
    deadline: datetime
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    task_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def mark_as_completed(self) -> None:
        self.completed = True

    def is_expired(self) -> bool:
        return not self.completed and self.deadline < datetime.now()