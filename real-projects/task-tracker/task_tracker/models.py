"""Domain model for the task tracker."""

from dataclasses import asdict, dataclass, field
from datetime import datetime
from uuid import uuid4

VALID_STATUSES = ("todo", "in-progress", "done")


@dataclass
class Task:
    title: str
    status: str = "todo"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))
    id: str = field(default_factory=lambda: uuid4().hex[:8])

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if self.status not in VALID_STATUSES:
            raise ValueError(f"Invalid status '{self.status}'. Use one of {VALID_STATUSES}")

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
