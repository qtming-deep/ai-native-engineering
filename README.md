# AI Native Engineering

**Human-led. AI-accelerated. Verification-driven.**

A practical, language- and harness-independent blueprint for building reliable software with AI. ASEM (Agentic Software Engineering Methodology) is the workflow foundation, not a runtime or an agent framework.

[中文](README.zh-CN.md) · [Principles](philosophy/principles.md) · [Architecture](architecture/decision-guide.md) · [Lifecycle](lifecycle/workflow.md) · [Start a project](templates/project/README.md)

## What we solve

AI can produce code quickly, but it cannot own business outcomes. This project helps engineers turn uncertain model output into traceable, reviewable and testable engineering assets. It preserves human authority over business decisions, architecture changes and acceptance.

## Operating model

```mermaid
flowchart TD
    H[Human: goals and acceptance] --> R[Research and requirements]
    R --> D[Architecture and contracts]
    D --> A{Key decisions approved?}
    A -- No --> R
    A -- Yes --> T[Scoped task]
    T --> C[Implementation]
    C --> V[Independent review and verification]
    V -- Evidence fails --> C
    V -- Evidence passes --> H2[Human acceptance]
    H2 --> L[Delivery and technical debt]
```

## Engineering assets

| Area | Purpose |
|---|---|
| [Philosophy](philosophy/principles.md) | Authority, simplicity and evidence |
| [ASEM](methodology/asem.md) | Risk-adaptive workflow and delivery |
| [Architecture](architecture/decision-guide.md) | A1/A2/A3 selection and dependency rules |
| [Lifecycle](lifecycle/workflow.md) | From business intent to maintenance |
| [Context](context-engineering/knowledge.md) | Version-aware, minimal context |
| [Collaboration](agent-collaboration/roles.md) | Ownership and independent verification |
| [Verification](verification/quality-gates.md) | Evidence and release blockers |
| [Standards](standards/engineering.md) | Code, documentation and safety |
| [Templates](templates/project/README.md) | Project blueprints and document contracts |
| [Example](examples/task-management/README.md) | Illustrative task-management design |

## Download and use

- [Engineer’s handbook (English)](guides/README.en.md) · [工程师手册（中文）](guides/README.md)
- [Python A2 runnable starter](starters/python-a2/README.md): complete domain/application/infrastructure/interface example, docs and test suite.
- Create a new standalone project from the repository root:

```sh
python scripts/init_project.py my-project --starter python-a2
cd my-project
python scripts/check.py
python scripts/run.py --db demo.db create T1 "Write contract" alice
```

The starter copies into a new directory only; it does not overwrite existing projects. A standalone ZIP can be distributed separately. See its README for actual scope and limits.

## Quick start — methodology

1. Identify the existing project's language, architecture and relevant rules.
2. Select A1, A2 or A3 according to actual complexity, not prestige.
3. Copy or adapt the minimal [AGENTS.md](templates/project/AGENTS.md) and only the documents needed.
4. Establish acceptance criteria, identify decisions requiring human approval, and assign a scoped task.
5. Capture review and test evidence. Explicitly record what has not been verified.

Run the repository's structural checks with `python -m unittest discover -s tests -v` (Python 3.10+; standard library only).

## Status

v0.2.0 local candidate: detailed handbook and one runnable Python A2 starter. No production-grade agent runtime or independent third-party review is claimed. Rust and other language starters and harness integration remain future work.

See [CONTRIBUTING](CONTRIBUTING.md).
