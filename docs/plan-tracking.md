# ATLAS V1.0.0 — Implementation plan and tracking
33 work packages; all TODO. Seven-day MVP is a planning hypothesis, not a deadline guarantee. Phase 0 readiness comes first. P0 is the vertical slice; P1/P2 are optional and must not displace security controls. Provisional role owners are assigned in tasks.json; confirm actual identities and estimates after inventory. Machine-readable tracker: [tasks](../tracking/tasks.json), [decisions](../tracking/decisions.json), [tracking protocol](../tracking/README.md).

## Decision gates
- **D01 (OPEN):** Target stack, approved Python/runtime, filesystem locking and atomic rename semantics.
- **D02 (OPEN):** Existing scripts inventory, review, pinned digests and tool approval.
- **D03 (OPEN):** Independent synthetic evidence fixture provenance, permitted data and oracle isolation.
- **D04 (OPEN):** Synthetic banking workflow, owner-approved invariants and independent oracle or static-only scope.
- **D05 (OPEN):** Approved model endpoint, source classification, retention and billing; or manual-only plan.
- **D06 (OPEN):** Contract/schema and static/release gate policy approval.
- **D07 (OPEN):** Host enforcement, allowed roots, approved launcher and authorized test runner.
- **D08 (OPEN):** Advisory curator, snapshot integrity, coverage and freshness policy; or synthetic-only scope.
- **D09 (OPEN):** Cursor installed version, native capabilities, internal storage restrictions and enterprise policy.
- **D10 (OPEN):** Benchmark protocol, baseline, budgets, independent oracle and thresholds approved before runs.
- **D11 (OPEN):** Separate approval for optional database adapter in non-restricted environment.

## Milestones and exit gates
| Phase | Exit condition |
|---|---|
| 0 | Readiness report; unknowns and authorized scope explicit |
| 1 | Contracts, ports, storage, Guard and Cursor/manual integration reviewed |
| 2 | One approved framework, domain profile and baseline/intended graph |
| 3 | Offline CVE match, impact closure, context and validated plan |
| 4 | Sequential dispatch, trace and independent reconciliation |
| 5 | Ledger, evidence fixtures and legacy scope gate |
| 6 | Static gate, chain candidates, evidence invalidation, recovery and QA |
| 7 | Authorized benchmark or documented static-only demo, handover |

## Dependency map
| ID | Phase | Priority | Task | Dependencies | Decision gates | Initial status |
|---|---|---|---|---|---|---|
| T00 | 0 | P0 | Readiness and capability inventory | — | — | TODO |
| T01 | 1 | P0 | Versioned contracts and synthetic fixtures | T00 | D06 | TODO |
| T23 | 1 | P0 | Core ports and static plugin registry | T01 | D06 | TODO |
| T02 | 1 | P0 | File-native storage and recovery | T01, T23 | D01, D07 | TODO |
| T03 | 1 | P0 | Guard and approved tool registry | T01, T23 | D02, D07 | TODO |
| T24 | 1 | P0 | Cursor integration and manual fallback | T01, T03 | D07, D09 | TODO |
| T25 | 2 | P0 | Project discovery and profiling | T03, T23 | D01, D04 | TODO |
| T04 | 2 | P0 | Reuse first script and build extractor adapter | T03, T25 | D01, D02 | TODO |
| T05 | 2 | P0 | Banking domain pack and invariants | T01, T25 | D04 | TODO |
| T06 | 2 | P0 | Intended and observed baseline graph | T02, T04, T05 | D06 | TODO |
| T07 | 3 | P0 | Offline advisory import and CVE mapping | T03, T06 | D08 | TODO |
| T08 | 3 | P0 | Graph delta and impact closure | T06 | D06 | TODO |
| T26 | 3 | P0 | Incremental indexing and context compilation | T08, T07 | D06 | TODO |
| T09 | 3 | P0 | Adaptive Planner and task DAG | T05, T08, T26 | D05, D06 | TODO |
| T10 | 4 | P0 | Sequential Core and dispatch lifecycle | T02, T03, T09, T24 | D07 | TODO |
| T27 | 4 | P0 | Observability and error taxonomy | T10 | D07 | TODO |
| T11 | 4 | P0 | Worker reconciliation and drift | T04, T10, T27 | D06 | TODO |
| T12 | 5 | P0 | Security ledger and phase handoff | T11 | D06 | TODO |
| T13 | 5 | P0 | Independent evidence fixture validation | T03, T12 | D03 | TODO |
| T14 | 5 | P0 | Legacy scope and debt triage | T08, T11 | D04, D06 | TODO |
| T15 | 6 | P0 | Static gate and external handoff | T12, T13, T14 | D06, D07 | TODO |
| T16 | 6 | P0 | Business chain-risk candidate reasoning | T05, T08 | D04 | TODO |
| T17 | 6 | P0 | Evidence invalidation and targeted QA | T12, T15, T26 | D06 | TODO |
| T28 | 6 | P0 | Recovery and controlled uplift workflow | T10, T27, T17 | D07 | TODO |
| T29 | 6 | P0 | Maintainability and integration QA | T23, T24, T28, T16 | D06, D07 | TODO |
| T18 | 7 | P0 | Matched benchmark and demo | T15, T16, T17, T29 | D04, D05, D10 | TODO |
| T19 | 7 | P0 | Release candidate docs and handover | T18 | D06 | TODO |
| T20 | Later | P1 | Approved parallel worker adapter | T10, T11, T29 | D07, D09 | TODO |
| T21 | Later | P1 | Cross-repo and richer CPG adapter | T04, T16, T29 | D01, D07 | TODO |
| T22 | Later | P1 | Adaptive model routing and advisory operations | T07, T18 | D05, D08, D09 | TODO |
| T30 | Later | P1 | Second framework/domain adapter | T23, T29 | D01, D04 | TODO |
| T31 | Later | P2 | Optional database storage adapter | T02, T29 | D01, D07, D11 | TODO |
| T32 | Later | P1 | Research and competitive evidence verification | T00 | — | TODO |

