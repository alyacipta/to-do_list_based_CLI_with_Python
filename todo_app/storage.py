import json
import os

from .task import Task

DEFAULT_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "tasks.json"
)


def load_tasks(filepath=DEFAULT_PATH):
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return [Task.from_dict(item) for item in raw]


def save_tasks(tasks, filepath=DEFAULT_PATH):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump([task.to_dict() for task in tasks], f, indent=2, ensure_ascii=False)
