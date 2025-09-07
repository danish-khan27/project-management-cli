from __future__ import annotations
import json
from pathlib import Path
from typing import List, Tuple
from models import User, Project, Task

DATA_DIR = Path("data")
USERS_FILE = DATA_DIR / "users.json"
PROJECTS_FILE = DATA_DIR / "projects.json"
TASKS_FILE = DATA_DIR / "tasks.json"

def _ensure_files():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for f in (USERS_FILE, PROJECTS_FILE, TASKS_FILE):
        if not f.exists():
            f.write_text("[]", encoding="utf-8")

def load_all() -> Tuple[List[User], List[Project], List[Task]]:
    _ensure_files()
    users = [User.from_dict(d) for d in json.loads(USERS_FILE.read_text("utf-8"))]
    projects = [Project.from_dict(d) for d in json.loads(PROJECTS_FILE.read_text("utf-8"))]
    tasks = [Task.from_dict(d) for d in json.loads(TASKS_FILE.read_text("utf-8"))]

    if users:
        User._id_counter = max(u.id for u in users) + 1
    if projects:
        Project._id_counter = max(p.id for p in projects) + 1
    if tasks:
        Task._id_counter = max(t.id for t in tasks) + 1

    return users, projects, tasks

def save_all(users: List[User], projects: List[Project], tasks: List[Task]) -> None:
    _ensure_files()
    USERS_FILE.write_text(json.dumps([u.to_dict() for u in users], indent=2), "utf-8")
    PROJECTS_FILE.write_text(json.dumps([p.to_dict() for p in projects], indent=2), "utf-8")
    TASKS_FILE.write_text(json.dumps([t.to_dict() for t in tasks], indent=2), "utf-8")

def find_user_by_name(users: List[User], name: str) -> User | None:
    for u in users:
        if u.name.lower() == name.lower():
            return u
    return None

def find_project_by_title(projects: List[Project], title: str) -> Project | None:
    matches = [p for p in projects if p.title.lower() == title.lower()]
    if len(matches) == 1:
        return matches[0]
    return None  # ambiguous or not found
