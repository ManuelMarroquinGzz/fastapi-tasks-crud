
import requests

API_URL = "http://127.0.0.1:8000/tasks"
HEADERS = {"Authorization": "Bearer secreto123"}  

def listar_tareas():
    resp = requests.get(API_URL)
    if resp.ok:
        tareas = resp.json()
        if not tareas:
            print("No hay tareas registradas.")
        for t in tareas:
            print(f"{t['id']} - {t['title']}: {t['description']} (Completada: {t['completed']})")
    else:
        print(f"Error al obtener tareas: {resp.status_code}")

def crear_tarea():
    titulo = input("Título: ")
    descripcion = input("Descripción: ")
    completada = input("¿Completada? (s/n): ").lower() == "s"
    data = {"title": titulo, "description": descripcion, "completed": completada}
    resp = requests.post(API_URL, json=data, headers=HEADERS)
    print("Tarea creada." if resp.ok else f"Error al crear tarea: {resp.status_code} - {resp.text}")

def editar_tarea():
    task_id = input("ID de la tarea a editar: ")
    titulo = input("Nuevo título: ")
    descripcion = input("Nueva descripción: ")
    completada = input("¿Completada? (s/n): ").lower() == "s"
    data = {"title": titulo, "description": descripcion, "completed": completada}
    resp = requests.put(f"{API_URL}/{task_id}", json=data, headers=HEADERS)
    print("Tarea actualizada." if resp.ok else f"Error al actualizar tarea: {resp.status_code} - {resp.text}")

def eliminar_tarea():
    task_id = input("ID de la tarea a eliminar: ")
    resp = requests.delete(f"{API_URL}/{task_id}", headers=HEADERS)
    print("Tarea eliminada." if resp.ok else f"Error al eliminar tarea: {resp.status_code} - {resp.text}")

def menu():
    while True:
        print("\nGestor de Tareas CLI")
        print("1 - Listar tareas")
        print("2 - Crear tarea")
        print("3 - Editar tarea")
        print("4 - Eliminar tarea")
        print("5 - Salir")
        opcion = input("Selecciona opción: ")

        if opcion == "1":
            listar_tareas()
        elif opcion == "2":
            crear_tarea()
        elif opcion == "3":
            editar_tarea()
        elif opcion == "4":
            eliminar_tarea()
        elif opcion == "5":
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()
