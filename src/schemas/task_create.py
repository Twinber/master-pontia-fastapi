from datetime import datetime
from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    """ Task Create validation scheme """
    title: str = Field(...,min_length=1, max_length=100, description='Task title')
    content: str = Field(...,min_length=1, max_length=500, description='Task content')
    deadline: datetime = Field(description='Task deadline')

    model_config = {
        "json_schema_extra" : {
            "example" : {
                "title": "Refactor code",
                "content": "Migration",
                "deadline" : "2026-12-31T23:59:59"
            }
        },
        "extra" : "forbid",
        "str_strip_whitespace" : True
    }