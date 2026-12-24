"""Inbound CLI adapter. No SQL or domain transition decisions."""
import argparse
import json
import sys

from taskflow.application.service import TaskError, TaskService
from taskflow.domain.task import DomainError, Status, Task


def parser():
    p = argparse.ArgumentParser(description="TaskFlow local task lifecycle")
    p.add_argument("--db", default="taskflow.db")
    sub = p.add_subparsers(dest="command", required=True)
    create = sub.add_parser("create")
    for arg in ("id", "title", "assignee"):
        create.add_argument(arg)
    for action in ("start", "complete", "cancel"):
        sub.add_parser(action).add_argument("id")
    sub.add_parser("list")
    return p


def encode(task: Task):
    return {"id": task.id, "title": task.title, "assignee": task.assignee,
            "status": task.status.value,
            "completed_at": task.completed_at.isoformat() if task.completed_at else None}


def execute(args, service: TaskService):
    try:
        if args.command == "create":
            result = encode(service.create(args.id, args.title, args.assignee))
        elif args.command == "list":
            result = [encode(task) for task in service.list()]
        else:
            target = {"start": Status.IN_PROGRESS, "complete": Status.COMPLETED,
                      "cancel": Status.CANCELLED}[args.command]
            result = encode(service.transition(args.id, target))
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (DomainError, TaskError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
