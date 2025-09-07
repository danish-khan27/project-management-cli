from __future__ import annotations
from typing import Optional

class Task:
    _id_counter = 1
    _ALLOWED = {"todo", "in_progress", "done"}

    def __init__(self, title: str, project_id: int, assigned_to: Optional[int] = None, status: str = "todo", _id: Optional[int] = None):
        self.title = title
        self.project_id = project_id
        self.assigned_to = assigned_to
        self.status = status
        self.id = _id if _id is not None else Task._next_id()

    @staticmethod
    def _next_id() -> int:
        i = Task._id_counter
        Task._id_counter += 1
        return i

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("title must be a non-empty string")
        self._title = value.strip()

    @property
    def project_id(self) -> int:
        return self._project_id

    @project_id.setter
    def project_id(self, value: int) -> None:
        if not isinstance(value, int) or value <= 0:
            raise ValueError("project_id must be a positive int")
        self._project_id = value

    @property
    def assigned_to(self) -> Optional[int]:
        return self._assigned_to

    @assigned_to.setter
    def assigned_to(self, value: Optional[int]) -> None:
        if value is not None and (not isinstance(value, int) or value <= 0):
            raise ValueError("assigned_to must be a positive int or None")
        self._assigned_to = value

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        if value not in Task._ALLOWED:
            raise ValueError(f"status must be one of {Task._ALLOWED}")
        self._status = value

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            title=data["title"],
            project_id=data["project_id"],
            assigned_to=data.get("assigned_to"),
            status=data.get("status", "todo"),
            _id=data["id"],
        )
