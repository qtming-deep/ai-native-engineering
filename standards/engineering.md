# Engineering standards

- Prefer clear names, small cohesive modules, explicit public contracts and meaningful type information where the language supports it.
- Comments explain why, constraints and non-obvious behavior; do not repeat the code.
- Respect existing language conventions, native build structure and actual dependency versions.
- Keep domain invariants independent of transports and storage in A2 designs.
- Avoid premature framework abstractions. Validate input at appropriate boundaries, propagate meaningful errors, and avoid leaking sensitive information.
- Keep code, contracts and tests consistent; change approved contracts only through appropriate decision and review.
- Use minimal diffs; preserve unrelated user changes; never perform destructive migration without approval.
- Documentation is an engineering asset: factual, versioned, actionable and proportionate to complexity.
