# Engineer's handbook

[中文完整版](README.md)

## Start from a working baseline

Choose A1 for a simple experiment or script, A2 for a domain with significant behavior and long-term change, A3 only for measured distribution needs. Architecture is an outcome of constraints, not a quality ranking.

Run from the repository root:

```sh
python scripts/init_project.py my-project --starter python-a2
cd my-project
python scripts/check.py
python scripts/run.py --db demo.db create T1 "Write contract" alice
python scripts/run.py --db demo.db start T1
python scripts/run.py --db demo.db complete T1
python scripts/run.py --db demo.db list
```

You can also download and unzip the standalone starter archive. No external service or third-party Python dependency is needed for this baseline.

## Understand the assets

| Asset | What | Why | How |
|---|---|---|---|
| Business | Rules and vocabulary | Prevent invented behavior | Clarify actors, invariants, examples, approval |
| Requirements | Observable objectives | Define scope and acceptance | Identify normal, error and boundary cases |
| Architecture | Boundaries and dependencies | Control coupling | Draw modules, document trade-offs and dependency rules |
| ADR | Material decision history | Explain why a choice exists | Record alternatives, consequences, status, approval |
| Contract | Input/output and state behavior | Align implementation with acceptance | Specify schemas, errors, invariants and cases |
| Technology | Version-aware knowledge | Reduce hallucination and repeated research | Inspect real version; verify official sources; record refresh trigger |
| Task | Scoped delegation | Recover work across sessions | Goal, paths, decisions, stop conditions, test criteria |
| Testing | Evidence | Counter probabilistic output with checks | Run actual tools and log results, skipped cases |
| Operations | Run and recover | Maintain independently | Document commands, limits and failure handling |
| Debt | Explicit deferred compromise | Keep non-blocking work visible | Impact, owner, trigger and repayment evidence |

## Human-led development example

Start with a task's completion requirement. Jointly establish allowed transitions, required timestamp and invalid-operation behavior. Record rule BR-002 and CT-001, then propose architecture options and obtain human agreement on important decisions. A scoped T001 task contains permitted paths and acceptance cases. Implement domain behavior, independently review dependency direction and failure handling, and run tests derived from the contract. Human accepts evidence, not confident claims.

## Agent handoff prompts

**Design only:** Read the project's AGENTS.md and relevant domain documents. Separate facts, assumptions and unknowns. Research the actual version, propose options, trade-offs and observable acceptance. Do not change code; wait for material decisions.

**Implementation:** Work exclusively within approved task/ADR/contract boundaries. Read only relevant context, implement minimal changes, run native validation tools, report actual outcomes and blockers. Stop at contradictory contracts.

**Independent review/testing:** Derive checks from the accepted behavior, not the implementation narrative. Inspect actual diff and execute tests. Never weaken acceptance gates or claim unrun checks passed.

## Evolve without ceremony

L1 validates a hypothesis, L2 delivers agreed business behavior, L3 adds necessary long-term quality. Select only necessary documents and checks. Do not upgrade architecture automatically or defer necessary safety/acceptance checks. The example is illustrative, not production-ready; adapt it based on your actual constraints.
