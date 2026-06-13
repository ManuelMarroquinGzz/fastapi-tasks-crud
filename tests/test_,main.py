from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_task_with_token():
    response = client.post(
        "/tasks",
        json={"title": "Test", "description": "Probando", "completed": False},
        headers={"Authorization": "Bearer secreto123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test"
    assert data["description"] == "Probando"

def test_create_task_without_token():
    response = client.post(
        "/tasks",
        json={"title": "Sin token", "description": "Debe fallar", "completed": False}
    )
    assert response.status_code == 401

def test_update_task_with_token():
    response = client.post(
        "/tasks",
        json={"title": "Actualizar", "description": "Antes", "completed": False},
        headers={"Authorization": "Bearer secreto123"}
    )
    task_id = response.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Actualizar", "description": "Después", "completed": True},
        headers={"Authorization": "Bearer secreto123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["description"] == "Después"
    assert data["completed"] is True

def test_update_task_not_found():
    response = client.put(
        "/tasks/9999",
        json={"title": "No existe", "description": "Error", "completed": False},
        headers={"Authorization": "Bearer secreto123"}
    )
    assert response.status_code == 404

def test_delete_task_with_token():
    response = client.post(
        "/tasks",
        json={"title": "Eliminar", "description": "Prueba", "completed": False},
        headers={"Authorization": "Bearer secreto123"}
    )
    task_id = response.json()["id"]

    response = client.delete(
        f"/tasks/{task_id}",
        headers={"Authorization": "Bearer secreto123"}
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Tarea eliminada"

def test_delete_task_not_found():
    response = client.delete(
        "/tasks/9999",
        headers={"Authorization": "Bearer secreto123"}
    )
    assert response.status_code == 404


def test_pagination_and_filters():
    
    for i in range(5):
        client.post(
            "/tasks",
            json={"title": f"Tarea {i}", "description": "Prueba", "completed": i % 2 == 0},
            headers={"Authorization": "Bearer secreto123"}
        )

    
    response = client.get("/tasks?limit=2")
    assert response.status_code == 200
    assert len(response.json()) == 2

    
    response = client.get("/tasks?completed=true")
    assert response.status_code == 200
    for task in response.json():
        assert task["completed"] is True
