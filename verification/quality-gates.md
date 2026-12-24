# Deterministic verification

Select gates based on risk and actual project needs; do not force a fixed toolchain.

| Level | Evidence |
|---|---|
| V1 | Formatting, lint, types, compilation |
| V2 | Unit tests and domain invariants |
| V3 | Integration and contract checks |
| V4 | End-to-end business behavior |
| V5 | Applicable performance, security, reliability checks |
| V6 | Human acceptance |

Every required check must record command/tool, environment/version, result, relevant output and limitations. Skipped or unrun is not passed. Fix genuine failures; do not delete or weaken tests to obtain a green result. Independently derive tests from contracts, not merely mirror implementation.

Release blockers include serious security/data risk, acceptance-relevant defects, broken mandatory checks and unresolved material risk. Non-blocking compromises may become debt only with authorized scope and repayment criteria.
