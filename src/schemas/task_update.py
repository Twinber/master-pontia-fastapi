from pydantic import BaseModel, Field

class TaskUpdate(BaseModel):
    completed: bool = Field(...,description="completed state")