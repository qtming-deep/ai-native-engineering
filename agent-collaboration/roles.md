# Human and agent collaboration

Human owns business, approval and acceptance. Lead coordinates scope, decisions, evidence and handoff. Research resolves context; implementation writes within scope; review examines correctness, architecture and risks; testing runs independent verification; delivery preserves evidence and debt records.

| Role | Inputs | Outputs |
|---|---|---|
| Lead | Intent and approvals | Task envelope, gates, summary |
| Research | Scope and existing files | Facts, sources, uncertainty, rule paths |
| Implementation | Approved task and contracts | Changes and self-check evidence |
| Review | Diff, contracts, scope | Severity-ranked findings |
| Testing | Acceptance criteria and actual changes | Commands, results, unresolved tests |
| Delivery | Approved results | Handoff and traceability records |

## Task envelope

Provide goal, in/out-of-scope, approved decisions, relevant paths, contracts, acceptance criteria, allowed tools, expected output and stop conditions. Workers must not expand scope or grant themselves privileges.

Use independent sessions for review/testing when available. Do not equate separate context with a security sandbox. For parallel work, isolate worktrees and assign merge ownership; human resolves consequential conflicts.
