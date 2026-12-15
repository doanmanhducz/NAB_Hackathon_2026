# Engineering principles
1. Small core, explicit ports, approved plugins. Avoid speculative abstractions and distributed services.
2. Deterministic first; LLM for ambiguous semantic reasoning, not version comparison or DAG validation.
3. Analyze once, update incrementally, and widen when coverage is uncertain.
4. Security invariants, mandatory checks and authorization outrank latency or token savings.
5. File-native by default; no live database access or mandatory third-party dependencies.
6. Every assertion carries provenance; every decision is traceable; unknown is a valid outcome.
7. Sequential-first, bounded parallelism only after isolation is demonstrated.
8. Fail closed on policy, stale state and critical missing evidence. Recover narrowly without bypassing gates.
9. Maintainability: stable contracts, versioned schemas, typed errors, fixture-driven tests, clear ownership and rollback.
10. Improve through measured proposals and independent approval, never autonomous policy mutation.

Design review checklist: Does the change reuse a native Cursor feature or approved script? Is it necessary for the vertical slice? Is the interface testable? Is there a simpler implementation? Does it preserve coverage and permission boundaries? Can it be rolled back? Is its benefit measured? Record tradeoffs in an ADR.
