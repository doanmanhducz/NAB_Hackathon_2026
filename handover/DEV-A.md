# DEV-A — Cursor implementation handover

Read [root handover](../HANDOVER.md), [team plan](../docs/team-delivery-plan.md), [architecture](../docs/architecture.md), [execution policy](../docs/execution-policy.md) and [tracker](../tracking/tasks.json). Role assignment is provisional until T00. Follow approved scope and task dependencies. Do not modify other owners' files without reviewed coordination.

## Assigned tasks

### T00 — Readiness and capability inventory (P0)
- Dependencies: none; gates: none.
- Work: Read docs, inspect only approved workspace metadata, prepare questions; no execution
- Deliverables: Readiness report and capability profile
- Acceptance: Capability matrix; inventory and scope report; unresolved decisions explicitly OPEN
- Review: No permissions inferred; missing approvals block dependent work

### T01 — Versioned contracts and synthetic fixtures (P0)
- Dependencies: T00; gates: D06.
- Work: Define graph, plan, worker, tool, event, evidence and gate envelopes; reject invalid references
- Deliverables: schemas/, fixtures/contracts/
- Acceptance: Schema validation positive/negative fixtures; stable IDs and unknown states
- Review: Independent contract review; draft allowed before D06

### T23 — Core ports and static plugin registry (P0)
- Dependencies: T01; gates: D06.
- Work: Define minimal interfaces, dependency direction, registry metadata; no dynamic imports
- Deliverables: core/, ports/, registry schema
- Acceptance: Fake adapter swap without core edits; incompatible manifest rejected
- Review: Contract tests and no speculative infrastructure

### T02 — File-native storage and recovery (P0)
- Dependencies: T01, T23; gates: D01, D07.
- Work: Implement immutable revisions, single writer, manifest pointer, query/index and recovery
- Deliverables: adapters/storage/, fixtures/storage/
- Acceptance: Atomic publication, crash windows, stale revisions, duplicate event and corruption fixtures
- Review: Authorized test evidence; no database dependency

### T03 — Guard and approved tool registry (P0)
- Dependencies: T01, T23; gates: D02, D07.
- Work: Implement typed requests, pinned registry, output bounds, canonical paths; verify host boundary
- Deliverables: policies/, tools/registry.json, guard/
- Acceptance: Denied path/network/command/modified tool cases; host enforcement evidence
- Review: Independent security owner review; no prompt-only enforcement

### T25 — Project discovery and profiling (P0)
- Dependencies: T03, T23; gates: D01, D04.
- Work: Inventory and fingerprint approved roots; detect stack and domain hints; record coverage
- Deliverables: modules/discovery/, fixtures/discovery/
- Acceptance: Known/mixed/unsupported framework and excluded path fixtures
- Review: Owner confirms domain; no live DB access

### T04 — Reuse first script and build extractor adapter (P0)
- Dependencies: T03, T25; gates: D01, D02.
- Work: Inventory old scripts; wrap approved one; add missing extraction only where necessary
- Deliverables: adapters/language/, tools/extractors/
- Acceptance: Original/wrapped output parity; route, function, control and dependency fixture coverage
- Review: Pin approved digest; unsupported constructs unknown

### T06 — Intended and observed baseline graph (P0)
- Dependencies: T02, T04, T05; gates: D06.
- Work: Build typed graph views, stable IDs, index, graph query and bounded traversal
- Deliverables: modules/map/, fixtures/graph/
- Acceptance: Gold node/edge comparison; provenance and partial coverage
- Review: Inferred and extracted edges separated

### T07 — Offline advisory import and CVE mapping (P0)
- Dependencies: T03, T06; gates: D08.
- Work: Normalize resolved packages; verify approved snapshot; match ecosystem versions; link evidence
- Deliverables: modules/intel/, fixtures/advisory/
- Acceptance: Version boundary, alias, stale, unsupported ecosystem and unknown reachability fixtures
- Review: No network; fictional demo data labeled

