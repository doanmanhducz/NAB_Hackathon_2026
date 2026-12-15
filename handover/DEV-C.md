# DEV-C — Cursor implementation handover

Read [root handover](../HANDOVER.md), [team plan](../docs/team-delivery-plan.md), [architecture](../docs/architecture.md), [execution policy](../docs/execution-policy.md) and [tracker](../tracking/tasks.json). Role assignment is provisional until T00. Follow approved scope and task dependencies. Do not modify other owners' files without reviewed coordination.

## Assigned tasks

### T27 — Observability and error taxonomy (P0)
- Dependencies: T10; gates: D07.
- Work: Add trace IDs, structured events, typed errors, bounded metrics
- Deliverables: modules/trace/, fixtures/trace/
- Acceptance: Trace failure from requirement to gate; redaction fixture
- Review: No raw secrets/source in default logs

### T12 — Security ledger and phase handoff (P0)
- Dependencies: T11; gates: D06.
- Work: Implement ledger lifecycle, evidence references and generated handoff
- Deliverables: modules/trace/, docs generation
- Acceptance: Threat-to-rule-to-action-to-evidence trace with residual risk
- Review: No static/runtime conflation

### T13 — Independent evidence fixture validation (P0)
- Dependencies: T03, T12; gates: D03.
- Work: Validate synthetic evidence envelopes against frozen source revisions; preserve provenance and uncertainty
- Deliverables: modules/verify/fixtures/, fixtures/evidence/
- Acceptance: Valid, stale, malformed and unmatched evidence fixtures; reject gold-label leakage
- Review: No synthetic fixture presented as actual runtime evidence

### T15 — Static gate and external handoff (P0)
- Dependencies: T12, T13, T14; gates: D06, D07.
- Work: Implement gate statuses and approved external evidence import contract
- Deliverables: modules/verify/gates/
- Acceptance: Missing evidence blocks; external verification pending; no self-release
- Review: Independent release authority remains external

### T17 — Evidence invalidation and targeted QA (P0)
- Dependencies: T12, T15, T26; gates: D06.
- Work: Implement evidence keys, reuse, invalidation and targeted independent checks
- Deliverables: modules/verify/evidence/
- Acceptance: Changed source, policy, advisory and config stale affected evidence; mandatory gates retained
- Review: Unknown coverage broadens invalidation

### T28 — Recovery and controlled uplift workflow (P0)
- Dependencies: T10, T27, T17; gates: D07.
- Work: Integrate targeted recovery and proposal-only uplift queue
- Deliverables: core/recovery/, tracking/improvements.json
- Acceptance: Crash/retry/circuit-breaker fixtures; improvement proposal and rejected policy change
- Review: Independent review required; no self-granted execution

### T18 — Matched benchmark and demo (P0)
- Dependencies: T15, T16, T17, T29; gates: D04, D05, D10.
- Work: Run authorized baseline/ablation; show greenfield and brownfield; report failures
- Deliverables: benchmark protocol/results, demo evidence
- Acceptance: Raw runs, cold/warm measurements and independent oracle or explicit static-only limitation
- Review: No fabricated savings or security pass

## First session
Confirm identity, branch/base, authorized scope and available contracts. Report readiness, proposed PR, blockers and acceptance plan before code. Draft against mocks if blocked; do not claim completion. At close submit PR evidence and next action to DEV-A.

## Standalone scope
No commercial scanner dependency, adapter, import, fixture, demo step or product comparison. ATLAS produces its own findings using approved local tools and reasoning. Independent synthetic ground truth is held out from implementation agents; authorized external verification, if available, is distinct from ATLAS runtime. Offline CVE advisory snapshots remain in scope.
