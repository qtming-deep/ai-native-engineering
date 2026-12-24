import ast
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path
from taskflow.domain.task import Task, Status, DomainError

ROOT = Path(__file__).resolve().parents[2]
NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)

class ContractTests(unittest.TestCase):
    def test_all_state_pairs(self):
        contract = json.loads((ROOT / "docs/contracts/task-lifecycle.json").read_text())
        self.assertEqual(set(contract["states"]), {s.value for s in Status})
        for origin in Status:
            for target in Status:
                with self.subTest(origin=origin, target=target):
                    task = Task("T", "task", "user", origin, NOW if origin is Status.COMPLETED else None)
                    if target.value in contract["transitions"][origin.value]:
                        updated = task.transition(target, NOW)
                        self.assertEqual(updated.status, target)
                        self.assertEqual(updated.completed_at, NOW if target is Status.COMPLETED else None)
                    else:
                        with self.assertRaises(DomainError):
                            task.transition(target, NOW)
                        self.assertEqual(task.status, origin)

    def test_domain_dependencies(self):
        for path in (ROOT / "src/taskflow/domain").glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text())):
                if isinstance(node, ast.ImportFrom):
                    self.assertFalse((node.module or "").startswith(("taskflow.application", "taskflow.infrastructure", "taskflow.interfaces", "sqlite3")))
                if isinstance(node, ast.Import):
                    for name in node.names:
                        self.assertFalse(name.name.startswith(("taskflow.application", "taskflow.infrastructure", "taskflow.interfaces", "sqlite3")))
