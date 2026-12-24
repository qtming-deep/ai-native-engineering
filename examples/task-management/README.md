# Task management — illustrative design

This is not a deployed application. It illustrates traceability for one business capability with an intentionally small A2 design: task management module with a domain model, application use cases, inbound API and persistence adapter. Python/FastAPI/PostgreSQL are candidate choices, not installed dependencies or verified runtime behavior.

## Business rules

- BR-001: task has an assignee.
- BR-002: completing a task records completion time.
- BR-003: reassignment requires authorization.
- BR-004: overdue is computed from due time and unfinished status; terminal tasks are not overdue.
- BR-005: state transitions follow the [contract](contract.json).

REQ-001: transition an existing task between permitted states without corruption on rejection. CT-001 defines the transition matrix. T001 would implement domain behavior and tests; completion time, authorization and overdue behavior require separate acceptance cases and are not implemented here.

ADR example: Prefer modular monolith over microservices until measured scale/isolation requires independent deployment. No production approval is implied.

| Case | From | To | Expected |
|---|---|---|---|
| TC-001 | Pending | In Progress | Allowed |
| TC-002 | In Progress | Completed | Allowed |
| TC-003 | Completed | Pending | Rejected; no mutation |
| TC-004 | Pending | Cancelled | Allowed |
| TC-005 | Cancelled | In Progress | Rejected; no mutation |

The repository tests check the reference contract itself, not the unimplemented domain model. A real project must independently test its implementation against the contract.
