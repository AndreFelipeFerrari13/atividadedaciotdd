from dataclasses import dataclass, field
from typing import Dict, List, Optional

@dataclass
class Task:
    id: int
    name: str
    description: str
    status: str = field(default="pendente")

class ToDoList:
    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, name: str, description: str) -> int:
        if not name or not name.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")
        task_id = self._next_id
        self._tasks[task_id] = Task(id=task_id, name=name.strip(), description=description, status="pendente")
        self._next_id += 1
        return task_id

    def get_task(self, task_id: int) -> Task:
        try:
            return self._tasks[task_id]
        except KeyError as e:
            raise KeyError(f"Tarefa {task_id} inexistente.") from e

    def mark_completed(self, task_id: int) -> bool:
        task = self.get_task(task_id)
        if task.status == "concluída":
            return False
        task.status = "concluída"
        return True

    def mark_in_progress(self, task_id: int) -> bool:
        task = self.get_task(task_id)
        if task.status == "concluída":
            raise ValueError("Não é possível marcar como 'em andamento' uma tarefa já concluída.")
        if task.status == "em andamento":
            return False
        task.status = "em andamento"
        return True

    def edit_task(self, task_id: int, name: Optional[str] = None, description: Optional[str] = None) -> Task:
        task = self.get_task(task_id)
        if name is not None:
            if not name.strip():
                raise ValueError("O nome da tarefa não pode ser vazio.")
            task.name = name.strip()
        if description is not None:
            task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        if task_id not in self._tasks:
            raise KeyError(f"Tarefa {task_id} inexistente.")
        del self._tasks[task_id]
        return True

    def list_tasks(self) -> List[Task]:
        return list(self._tasks.values())
