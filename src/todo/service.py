
from __future__ import annotations
from typing import List, Optional, Iterable
from .domain import Task, Priority
from .repository import InMemoryTaskRepository

ALLOWED_PRIORITIES: Iterable[Priority] = ("alta","media","baja")

class ToDoService:
    def __init__(self, repo: Optional[InMemoryTaskRepository] = None) -> None:
        self.repo = repo or InMemoryTaskRepository()
    def add_task(self, title: str, description: Optional[str] = None, priority: Priority = "media") -> Task:
        if title is None or len(title.strip()) == 0:
            raise ValueError("Título obligatorio")
        if priority not in ALLOWED_PRIORITIES:
            raise ValueError("Prioridad inválida")
        t = Task(id=self.repo.next_id(), title=title.strip(), description=(None if description is None else description.strip() or None), priority=priority)
        return self.repo.add(t)
    def list_tasks(self, *, priority: Optional[Priority] = None, status: Optional[str] = None) -> List[Task]:
        items = self.repo.list_all()
        if priority is not None:
            if priority not in ALLOWED_PRIORITIES:
                raise ValueError("Prioridad inválida")
            items = [t for t in items if t.priority == priority]
        if status is not None:
            if status not in ("completada","pendiente"):
                raise ValueError("Estado inválido")
            want_completed = status == "completada"
            items = [t for t in items if t.completed == want_completed]
        return sorted(items, key=lambda t: t.id)
    def complete_task(self, task_id: int) -> Task:
        t = self.repo.get(task_id)
        if t.completed:
            return t
        t2 = t.with_updates(completed=True)
        return self.repo.update(t2)
    def delete_task(self, task_id: int) -> None:
        self.repo.delete(task_id)
