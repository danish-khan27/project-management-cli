from __future__ import annotations
from typing import Optional
from datetime import datetime

class Project:
    _id_counter = 1

    def __init__(self, title: str, owner_id: int, description: str = "", due_date: Optional[str] = None, _id: Optional[int] = None):
        self.title = title
        self.owner_id = owner_id
        self.description = description
        self.due_date = due_date  # YYYY-MM-DD or None
        self.id = _id if _id is not None else Project._next_id()

    @staticmethod
    def _next_id() -> int:
        i = Project._id_counter
        Project._id_counter += 1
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
    def owner_id(self) -> int:
        return self._owner_id

    @owner_id.setter
    def owner_id(self, value: int) -> None:
        if not isinstance(value, int) or value <= 0:
            raise ValueError("owner_id must be a positive int")
        self._owner_id = value

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str) -> None:
        self._description = (value or "").strip()

    @property
    def due_date(self) -> Optional[str]:
        return self._due_date

    @due_date.setter
    def due_date(self, value: Optional[str]) -> None:
        if not value:
            self._due_date = None
            return
        try:
            datetime.strptime(value, "%Y-%m-%d")
        except Exception as e:
            raise ValueError("due_date must be YYYY-MM-DD") from e
        self._due_date = value

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "owner_id": self.owner_id,
            "description": self.description,
            "due_date": self.due_date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        return cls(
            title=data["title"],
            owner_id=data["owner_id"],
            description=data.get("description", ""),
            due_date=data.get("due_date"),
            _id=data["id"],
        )
