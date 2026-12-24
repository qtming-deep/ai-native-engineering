# Development lifecycle

| Stage | Primary result | Next gate |
|---|---|---|
| Clarify | Goals, boundaries, business rules | Critical ambiguity resolved |
| Research | Version-matched evidence and options | Unknowns separated from facts |
| Design | Architecture, contracts, ADRs | Consequential choices approved |
| Plan | Tasks, dependencies, acceptance criteria | Scope agreed |
| Implement | Code, tests, necessary docs | Local checks run |
| Review | Independent findings and risks | Blockers resolved |
| Verify | Reproducible validation evidence | Required checks pass |
| Accept | Human acceptance or explicit rejection | Release authorized |
| Evolve | Delivery report, debt, maintenance | Next scoped task |

Loop back to the relevant stage when evidence invalidates an assumption. Design-only requests must not silently become write tasks. Low-risk changes can combine stages without weakening the applicable acceptance criteria.

## Traceability

Business rule BR-001 → requirement REQ-001 → contract CT-001 → task T001 → test case TC-001 → evidence → human acceptance. Link identifiers where useful; do not generate ceremonial documents for every trivial change.
