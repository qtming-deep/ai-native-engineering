"""Use cases and a port owned by the application."""
from datetime import datetime
from typing import Callable, Protocol

from taskflow.domain.task import Status, Task


class TaskError(RuntimeError):
    """Use-case or persistence conflict."""


class Repository(Protocol):
    def add(self, task: Task) -> None: ...
    def get(self, task_id: str) -> Task | None: ...
    def replace(self, task: Task, expected: Status) -> None: ...
    def list(self) -> list[Task]: ...


class TaskService:
    def __init__(self, repository: Repository, clock: Callable[[], datetime]):
        self.repository = repository
        self.clock = clock

    def create(self, task_id: str, title: str, assignee: str) -> Task:
        task = Task(task_id, title, assignee)
        self.repository.add(task)
        return task

    def transition(self, task_id: str, target: Status) -> Task:
        current = self.repository.get(task_id)
        if current is None:
            raise TaskError("task not found")
        updated = current.transition(target, self.clock())
        self.repository.replace(updated, current.status)
        return updated

    def list(self) -> list[Task]:
        return self.repository.list()
