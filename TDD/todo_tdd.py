from dataclasses import dataclass

@dataclass
class Task:
    id: int
    name: str
    description: str
    status: str = "pending"

class ToDoList:
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add_task(self, name, description):
        if not name or not str(name).strip():
            raise ValueError("Task name must be provided and cannot be empty.")
        task_id = self._next_id
        self._next_id += 1
        self._tasks[task_id] = Task(task_id, str(name).strip(), str(description).strip())
        return task_id

    def get_task(self, task_id):
        if task_id not in self._tasks:
            raise KeyError(f"Task with id {task_id} does not exist.")
        return self._tasks[task_id]

    def edit_task(self, task_id, new_name, new_description):
        if task_id not in self._tasks:
            raise KeyError(f"Task with id {task_id} does not exist.")
        if not new_name or not str(new_name).strip():
            raise ValueError("Task name must be provided and cannot be empty.")
        t = self._tasks[task_id]
        t.name = str(new_name).strip()
        t.description = str(new_description).strip()

    def delete_task(self, task_id):
        if task_id not in self._tasks:
            raise KeyError(f"Task with id {task_id} does not exist.")
        del self._tasks[task_id]

    def mark_completed(self, task_id):
        if task_id not in self._tasks:
            raise KeyError(f"Task with id {task_id} does not exist.")
        t = self._tasks[task_id]
        if t.status == "completed":
            raise ValueError(f"Task {task_id} is already completed.")
        t.status = "completed"

    def mark_in_progress(self, task_id):
        if task_id not in self._tasks:
            raise KeyError(f"Task with id {task_id} does not exist.")
        t = self._tasks[task_id]
        if t.status == "completed":
            raise ValueError(f"Cannot mark completed task {task_id} as in progress.")
        t.status = "in progress"


NOME = "João Victor Marani"
RA = "23000330-2"
ATIVIDADE = "Test-Driven Development"