## Detailed work packages

### T00 — Readiness and capability inventory
- Work: Read docs, inspect only approved workspace metadata, prepare questions; no execution.
- Deliverables: Readiness report and capability profile.
- Acceptance evidence: Capability matrix; inventory and scope report; unresolved decisions explicitly OPEN.
- Review / stop condition: No permissions inferred; missing approvals block dependent work.

### T01 — Versioned contracts and synthetic fixtures
- Work: Define graph, plan, worker, tool, event, evidence and gate envelopes; reject invalid references.
- Deliverables: schemas/, fixtures/contracts/.
- Acceptance evidence: Schema validation positive/negative fixtures; stable IDs and unknown states.
- Review / stop condition: Independent contract review; draft allowed before D06.

### T23 — Core ports and static plugin registry
- Work: Define minimal interfaces, dependency direction, registry metadata; no dynamic imports.
- Deliverables: core/, ports/, registry schema.
- Acceptance evidence: Fake adapter swap without core edits; incompatible manifest rejected.
- Review / stop condition: Contract tests and no speculative infrastructure.

### T02 — File-native storage and recovery
- Work: Implement immutable revisions, single writer, manifest pointer, query/index and recovery.
- Deliverables: adapters/storage/, fixtures/storage/.
- Acceptance evidence: Atomic publication, crash windows, stale revisions, duplicate event and corruption fixtures.
- Review / stop condition: Authorized test evidence; no database dependency.

### T03 — Guard and approved tool registry
- Work: Implement typed requests, pinned registry, output bounds, canonical paths; verify host boundary.
- Deliverables: policies/, tools/registry.json, guard/.
- Acceptance evidence: Denied path/network/command/modified tool cases; host enforcement evidence.
- Review / stop condition: Independent security owner review; no prompt-only enforcement.

### T24 — Cursor integration and manual fallback
- Work: Map verified native capabilities; create minimal rules/skills/agent adapter; no SDK requirement.
- Deliverables: adapters/cursor/, adapters/manual/, .cursor/.
- Acceptance evidence: Capability matrix; contract roundtrip and manual fallback; unsupported features explicit.
- Review / stop condition: No unsupported dispatch claims; approved launcher only.

### T25 — Project discovery and profiling
- Work: Inventory and fingerprint approved roots; detect stack and domain hints; record coverage.
- Deliverables: modules/discovery/, fixtures/discovery/.
- Acceptance evidence: Known/mixed/unsupported framework and excluded path fixtures.
- Review / stop condition: Owner confirms domain; no live DB access.

### T04 — Reuse first script and build extractor adapter
- Work: Inventory old scripts; wrap approved one; add missing extraction only where necessary.
- Deliverables: adapters/language/, tools/extractors/.
- Acceptance evidence: Original/wrapped output parity; route, function, control and dependency fixture coverage.
- Review / stop condition: Pin approved digest; unsupported constructs unknown.

### T05 — Banking domain pack and invariants
- Work: Define operations, states, actors, ownership, authorization, idempotency and audit obligations.
- Deliverables: knowledge/static/domain/, modules/domain/.
- Acceptance evidence: Owner-approved workflow fixture and invariant mapping.
- Review / stop condition: No inferred business certification.

