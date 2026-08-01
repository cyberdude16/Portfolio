"""JSON-backed storage with atomic writes.

Writes go to a temp file first, then `os.replace` swaps it into place so a
crash mid-write can never corrupt the data file.
"""

import json
import os
from typing import List, Optional

from .models import Task


class TaskStore:
    def __init__(self, path: str):
        self.path = os.path.abspath(path)
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.path):
            self._write([])

    def _read(self) -> List[dict]:
        with open(self.path, encoding="utf-8") as fh:
            return json.load(fh)

    def _write(self, tasks: List[dict]):
        tmp_path = self.path + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as fh:
            json.dump(tasks, fh, indent=2)
        os.replace(tmp_path, self.path)

    def add(self, title: str) -> Task:
        task = Task(title=title)
        tasks = self._read()
        tasks.append(task.to_dict())
        self._write(tasks)
        return task

    def get(self, task_id: str) -> Optional[Task]:
        for item in self._read():
            if item["id"] == task_id:
                return Task.from_dict(item)
        return None

    def list(self, status: Optional[str] = None) -> List[Task]:
        tasks = [Task.from_dict(item) for item in self._read()]
        if status:
            return [t for t in tasks if t.status == status]
        return tasks

    def set_status(self, task_id: str, status: str) -> Optional[Task]:
        if status not in ("todo", "in-progress", "done"):
            raise ValueError(f"Invalid status '{status}'")
        tasks = self._read()
        for item in tasks:
            if item["id"] == task_id:
                item["status"] = status
                self._write(tasks)
                return Task.from_dict(item)
        return None

    def remove(self, task_id: str) -> bool:
        tasks = self._read()
        remaining = [t for t in tasks if t["id"] != task_id]
        if len(remaining) == len(tasks):
            return False
        self._write(remaining)
        return True
