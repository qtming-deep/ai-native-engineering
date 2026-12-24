import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timezone
from taskflow.application.service import TaskService, TaskError
from taskflow.infrastructure.sqlite_repository import SQLiteRepository
from taskflow.domain.task import Status

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)

class SQLiteTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "tasks.db"
        self.repo = SQLiteRepository(self.path)
        self.service = TaskService(self.repo, lambda: NOW)

    def test_persistence(self):
        self.service.create("T", "task", "user")
        self.service.transition("T", Status.IN_PROGRESS)
        self.service.transition("T", Status.COMPLETED)
        self.assertEqual(SQLiteRepository(self.path).get("T").completed_at, NOW)

    def test_duplicate(self):
        self.service.create("T", "task", "user")
        with self.assertRaises(TaskError):
            self.service.create("T", "other", "user")
        self.assertEqual(self.repo.get("T").title, "task")

    def test_missing(self):
        with self.assertRaises(TaskError):
            self.service.transition("missing", Status.IN_PROGRESS)

    def test_stale_update(self):
        task = self.service.create("T", "task", "user")
        self.service.transition("T", Status.IN_PROGRESS)
        with self.assertRaises(TaskError):
            self.repo.replace(task.transition(Status.CANCELLED, NOW), Status.PENDING)
        self.assertEqual(self.repo.get("T").status, Status.IN_PROGRESS)
