# Architecture decision guide / 架构选择

| Level | Use when | Avoid |
|---|---|---|
| A1 | Small tools, experiments, simple business modules | Unnecessary layers or framework dependencies |
| A2 | Complex domains, sustained change, external integrations | Framework coupling in business logic, needless abstractions |
| A3 | Measured scaling, isolation, independent deployment or resilience needs | Premature microservices and distributed transactions |

Choose against business complexity, team size, expected life, latency, throughput, availability and security. Record rationale in an ADR. Existing architecture wins unless evidence supports a change. A3 is not automatically better than A2.

## A2 reference: DDD + Clean Architecture

```mermaid
flowchart TD
    I[Interfaces / inbound adapters] --> A[Application use cases]
    A --> D[Domain rules and entities]
    X[Infrastructure adapters] --> P[Application or domain-owned ports]
    A --> P
    R[Composition root] --> I
    R --> X
```

Arrows represent source dependencies, not all runtime calls. Domain rules should not depend on database or web frameworks. Application orchestrates use cases; interfaces translate protocol requests; infrastructure supplies I/O adapters; composition root wires dependencies. Ports belong to the inner layer that needs them. Avoid unnecessary ports for pure, local logic.

DDD provides business modeling; Clean Architecture controls dependencies; SOLID guides design; TDD supplies feedback when useful; ADR preserves consequential decisions. Use language-native package and build conventions, especially in multi-language repositories.

## Migration

Establish baseline behavior and tests; propose scope, benefits, risks and rollback; obtain approval; migrate incrementally; independently compare behavior. Do not mix a large structural migration with unrelated features.
