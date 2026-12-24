"""Composition root for the runnable reference."""
import sqlite3
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from taskflow.application.service import TaskService
from taskflow.infrastructure.sqlite_repository import SQLiteRepository
from taskflow.interfaces.cli import execute, parser

if __name__ == "__main__":
    args = parser().parse_args()
    try:
        service = TaskService(SQLiteRepository(args.db), lambda: datetime.now(timezone.utc))
        raise SystemExit(execute(args, service))
    except sqlite3.Error:
        print(json.dumps({"error": "storage failure"}), file=sys.stderr)
        raise SystemExit(2)
