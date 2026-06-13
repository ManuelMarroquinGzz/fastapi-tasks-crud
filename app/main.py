from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from .database import SessionLocal, engine, Base
from .models import Task
from .schemas import TaskSchema
from fastapi.middleware.cors import CORSMiddleware 


Base.metadata.create_all(bind=engine)

# Token fijo
API_TOKEN = "secreto123"
security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if credentials.scheme != "Bearer" or credentials.credentials != API_TOKEN:
        raise HTTPException(status_code=401, detail="Token inválido")

app = FastAPI(
    title="Gestor de Tareas",
    description="API CRUD con autenticación, paginación y filtros",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get(
    "/tasks",
    tags=["Tasks"],
    summary="Listar tareas con paginación y filtros",
    responses={
        200: {
            "description": "Lista de tareas devuelta correctamente",
            "content": {
                "application/json": {
                    "example": [
                        {"id": 1, "title": "Comprar pan", "description": "Ir a la tienda", "completed": False},
                        {"id": 2, "title": "Estudiar FastAPI", "description": "Repasar documentación", "completed": True}
                    ]
                }
            }
        }
    }
)
def read_tasks(
    limit: int = Query(100, ge=1, description="Número máximo de tareas a devolver"),
    offset: int = Query(0, ge=0, description="Número de tareas a saltar"),
    completed: Optional[bool] = Query(None, description="Filtrar por estado de completado")
):
    db = SessionLocal()
    query = db.query(Task)
    if completed is not None:
        query = query.filter(Task.completed == completed)
    tasks = query.offset(offset).limit(limit).all()
    db.close()
    return tasks

@app.post(
    "/tasks",
    tags=["Tasks"],
    summary="Crear nueva tarea (requiere token)",
    responses={
        200: {
            "description": "Tarea creada correctamente",
            "content": {
                "application/json": {
                    "example": {"id": 3, "title": "Nueva tarea", "description": "Ejemplo de creación", "completed": False}
                }
            }
        },
        401: {"description": "Token inválido o ausente"},
        422: {"description": "Datos de entrada inválidos"}
    },
    dependencies=[Depends(verify_token)]
)
def create_task(task: TaskSchema):
    db = SessionLocal()
    db_task = Task(title=task.title, description=task.description, completed=task.completed)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    db.close()
    return db_task

@app.get(
    "/tasks/{task_id}",
    tags=["Tasks"],
    summary="Obtener tarea por ID",
    responses={
        200: {
            "description": "Tarea encontrada",
            "content": {
                "application/json": {
                    "example": {"id": 1, "title": "Comprar pan", "description": "Ir a la tienda", "completed": False}
                }
            }
        },
        404: {"description": "Tarea no encontrada"}
    }
)
def read_task(task_id: int):
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    db.close()
    if task is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return task

@app.put(
    "/tasks/{task_id}",
    tags=["Tasks"],
    summary="Actualizar tarea por ID (requiere token)",
    responses={
        200: {
            "description": "Tarea actualizada correctamente",
            "content": {
                "application/json": {
                    "example": {"id": 1, "title": "Comprar pan", "description": "Ya comprado", "completed": True}
                }
            }
        },
        401: {"description": "Token inválido o ausente"},
        404: {"description": "Tarea no encontrada"},
        422: {"description": "Datos de entrada inválidos"}
    },
    dependencies=[Depends(verify_token)]
)
def update_task(task_id: int, task: TaskSchema):
    db = SessionLocal()
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if db_task is None:
        db.close()
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    db_task.title = task.title
    db_task.description = task.description
    db_task.completed = task.completed
    db.commit()
    db.refresh(db_task)
    db.close()
    return db_task

@app.delete(
    "/tasks/{task_id}",
    tags=["Tasks"],
    summary="Eliminar tarea por ID (requiere token)",
    responses={
        200: {
            "description": "Tarea eliminada correctamente",
            "content": {
                "application/json": {
                    "example": {"message": "Tarea eliminada"}
                }
            }
        },
        401: {"description": "Token inválido o ausente"},
        404: {"description": "Tarea no encontrada"}
    },
    dependencies=[Depends(verify_token)]
)
def delete_task(task_id: int):
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    if task is None:
        db.close()
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    db.delete(task)
    db.commit()
    db.close()
    return {"message": "Tarea eliminada"}
