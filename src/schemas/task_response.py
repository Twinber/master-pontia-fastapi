from datetime import datetime
from pydantic import BaseModel

class TaskResponse(BaseModel):
    id: int
    title: str
    content: str
    deadline: datetime
    completed: bool
    created_at: datetime

    model_config = {"from_attributes" : True}