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

## Quick start

1. Identify the existing project's language, architecture and relevant rules.
2. Select A1, A2 or A3 according to actual complexity, not prestige.
3. Copy or adapt the minimal [AGENTS.md](templates/project/AGENTS.md) and only the documents needed.
4. Establish acceptance criteria, identify decisions requiring human approval, and assign a scoped task.
5. Capture review and test evidence. Explicitly record what has not been verified.

Run the repository's structural checks with `python -m unittest discover -s tests -v` (Python 3.10+; standard library only).

## Status

v0.1.0 foundation draft: a methodology and reusable templates, not a production-tested agent runtime. The task-management example is illustrative. Harness-specific automation, runnable language projects and empirical validation are future work.

See [CONTRIBUTING](CONTRIBUTING.md).
