# Project agent rules

Human owns business decisions, architecture changes and final acceptance. Ask for consequential unknowns; document smaller reversible assumptions.

Before coding: identify affected component, read relevant business rules, ADRs, contracts and version-matched tech notes. Respect existing architecture. Work within the approved task and permitted paths.

Implement with tests; use actual project-native verification tools. Review and testing should be independent of implementation; if unavailable, record that limitation and request human review. Never claim unrun tests passed.

Do not expose secrets or private information, weaken tests, overwrite unrelated changes or deploy/push without authorization. Record remaining technical debt with impact, owner and repayment conditions. Keep context minimal.
