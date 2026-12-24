import json
import subprocess
import tempfile
import unittest
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class CliTests(unittest.TestCase):
    def test_process_lifecycle(self):
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory) / "tasks.db"
            def run(*args):
                return subprocess.run([sys.executable, str(ROOT / "scripts/run.py"),
                                       "--db", str(db), *args], capture_output=True, text=True)
            create = run("create", "T", "task", "alice")
            self.assertEqual(create.returncode, 0, create.stderr)
            illegal = run("complete", "T")
            self.assertEqual(illegal.returncode, 2)
            self.assertIn("error", json.loads(illegal.stderr))
            self.assertEqual(json.loads(run("list").stdout)[0]["status"], "Pending")
            self.assertEqual(run("start", "T").returncode, 0)
            done = run("complete", "T")
            self.assertEqual(done.returncode, 0)
            self.assertIsNotNone(json.loads(done.stdout)["completed_at"])
            self.assertEqual(json.loads(run("list").stdout)[0]["status"], "Completed")