### T06 — Intended and observed baseline graph
- Work: Build typed graph views, stable IDs, index, graph query and bounded traversal.
- Deliverables: modules/map/, fixtures/graph/.
- Acceptance evidence: Gold node/edge comparison; provenance and partial coverage.
- Review / stop condition: Inferred and extracted edges separated.

### T07 — Offline advisory import and CVE mapping
- Work: Normalize resolved packages; verify approved snapshot; match ecosystem versions; link evidence.
- Deliverables: modules/intel/, fixtures/advisory/.
- Acceptance evidence: Version boundary, alias, stale, unsupported ecosystem and unknown reachability fixtures.
- Review / stop condition: No network; fictional demo data labeled.

### T08 — Graph delta and impact closure
- Work: Compute changed nodes/edges and reverse dependencies; broaden on uncertain coverage.
- Deliverables: modules/map/impact/, fixtures/impact/.
- Acceptance evidence: Gold impacted closure including shared controls and unknowns.
- Review / stop condition: Full rebuild comparison; no unrelated refactor.

### T26 — Incremental indexing and context compilation
- Work: Implement content keys, scoped retrieval, lazy skill selection, budgets and fallback.
- Deliverables: modules/context/, adapters/storage/indexes/.
- Acceptance evidence: Cold/warm fixture parity; policy included; stale cache invalidated; truncation explicit.
- Review / stop condition: Security coverage parity before optimization.

### T09 — Adaptive Planner and task DAG
- Work: Build structured plan proposal and worker contract; use approved model or manual plan.
- Deliverables: modules/planner/, fixtures/plans/.
- Acceptance evidence: Reject cycles, invalid scope, missing mandatory rule and unknown critical evidence.
- Review / stop condition: Core validates; planner cannot grant permissions.

### T10 — Sequential Core and dispatch lifecycle
- Work: Implement state transitions, ready queue and manual/Cursor-mediated dispatch.
- Deliverables: core/, adapters/manual/.
- Acceptance evidence: Resume, approval, budget, retry, dependency and failure tests.
- Review / stop condition: No autonomous spawning claim; persist accepted transitions.

### T27 — Observability and error taxonomy
- Work: Add trace IDs, structured events, typed errors, bounded metrics.
- Deliverables: modules/trace/, fixtures/trace/.
- Acceptance evidence: Trace failure from requirement to gate; redaction fixture.
- Review / stop condition: No raw secrets/source in default logs.

### T11 — Worker reconciliation and drift
- Work: Re-extract observed delta independently; compare intended graph and change budget.
- Deliverables: modules/verify/reconcile/.
- Acceptance evidence: Stale proposal, drift, out-of-scope patch and missing evidence tests.
- Review / stop condition: Worker cannot self-approve high-risk change.

### T12 — Security ledger and phase handoff
- Work: Implement ledger lifecycle, evidence references and generated handoff.
- Deliverables: modules/trace/, docs generation.
- Acceptance evidence: Threat-to-rule-to-action-to-evidence trace with residual risk.
- Review / stop condition: No static/runtime conflation.

### T13 — Independent evidence fixture validation
- Work: Validate synthetic evidence envelopes against frozen source revisions; preserve provenance and uncertainty.
- Deliverables: modules/verify/fixtures/, fixtures/evidence/.
- Acceptance evidence: Valid, stale, malformed and unmatched evidence fixtures; reject gold-label leakage.
- Review / stop condition: No synthetic fixture presented as actual runtime evidence.

### T14 — Legacy scope and debt triage
- Work: Apply change budget and risk routing to brownfield feature.
- Deliverables: modules/verify/scope/, fixtures/legacy/.
- Acceptance evidence: Denied scope expansion; unrelated debt separated; related critical unknown escalated.
- Review / stop condition: Owner approval for exceptions; no broad refactor.

### T15 — Static gate and external handoff
- Work: Implement gate statuses and approved external evidence import contract.
- Deliverables: modules/verify/gates/.
- Acceptance evidence: Missing evidence blocks; external verification pending; no self-release.
- Review / stop condition: Independent release authority remains external.

### T16 — Business chain-risk candidate reasoning
- Work: Link conditions, controls, shared invariant and evidence; bound graph traversal.
- Deliverables: modules/domain/risk/, fixtures/chains/.
- Acceptance evidence: Supported, contradicted and unknown chain fixtures.
- Review / stop condition: No live exploit requests or exploitability claim.

