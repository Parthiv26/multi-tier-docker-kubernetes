
document.addEventListener("DOMContentLoaded", () => {
    const taskForm = document.getElementById("task-form");
    const taskInput = document.getElementById("task-input");
    const taskList = document.getElementById("task-list");
    const status = document.getElementById("connection-status");
    const emptyMessage = document.getElementById("empty-message");

    const totalTasks = document.getElementById("total-tasks");
    const completedTasks = document.getElementById("completed-tasks");
    const pendingTasks = document.getElementById("pending-tasks");

    let tasks = [];

    async function loadTasks() {
        try {
            const response = await fetch("/api/tasks");

            if (!response.ok) {
                throw new Error("Unable to load tasks");
            }

            tasks = await response.json();

            status.textContent = "Connected to backend";
            renderTasks();

        } catch (error) {
            status.textContent = "Backend unavailable";
            console.error(error);
        }
    }

    function renderTasks() {
        taskList.innerHTML = "";

        totalTasks.textContent = tasks.length;
        completedTasks.textContent = "0";
        pendingTasks.textContent = tasks.length;

        emptyMessage.style.display =
            tasks.length === 0 ? "block" : "none";

        tasks.forEach(task => {
            const item = document.createElement("div");
            item.className = "task-item";

            const title = document.createElement("span");
            title.textContent = task.title;

            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.type = "button";

            deleteButton.addEventListener("click", async () => {
                deleteButton.disabled = true;

                try {
                    const response = await fetch(
                        `/api/tasks/${task.id}`,
                        { method: "DELETE" }
                    );

                    if (!response.ok) {
                        throw new Error("Unable to delete task");
                    }

                    status.textContent = "Task deleted successfully";
                    await loadTasks();

                } catch (error) {
                    console.error(error);
                    status.textContent = "Unable to delete task";
                    deleteButton.disabled = false;
                }
            });

            item.appendChild(title);
            item.appendChild(deleteButton);
            taskList.appendChild(item);
        });
    }

    taskForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const title = taskInput.value.trim();

        if (!title) return;

        try {
            const response = await fetch("/api/tasks", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ title })
            });

            if (!response.ok) {
                throw new Error("Unable to save task");
            }

            taskInput.value = "";
            status.textContent = "Task added successfully";
            await loadTasks();

        } catch (error) {
            console.error(error);
            status.textContent = "Unable to save task";
        }
    });

    loadTasks();
});
