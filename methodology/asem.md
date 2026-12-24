# ASEM — Agentic Software Engineering Methodology

ASEM coordinates work without adding a runtime or prescribing one tool vendor.

| Delivery mode | Purpose | Exit evidence |
|---|---|---|
| L1 rapid | Validate a business hypothesis or observable demo | Scoped review, core tests, stated limitations |
| L2 standard | Deliver agreed business behavior | Normal, failure, boundary and regression tests; acceptance |
| L3 rigorous | Long-lived/high-risk software | Required specialized checks, maintenance documentation, explicit release approval |

Modes describe tasks; A1/A2/A3 describe architecture. A task may exit at L1 or L2 when its agreed outcome is met. Never downgrade a mature architecture for a demo. Release-critical risks and mandatory tests cannot be deferred to L3.

## Work protocol

1. Determine intent: investigation, design, implementation, review, repair or report.
2. Load minimal applicable rules; state unknowns versus confirmed facts.
3. Obtain human approval for consequential choices.
4. Assign scoped tasks with acceptance criteria.
5. Implement, review independently, run independent verification and repair failures.
6. Deliver evidence, outstanding risks and required human acceptance.

Independent means a distinct reviewer/tester with no assumption of correctness from the implementation narrative. If the harness cannot provide independent sessions, record the limitation and request manual independent review; never claim independence falsely.

Default sequential shared writes; parallelize only independent worktrees with clear merge ownership. Limit uncontrolled retry loops and escalate repeated failures.
