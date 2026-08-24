from . import storage
from .task import Task


class TodoManager:
    def __init__(self, filepath=None):
        self.filepath = filepath or storage.DEFAULT_PATH
        self.tasks = storage.load_tasks(self.filepath)

    def _next_id(self):
        return max((task.id for task in self.tasks), default=0) + 1

    def add_task(self, title):
        title = title.strip()
        if not title:
            raise ValueError("Judul tugas tidak boleh kosong.")
        task = Task(id=self._next_id(), title=title)
        self.tasks.append(task)
        self.save()
        return task

    def list_tasks(self):
        return self.tasks

    def get_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id):
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Tugas dengan ID {task_id} tidak ditemukan.")
        task.done = True
        self.save()
        return task

    def edit_task(self, task_id, new_title):
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Tugas dengan ID {task_id} tidak ditemukan.")
        new_title = new_title.strip()
        if not new_title:
            raise ValueError("Judul tugas tidak boleh kosong.")
        task.title = new_title
        self.save()
        return task

    def delete_task(self, task_id):
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Tugas dengan ID {task_id} tidak ditemukan.")
        self.tasks.remove(task)
        self.save()
        return task

    def save(self):
        storage.save_tasks(self.tasks, self.filepath)
