# Project blueprints / 项目目录蓝图

A1: start with a README, AGENTS.md, relevant source/test layout and minimal task or contract notes. Respect the language's normal build setup.

A2 reference (illustrative Python-style source layout):

```text
project/
  AGENTS.md
  README.md
  .agents/skills/
  docs/
    business/
    requirements/
    architecture/
    adr/
    contracts/
    technology/
    tasks/
    technical-debt/
    testing/
    operations/
  src/project_name/
    domain/
    application/
    infrastructure/
    interfaces/
  tests/
    unit/
    integration/
    contract/
    e2e/
  configs/
  scripts/
  .github/workflows/
```

Create only directories with actual artifacts. Preserve equivalent existing structure. A3 may use independent service roots with explicit shared contracts and service-level observability and deployment; do not add distributed components without documented need.

Start with [AGENTS.md](AGENTS.md) and copy or adapt [document templates](../documents/README.md). The example is a blueprint, not a runnable project scaffold.

## Runnable starter

For a full working A2 baseline use [Python A2](../../starters/python-a2/README.md) and the [handbook](../../guides/README.md). The lightweight blueprints above remain useful when A2 is unnecessary.