### T08 — Graph delta and impact closure (P0)
- Dependencies: T06; gates: D06.
- Work: Compute changed nodes/edges and reverse dependencies; broaden on uncertain coverage
- Deliverables: modules/map/impact/, fixtures/impact/
- Acceptance: Gold impacted closure including shared controls and unknowns
- Review: Full rebuild comparison; no unrelated refactor

### T26 — Incremental indexing and context compilation (P0)
- Dependencies: T08, T07; gates: D06.
- Work: Implement content keys, scoped retrieval, lazy skill selection, budgets and fallback
- Deliverables: modules/context/, adapters/storage/indexes/
- Acceptance: Cold/warm fixture parity; policy included; stale cache invalidated; truncation explicit
- Review: Security coverage parity before optimization

### T09 — Adaptive Planner and task DAG (P0)
- Dependencies: T05, T08, T26; gates: D05, D06.
- Work: Build structured plan proposal and worker contract; use approved model or manual plan
- Deliverables: modules/planner/, fixtures/plans/
- Acceptance: Reject cycles, invalid scope, missing mandatory rule and unknown critical evidence
- Review: Core validates; planner cannot grant permissions

### T10 — Sequential Core and dispatch lifecycle (P0)
- Dependencies: T02, T03, T09, T24; gates: D07.
- Work: Implement state transitions, ready queue and manual/Cursor-mediated dispatch
- Deliverables: core/, adapters/manual/
- Acceptance: Resume, approval, budget, retry, dependency and failure tests
- Review: No autonomous spawning claim; persist accepted transitions

### T11 — Worker reconciliation and drift (P0)
- Dependencies: T04, T10, T27; gates: D06.
- Work: Re-extract observed delta independently; compare intended graph and change budget
- Deliverables: modules/verify/reconcile/
- Acceptance: Stale proposal, drift, out-of-scope patch and missing evidence tests
- Review: Worker cannot self-approve high-risk change

### T16 — Business chain-risk candidate reasoning (P0)
- Dependencies: T05, T08; gates: D04.
- Work: Link conditions, controls, shared invariant and evidence; bound graph traversal
- Deliverables: modules/domain/risk/, fixtures/chains/
- Acceptance: Supported, contradicted and unknown chain fixtures
- Review: No live exploit requests or exploitability claim

### T29 — Maintainability and integration QA (P0)
- Dependencies: T23, T24, T28, T16; gates: D06, D07.
- Work: Review coupling, schemas, docs, migration, regression and recovery; resolve P0 defects
- Deliverables: QA report, contract test evidence
- Acceptance: Adapter swap, dependency direction, both flow walkthroughs and denial evidence
- Review: No DONE on unexecuted tests

### T19 — Release candidate docs and handover (P0)
- Dependencies: T18; gates: D06.
- Work: Review docs, tracker, package manifest, acceptance matrix and rollback
- Deliverables: README, HANDOVER, SESSION-STATE, release notes
- Acceptance: Clean setup walkthrough; traceable evidence; open blockers and exact next action
- Review: Design/demo readiness distinct from production release

### T21 — Cross-repo and richer CPG adapter (P1)
- Dependencies: T04, T16, T29; gates: D01, D07.
- Work: Reuse approved analyzer; link authorized service contracts
- Deliverables: adapters/language/cpg/
- Acceptance: ACL, unsupported edges and gold graph coverage
- Review: No cross-project data leakage

### T31 — Optional database storage adapter (P2)
- Dependencies: T02, T29; gates: D01, D07, D11.
- Work: Only in separately approved environment; keep file-native baseline
- Deliverables: adapters/storage/optional/
- Acceptance: Same storage contract, recovery and security parity; measured benefit
- Review: No live customer DB connection; no mandatory dependency

## First session
Confirm identity, branch/base, authorized scope and available contracts. Report readiness, proposed PR, blockers and acceptance plan before code. Draft against mocks if blocked; do not claim completion. At close submit PR evidence and next action to DEV-A.
