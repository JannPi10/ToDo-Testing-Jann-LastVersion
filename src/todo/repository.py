
from __future__ import annotations
from typing import Dict, List
from threading import Lock
from .domain import Task

class InMemoryTaskRepository:
    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
        self._lock = Lock()
    def add(self, task: Task) -> Task:
        with self._lock:
            if task.id in self._tasks:
                raise ValueError("ID duplicado")
            self._tasks[task.id] = task
            if task.id >= self._next_id:
                self._next_id = task.id + 1
            return task
    def next_id(self) -> int:
        with self._lock:
            nid = self._next_id
            self._next_id += 1
            return nid
    def get(self, task_id: int) -> Task:
        t = self._tasks.get(task_id)
        if t is None:
            raise KeyError("ID inexistente")
        return t
    def update(self, task: Task) -> Task:
        if task.id not in self._tasks:
            raise KeyError("ID inexistente")
        self._tasks[task.id] = task
        return task
    def delete(self, task_id: int) -> None:
        if task_id not in self._tasks:
            raise KeyError("ID inexistente")
        del self._tasks[task_id]
    def list_all(self) -> List[Task]:
        return list(self._tasks.values())
