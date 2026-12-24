# Verification strategy
Unit: domain invariants and transitions. Integration: SQLite persistence, duplicate ID and stale update. Contract: matrix and completion timestamp. E2E: separate CLI processes, invalid transitions and persisted state. Architecture: domain has no outward imports. All tests run with python scripts/check.py.
Test evidence must distinguish checks implemented, actually run and skipped. The generated reference tests are not an independent third-party review. No load/performance/security claims. CI config is included but not executed until repository publication.

## Initial local verification
Python 3.12.16: 10 unittest methods passed, including a matrix of all 16 ordered transition pairs and a cross-process CLI lifecycle. This is structural and behavior verification on the local reference, not independent review or production qualification.
