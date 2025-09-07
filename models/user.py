from __future__ import annotations
from typing import Optional

class Person:
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("name must be a non-empty string")
        self._name = value.strip()

class User(Person):
    _id_counter = 1

    def __init__(self, name: str, email: Optional[str] = None, _id: Optional[int] = None):
        super().__init__(name)
        self.email = email
        self.id = _id if _id is not None else User._next_id()

    @staticmethod
    def _next_id() -> int:
        i = User._id_counter
        User._id_counter += 1
        return i

    @property
    def email(self) -> Optional[str]:
        return self._email

    @email.setter
    def email(self, value: Optional[str]) -> None:
        if value is None or value == "":
            self._email = None
            return
        if not isinstance(value, str) or "@" not in value or value.count("@") != 1:
            raise ValueError("email must look like an email address")
        self._email = value.strip().lower()

    def to_dict(self) -> dict:
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(name=data["name"], email=data.get("email"), _id=data["id"])
