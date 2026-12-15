# DEV-B — Cursor implementation handover

Read [root handover](../HANDOVER.md), [team plan](../docs/team-delivery-plan.md), [architecture](../docs/architecture.md), [execution policy](../docs/execution-policy.md) and [tracker](../tracking/tasks.json). Role assignment is provisional until T00. Follow approved scope and task dependencies. Do not modify other owners' files without reviewed coordination.

## Assigned tasks

### T24 — Cursor integration and manual fallback (P0)
- Dependencies: T01, T03; gates: D07, D09.
- Work: Map verified native capabilities; create minimal rules/skills/agent adapter; no SDK requirement
- Deliverables: adapters/cursor/, adapters/manual/, .cursor/
- Acceptance: Capability matrix; contract roundtrip and manual fallback; unsupported features explicit
- Review: No unsupported dispatch claims; approved launcher only

### T05 — Banking domain pack and invariants (P0)
- Dependencies: T01, T25; gates: D04.
- Work: Define operations, states, actors, ownership, authorization, idempotency and audit obligations
- Deliverables: knowledge/static/domain/, modules/domain/
- Acceptance: Owner-approved workflow fixture and invariant mapping
- Review: No inferred business certification

### T14 — Legacy scope and debt triage (P0)
- Dependencies: T08, T11; gates: D04, D06.
- Work: Apply change budget and risk routing to brownfield feature
- Deliverables: modules/verify/scope/, fixtures/legacy/
- Acceptance: Denied scope expansion; unrelated debt separated; related critical unknown escalated
- Review: Owner approval for exceptions; no broad refactor

### T20 — Approved parallel worker adapter (P1)
- Dependencies: T10, T11, T29; gates: D07, D09.
- Work: Use native parallel capability only if approved; compare sequential overhead
- Deliverables: adapters/cursor/parallel/
- Acceptance: Isolation, conflicting writes and stale proposals tests
- Review: Single writer preserved

### T22 — Adaptive model routing and advisory operations (P1)
- Dependencies: T07, T18; gates: D05, D08, D09.
- Work: Measure actual billing; manual selection fallback; approved import workflow
- Deliverables: modules/router/, operations docs
- Acceptance: Matched routing benefit and approved endpoint evidence
- Review: No unapproved provider or automatic web fetch

### T30 — Second framework/domain adapter (P1)
- Dependencies: T23, T29; gates: D01, D04.
- Work: Add one real adapter after MVP; measure effort and coverage
- Deliverables: adapters/language/, domain pack
- Acceptance: Core unchanged; contract and domain fixture tests
- Review: No speculative framework expansion

### T32 — Research and competitive evidence verification (P1)
- Dependencies: T00; gates: none.
- Work: Verify 2024+ bibliography in separately authorized research environment; remove unsupported claims
- Deliverables: research-basis.md, claim ledger
- Acceptance: Publisher metadata, research scope and claim ledger
- Review: No browsing from restricted workspace

## First session
Confirm identity, branch/base, authorized scope and available contracts. Report readiness, proposed PR, blockers and acceptance plan before code. Draft against mocks if blocked; do not claim completion. At close submit PR evidence and next action to DEV-A.
