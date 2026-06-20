# Task Management API

API REST para la gestión de tareas desarrollada con FastAPI.

El proyecto está estructurado con el código fuente dentro del directorio `src/` y utiliza un almacenamiento en memoria (`MemoryStorage`).

## Requisitos previos

- Python >= 3.13
- [uv](https://github.com/astral-sh/uv) (recomendado) o `pip` clásico.

---

## Instalación y Configuración

### Opción A: Usando `uv` (Recomendado)

Si utilizas `uv` para gestionar tu entorno y dependencias:

```bash
# Sincronizar e instalar dependencias del archivo uv.lock
uv sync
```

### Opción B: Usando `pip` y entorno virtual tradicional

```bash
# 1. Crear entorno virtual
# Windows:
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac:
python -m venv .venv
source .venv/bin/activate

# 2. Instalar dependencias
pip install -r requirements.txt
```

---

## Ejecutar la Aplicación

Dado que el código fuente del servidor se encuentra bajo el directorio `src/`, debes ejecutar la aplicación con uno de los siguientes comandos:

### Usando `uv` (Recomendado):

```bash
# Modo desarrollo con recarga automática
uv run fastapi dev src/main.py
```

### Usando Python estándar (con el entorno virtual activo):

```bash
# Usando fastapi dev
fastapi dev src/main.py

# O usando uvicorn con el PYTHONPATH configurado
PYTHONPATH=src uvicorn main:app --reload
```

La API estará disponible en `http://localhost:8000`

---

## Endpoints de la API

### Generales
- `GET /` - Información base de la API.

### Tareas (`/tasks`)
- `GET /tasks` - Obtener el listado de todas las tareas.
- `POST /tasks` - Crear una nueva tarea.
- `GET /tasks/expired` - Obtener el listado de tareas caducadas (no completadas y con fecha límite pasada).
- `GET /tasks/clean` - Eliminar todas las tareas del sistema.
- `GET /tasks/{task_id}` - Obtener el detalle de una tarea por su ID.
- `PUT /tasks/{task_id}/complete` - Marcar una tarea como completada.
- `DELETE /tasks/{task_id}` - Eliminar una tarea por su ID.

---

## Ejecutar Tests

Los tests de integración realizan peticiones reales al servidor. Por tanto, es necesario que la API esté levantada en `http://localhost:8000` antes de ejecutarlos.

1. En una terminal, inicia el servidor:
   ```bash
   uv run fastapi dev src/main.py
   ```
2. En otra terminal, ejecuta la suite de pruebas:
   ```bash
   # Con uv:
   uv run python test_api.py

   # Con python tradicional:
   python test_api.py
   ```

---

## Documentación Interactiva

Una vez que la aplicación esté corriendo, puedes explorar y probar los endpoints interactivamente en:
- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
