# Runbook
Prerequisite: Python 3.10+. From the project root run python scripts/check.py, then python scripts/run.py --help. Use --db with an explicit local filesystem path. Parent directory must exist. Commands return JSON.
If duplicate ID or illegal transition occurs, read list and correct the operation. If stale state occurs, reread before retry. If storage fails, verify permissions and free disk space. To back up a stopped local demo, copy its DB file; do not copy a live DB as a production backup strategy.
No service deployment, auth, production environment or migration procedure is supplied.
