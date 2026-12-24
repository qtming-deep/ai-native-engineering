import unittest
from datetime import datetime, timezone
from taskflow.domain.task import Task, Status, DomainError

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)

class TaskTests(unittest.TestCase):
    def test_create_requires_assignee(self):
        with self.assertRaises(DomainError):
            Task("T1", "work", " ")

    def test_complete_records_utc_and_immutable(self):
        original = Task("T1", "work", "alice")
        started = original.transition(Status.IN_PROGRESS, NOW)
        done = started.transition(Status.COMPLETED, NOW)
        self.assertEqual(done.completed_at, NOW)
        self.assertEqual(original.status, Status.PENDING)

    def test_illegal_transition(self):
        original = Task("T1", "work", "alice")
        with self.assertRaises(DomainError):
            original.transition(Status.COMPLETED, NOW)
        self.assertEqual(original.status, Status.PENDING)
