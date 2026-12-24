import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class InitializerTests(unittest.TestCase):
    def test_initialize_refuses_overwrite_and_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "new"
            command = [sys.executable, str(ROOT / "scripts/init_project.py"), str(target)]
            dry = subprocess.run(command + ["--dry-run"], capture_output=True, text=True)
            self.assertEqual(dry.returncode, 0, dry.stderr)
            self.assertFalse(target.exists())
            created = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(created.returncode, 0, created.stderr)
            refused = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(refused.returncode, 0)
            result = subprocess.run([sys.executable, str(target / "scripts/check.py")],
                                    cwd=target, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
