from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import List

app = FastAPI(title="Task Management API", version="1.0.0")

# Almacenamiento en memoria
tasks = {}
task_counter = 0

# TODO: Implementar endpoints
# @app.post("/tasks/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
# def crear_tarea(task: TaskCreate):
#     ...

# @app.get("/tasks/{task_id}", response_model=TaskResponse)
# def obtener_tarea(task_id: int):
#     ...

# @app.put("/tasks/{task_id}/completar", response_model=TaskResponse)
# def marcar_completada(task_id: int):
#     ...

# @app.get("/tasks/caducadas", response_model=List[TaskResponse])
# def obtener_tareas_caducadas():
#     ...

@app.get("/")
def root():
    return {"message": "Task Management API"}
