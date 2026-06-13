import requests

API_URL = "http://127.0.0.1:8000"
TOKEN = "secreto123"
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

def list_tasks():
    response = requests.get(f"{API_URL}/tasks")
    if response.status_code == 200:
        tasks = response.json()
        print("\n📋 Lista de tareas:")
        for t in tasks:
            print(f"- {t['id']}: {t['title']} ({'✔️' if t['completed'] else '❌'})")
    else:
        print("Error al listar tareas:", response.json())

def create_task(title, description, completed=False):
    response = requests.post(
        f"{API_URL}/tasks",
        json={"title": title, "description": description, "completed": completed},
        headers=HEADERS
    )
    if response.status_code == 200:
        print("\n✅ Tarea creada:", response.json())
    else:
        print("Error al crear tarea:", response.json())

def delete_task(task_id):
    response = requests.delete(f"{API_URL}/tasks/{task_id}", headers=HEADERS)
    if response.status_code == 200:
        print("\n🗑️ Tarea eliminada:", response.json())
    else:
        print("Error al eliminar tarea:", response.json())

def main():
    print("=== Cliente CLI para API de Tareas ===")
    while True:
        print("\nOpciones:")
        print("1. Listar tareas")
        print("2. Crear tarea")
        print("3. Eliminar tarea")
        print("4. Salir")

        choice = input("Selecciona una opción: ")
        if choice == "1":
            list_tasks()
        elif choice == "2":
            title = input("Título: ")
            description = input("Descripción: ")
            completed = input("¿Completada? (s/n): ").lower() == "s"
            create_task(title, description, completed)
        elif choice == "3":
            task_id = input("ID de la tarea a eliminar: ")
            delete_task(task_id)
        elif choice == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()
