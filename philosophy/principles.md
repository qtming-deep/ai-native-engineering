# Engineering philosophy / 工程哲学

| Principle | Operational rule |
|---|---|
| Human-led | Human approves consequential business rules, architecture and release. |
| AI-native | Delegate bounded research, design, implementation and verification; preserve human understanding. |
| Architecture-driven | Choose the simplest adequate architecture; document material trade-offs. |
| Contract-driven | Define observable behavior, input/output and invariants before relying on implementation. |
| Verification-driven | Evidence from tools and independent review outranks confident claims. |
| Evolutionary | Deliver in small increments; maintain rollback and technical debt records. |
| Context-aware | Load only relevant project knowledge matched to the installed version. |
| Traceable | Link requirements, ADRs, tasks, tests and acceptance. |

## Non-negotiables

Do not hide failed tests, invent evidence, silently change agreements, or publish secrets. A demonstration is not production acceptance. AI-generated output is a proposal until evidence and relevant human approvals exist. The engineer must be able to explain, debug and maintain the result.

## 中文要点

人类主导不是人工做所有工作，而是保有决策权和责任；AI 原生不是无约束生成，而是让 AI 深度参与全过程并受到契约及验证约束。工程价值来自正确性、可维护性与业务结果，而不是代码行数或文档数量。
