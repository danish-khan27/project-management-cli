import pytest
from models import User, Project, Task

def test_user_valid():
    u = User("Alex", "alex@example.com")
    assert u.name == "Alex" and u.email == "alex@example.com"

def test_project_valid_date():
    p = Project("CLI", owner_id=1, due_date="2025-10-01")
    assert p.due_date == "2025-10-01"

def test_task_status_cycle():
    t = Task("Do it", project_id=1)
    assert t.status == "todo"
    t.status = "in_progress"
    t.status = "done"
    with pytest.raises(ValueError):
        t.status = "nope"
