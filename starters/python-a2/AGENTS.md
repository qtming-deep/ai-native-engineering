# TaskFlow / AI-native engineering contract

- Human owns requirements, architecture decisions, release and acceptance.
- For design/research requests, do not modify code. Identify relevant files and unknowns, research installed versions; submit alternatives and trade-offs.
- Before implementation, read the task, related business rule, contract, architecture, ADR and relevant tests; read .agents/rules/python.md only for Python changes.
- Domain is framework-free. Application defines inbound use cases and inner-owned repository port; infrastructure supplies SQLite, interfaces expose CLI; scripts compose dependencies.
- Do not invent features, introduce libraries, change approved contracts or broaden scope without approval.
- Prefer small changes and actual checks: python scripts/check.py. Report output and limitations. An independent reviewer/tester must be separate or explicitly declared unavailable.
- Never weaken tests to pass, skip required checks, overwrite unrelated changes, disclose secrets or push without permission. Record technical debt only if not blocking acceptance.
