"""SQLite adapter; parameterized SQL and compare-and-set state update."""
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
import sqlite3

from taskflow.application.service import TaskError
from taskflow.domain.task import Status, Task


class SQLiteRepository:
    def __init__(self, path: str | Path):
        self.path = str(path)
        with self._connect() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY, title TEXT NOT NULL, assignee TEXT NOT NULL,
                status TEXT NOT NULL, completed_at TEXT)""")

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.path)
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    @staticmethod
    def _task(row):
        return Task(row[0], row[1], row[2], Status(row[3]),
                    datetime.fromisoformat(row[4]) if row[4] else None)

    def add(self, task):
        try:
            with self._connect() as conn:
                conn.execute("INSERT INTO tasks VALUES (?, ?, ?, ?, ?)",
                             (task.id, task.title, task.assignee, task.status.value,
                              task.completed_at.isoformat() if task.completed_at else None))
        except sqlite3.IntegrityError as exc:
            raise TaskError("task id already exists or violates storage constraints") from exc

    def get(self, task_id):
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return self._task(row) if row else None

    def replace(self, task, expected):
        with self._connect() as conn:
            updated = conn.execute(
                "UPDATE tasks SET status=?, completed_at=? WHERE id=? AND status=?",
                (task.status.value, task.completed_at.isoformat() if task.completed_at else None,
                 task.id, expected.value))
            if updated.rowcount != 1:
                raise TaskError("task changed or disappeared; read again before retrying")

    def list(self):
        with self._connect() as conn:
            return [self._task(row) for row in conn.execute("SELECT * FROM tasks ORDER BY id")]
