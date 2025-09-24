
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Literal, Optional
from datetime import datetime

Priority = Literal["alta","media","baja"]

@dataclass(frozen=True)
class Task:
    id: int
    title: str
    description: Optional[str] = None
    priority: Priority = "media"
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    def with_updates(self, *, title: Optional[str] = None, description: Optional[str] = None, priority: Optional[Priority] = None, completed: Optional[bool] = None) -> "Task":
        return Task(id=self.id, title=self.title if title is None else title, description=self.description if description is None else description, priority=self.priority if priority is None else priority, completed=self.completed if completed is None else completed, created_at=self.created_at, updated_at=datetime.utcnow())
