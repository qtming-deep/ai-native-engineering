"""Task lifecycle and business invariants; no IO dependencies."""
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from enum import Enum


class DomainError(ValueError):
    """Invalid task or state transition."""


class Status(str, Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    CANCELLED = "Cancelled"


TRANSITIONS = {
    Status.PENDING: frozenset({Status.IN_PROGRESS, Status.CANCELLED}),
    Status.IN_PROGRESS: frozenset({Status.COMPLETED, Status.CANCELLED}),
    Status.COMPLETED: frozenset(),
    Status.CANCELLED: frozenset(),
}


@dataclass(frozen=True)
class Task:
    id: str
    title: str
    assignee: str
    status: Status = Status.PENDING
    completed_at: datetime | None = None

    def __post_init__(self):
        if not all(isinstance(value, str) and value.strip()
                   for value in (self.id, self.title, self.assignee)):
            raise DomainError("id, title and assignee must be non-empty")
        if not isinstance(self.status, Status):
            raise DomainError("invalid status")
        if (self.status is Status.COMPLETED) != (self.completed_at is not None):
            raise DomainError("completion timestamp must match completed status")
        if self.completed_at is not None and self.completed_at.utcoffset() is None:
            raise DomainError("completion time must be timezone-aware")

    def transition(self, target: Status, now: datetime) -> "Task":
        if target not in TRANSITIONS[self.status]:
            raise DomainError(f"invalid transition: {self.status.value} -> {target.value}")
        if target is Status.COMPLETED and now.utcoffset() is None:
            raise DomainError("completion time must be timezone-aware")
        return replace(self, status=target,
                       completed_at=now.astimezone(timezone.utc) if target is Status.COMPLETED else None)
