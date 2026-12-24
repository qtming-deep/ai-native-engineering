"""Structural checks and reference-contract consistency, not production validation."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_local_markdown_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(document=path.relative_to(ROOT), target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_required_assets(self):
        for name in ("README.md", "README.zh-CN.md", "AGENTS.md",
                     "architecture/decision-guide.md", "methodology/asem.md",
                     "templates/project/AGENTS.md", "templates/documents/adr.md",
                     "templates/documents/task.md", "templates/documents/contract.md"):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file())

    def test_reference_contract(self):
        data = json.loads((ROOT / "examples/task-management/contract.json").read_text())
        transitions = data["transitions"]
        self.assertEqual(set(transitions), {"Pending", "In Progress", "Completed", "Cancelled"})
        self.assertEqual(transitions["Completed"], [])
        self.assertEqual(transitions["Cancelled"], [])
        self.assertEqual(set(transitions["Pending"]), {"In Progress", "Cancelled"})
        self.assertEqual(set(transitions["In Progress"]), {"Completed", "Cancelled"})
        for targets in transitions.values():
            self.assertTrue(set(targets) <= set(transitions))


if __name__ == "__main__":
    unittest.main()
