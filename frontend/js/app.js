const API_URL = "http://127.0.0.1:8000";
const TOKEN = "secreto123";

let editingTaskId = null;

async function loadTasks() {
  const response = await fetch(`${API_URL}/tasks?limit=100&offset=0`);
  const tasks = await response.json();
  const container = document.getElementById("tasks");
  container.innerHTML = "";

  if (Array.isArray(tasks)) {
    tasks.forEach(t => {
      const div = document.createElement("div");
      div.className = "task " + (t.completed ? "completed" : "pending");

      
      const text = document.createElement("span");
      text.textContent = `${t.id} - ${t.title}: ${t.description}`;

      
      const deleteBtn = document.createElement("button");
      deleteBtn.textContent = "Eliminar";
      deleteBtn.onclick = () => deleteTask(t.id);

      
      const editBtn = document.createElement("button");
      editBtn.textContent = "Editar";
      editBtn.onclick = () => openEditModal(t);

      
      const actions = document.createElement("div");
      actions.className = "actions";
      actions.appendChild(deleteBtn);
      actions.appendChild(editBtn);

      div.appendChild(text);
      div.appendChild(actions);
      container.appendChild(div);
    });
  }
}

async function deleteTask(id) {
  const resp = await fetch(`${API_URL}/tasks/${id}`, {
    method: "DELETE",
    headers: { "Authorization": `Bearer ${TOKEN}` }
  });
  if (resp.ok) loadTasks();
}

function openEditModal(task) {
  editingTaskId = task.id;
  document.getElementById("editTitle").value = task.title;
  document.getElementById("editDescription").value = task.description;
  document.getElementById("editCompleted").checked = task.completed;
  document.getElementById("editModal").classList.add("show");
}

document.getElementById("closeModal").onclick = () => {
  document.getElementById("editModal").classList.remove("show");
};


document.getElementById("editForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const title = document.getElementById("editTitle").value;
  const description = document.getElementById("editDescription").value;
  const completed = document.getElementById("editCompleted").checked;

  const resp = await fetch(`${API_URL}/tasks/${editingTaskId}`, {
    method: "PUT",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${TOKEN}`
    },
    body: JSON.stringify({ title, description, completed })
  });
  if (resp.ok) {
    document.getElementById("editModal").style.display = "none";
    loadTasks();
  }
});

document.getElementById("taskForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const title = document.getElementById("title").value;
  const description = document.getElementById("description").value;
  const completed = document.getElementById("completed").checked;

  const response = await fetch(`${API_URL}/tasks`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${TOKEN}`
    },
    body: JSON.stringify({ title, description, completed })
  });

  if (response.ok) {
    loadTasks();
    e.target.reset();
  }
});


loadTasks();
