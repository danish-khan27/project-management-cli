import pytest
from pathlib import Path
import utils.storage as storage

@pytest.fixture(autouse=True)
def temp_data_dir(tmp_path, monkeypatch):
    # Point storage to an isolated temp data dir for every test
    storage.DATA_DIR = tmp_path
    storage.USERS_FILE = tmp_path / "users.json"
    storage.PROJECTS_FILE = tmp_path / "projects.json"
    storage.TASKS_FILE = tmp_path / "tasks.json"
    for f in (storage.USERS_FILE, storage.PROJECTS_FILE, storage.TASKS_FILE):
        f.write_text("[]", encoding="utf-8")
    yield