### T17 — Evidence invalidation and targeted QA
- Work: Implement evidence keys, reuse, invalidation and targeted independent checks.
- Deliverables: modules/verify/evidence/.
- Acceptance evidence: Changed source, policy, advisory and config stale affected evidence; mandatory gates retained.
- Review / stop condition: Unknown coverage broadens invalidation.

### T28 — Recovery and controlled uplift workflow
- Work: Integrate targeted recovery and proposal-only uplift queue.
- Deliverables: core/recovery/, tracking/improvements.json.
- Acceptance evidence: Crash/retry/circuit-breaker fixtures; improvement proposal and rejected policy change.
- Review / stop condition: Independent review required; no self-granted execution.

### T29 — Maintainability and integration QA
- Work: Review coupling, schemas, docs, migration, regression and recovery; resolve P0 defects.
- Deliverables: QA report, contract test evidence.
- Acceptance evidence: Adapter swap, dependency direction, both flow walkthroughs and denial evidence.
- Review / stop condition: No DONE on unexecuted tests.

### T18 — Matched benchmark and demo
- Work: Run authorized baseline/ablation; show greenfield and brownfield; report failures.
- Deliverables: benchmark protocol/results, demo evidence.
- Acceptance evidence: Raw runs, cold/warm measurements and independent oracle or explicit static-only limitation.
- Review / stop condition: No fabricated savings or security pass.

### T19 — Release candidate docs and handover
- Work: Review docs, tracker, package manifest, acceptance matrix and rollback.
- Deliverables: README, HANDOVER, SESSION-STATE, release notes.
- Acceptance evidence: Clean setup walkthrough; traceable evidence; open blockers and exact next action.
- Review / stop condition: Design/demo readiness distinct from production release.

### T20 — Approved parallel worker adapter
- Work: Use native parallel capability only if approved; compare sequential overhead.
- Deliverables: adapters/cursor/parallel/.
- Acceptance evidence: Isolation, conflicting writes and stale proposals tests.
- Review / stop condition: Single writer preserved.

### T21 — Cross-repo and richer CPG adapter
- Work: Reuse approved analyzer; link authorized service contracts.
- Deliverables: adapters/language/cpg/.
- Acceptance evidence: ACL, unsupported edges and gold graph coverage.
- Review / stop condition: No cross-project data leakage.

### T22 — Adaptive model routing and advisory operations
- Work: Measure actual billing; manual selection fallback; approved import workflow.
- Deliverables: modules/router/, operations docs.
- Acceptance evidence: Matched routing benefit and approved endpoint evidence.
- Review / stop condition: No unapproved provider or automatic web fetch.

### T30 — Second framework/domain adapter
- Work: Add one real adapter after MVP; measure effort and coverage.
- Deliverables: adapters/language/, domain pack.
- Acceptance evidence: Core unchanged; contract and domain fixture tests.
- Review / stop condition: No speculative framework expansion.

### T31 — Optional database storage adapter
- Work: Only in separately approved environment; keep file-native baseline.
- Deliverables: adapters/storage/optional/.
- Acceptance evidence: Same storage contract, recovery and security parity; measured benefit.
- Review / stop condition: No live customer DB connection; no mandatory dependency.

### T32 — Research and competitive evidence verification
- Work: Verify 2024+ bibliography in separately authorized research environment; remove unsupported claims.
- Deliverables: research-basis.md, claim ledger.
- Acceptance evidence: Publisher metadata, research scope and claim ledger.
- Review / stop condition: No browsing from restricted workspace.

## Definition of done and scope control
Every task needs a scoped change, evidence, reviewer and tracker update. For P0 completion, both greenfield and brownfield must be demonstrated; graph provenance, offline matching, scope guard, ledger, static gate, recovery and external verification status must be explicit. If authorized execution or independent oracle is unavailable, deliver a labeled manual/static-only walkthrough and leave affected runtime tasks BLOCKED or REVIEW. Never claim full MVP completion. Cut parallelism, additional frameworks, optional database, SDK and routing first. Do not cut security controls. T32 may proceed independently only in an approved research environment; verify claims before external pitch. At every session close, update tracker and SESSION-STATE.md; record ADRs for changes.


## Three-developer delivery addendum
See [../docs/team-delivery-plan.md](../docs/team-delivery-plan.md) and the canonical `tracking/team-plan.json` for ownership, PR sequencing and role handovers. DEV-A is the sole merge coordinator and canonical tracker writer; independent review and enterprise approvals remain mandatory. All tasks remain TODO and all gates OPEN. The task DAG and role ownership are retained; T13 and D03 now cover independent evidence fixtures. No commercial scanner integration is in scope.
