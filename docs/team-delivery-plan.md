# ATLAS V1.0.0 — Three-developer implementation and PR plan

This is a delivery addendum, not an architecture redesign. DEV-A is the project lead and sole merge coordinator. DEV-B and DEV-C are placeholders to be mapped to actual Git identities after T00. No task is complete and no environment approval is implied. All development uses synthetic fixtures until approved. Git/PR workflow requires an approved repository; if unavailable, use reviewed patch bundles with identical checks. Do not push enterprise source or evidence to an unapproved remote.

## Ownership and boundaries

| Owner | Owns | Must not change independently |
|---|---|---|
| DEV-A | Core, contracts, storage, graph, extraction, CVE, tool registry/Guard, context, planner, orchestrator, reconciliation, integration | Protected host policy or security approval without authorized reviewer |
| DEV-B | Cursor adapter, skills/rules content, banking domain pack, legacy scope adapter | Core state machine, graph schema, tool allowlist, canonical storage, mandatory gates |
| DEV-C | Trace, ledger, evidence fixture validator, verifier, recovery/uplift workflow, fixtures, benchmark and delivery documentation | Core, approved rules, gold labels after freeze, policy thresholds, release authorization |

Proposed exclusive implementation roots (confirm against existing repository in T00): DEV-A `core/`, `ports/`, `schemas/`, `tools/`, `adapters/extractors/`, `modules/map/`, `modules/intel/`, `modules/context/`, `modules/memory/`, `modules/planner/`, `modules/guard/`; DEV-B `.cursor/`, `adapters/cursor/`, `domain-packs/`, `modules/legacy/`, `skills/`, `rules/`; DEV-C `modules/trace/`, `modules/verify/`, `modules/ledger/`, `modules/recovery/`, `fixtures/evidence/`, `benchmarks/`, `tests/integration/`, `docs/delivery/`. Each owner keeps unit tests and fixtures under their own module or distinct `tests/<owner>/` paths. Shared schema fixtures belong to A; independent oracle fixtures belong to C and require approval before freeze. B proposes mandatory rules, A coordinates review; neither can relax them. C implements gate evaluation against approved contracts; A integrates it, not a second gate engine. Recovery policy and diagnostics belong to C; atomic storage/replay implementation belongs to A. Only A updates canonical tracking and integration manifests, with worker proposals submitted in PR descriptions or owner-specific notes.

## Foundation handoff (F00)

A publishes versioned graph node/edge, observation/coverage, advisory match, task/worker contract, tool request/result, evidence, event, gate result, project profile, domain invariant and evidence fixture envelopes; stable IDs, schema versions, revision/fingerprint, typed error and unknown/partial states. Define ports, fake adapters, minimal synthetic banking fixtures, expected outputs, write scopes and contract tests. Freeze after D06 approval; changes require a reviewed ADR and migration plan. B and C can draft content, tests and mocks before F00; they cannot claim task completion or run unapproved code. A must not invent real stack, permissions or advisory data.

## PR sequence and acceptance dependencies

The existing task DAG in `tracking/tasks.json` remains authoritative. A PR can be drafted before dependencies finish, but merge/acceptance requires the relevant tasks and gates, independent review, and authorized evidence. If a PR contains dependent tasks, validate them in internal topological order. Split PRs when one task is blocked. PR IDs are coordination labels, not task IDs.

| PR | Owner | Scope | Task IDs | Merge after |
|---|---|---|---|---|
| F00 | DEV-A | Readiness and contract freeze | T00 T01 T23 | None; D06 required for contract approval |
| A01 | DEV-A | Storage and guarded tools | T02 T03 | F00 |
| A02 | DEV-A | Discovery and extractor | T25 T04 | A01 |
| B01 | DEV-B | Cursor and domain packs | T24 T05 | F00 for draft; A01/A02 for acceptance |
| A03 | DEV-A | Attack Map and offline CVE | T06 T07 T08 | A02, B01 |
| A04 | DEV-A | Context and planner | T26 T09 T16 | A03 |
| A05 | DEV-A | Orchestration lifecycle | T10 | A04, B01 |
| C01 | DEV-C | Observability | T27 | A05; mock draft earlier |
| A06 | DEV-A | Reconciliation | T11 | C01 |
| B02 | DEV-B | Legacy scope and debt triage | T14 | A06 |
| C02 | DEV-C | Ledger and evidence fixture validation | T12 T13 | A06 |
| C03 | DEV-C | Static gate and evidence invalidation | T15 T17 | B02, C02 |
| C04 | DEV-C | Recovery and uplift | T28 | C03 |
| A07 | DEV-A | Integration QA | T29 | C04, A04 |
| C05 | DEV-C | Matched benchmark and demo | T18 | A07 |
| A08 | DEV-A | Release candidate and final handover | T19 | C05 |

## DEV-A detailed core build checklist

1. T00/T01/T23: inspect approved assets; identify actual stack and approved scripts; define schemas, static registry and ports; publish mock contracts and contract fixtures. Keep runtime-independent Core. Negative fixtures: duplicate IDs, dangling references, unsupported schema and malformed tool result.
2. T02/T03: implement JSON/JSONL storage interface, single-writer commit, revision conflict, atomic publication and recovery; guarded tool registry with pinned digests, typed arguments and approved launcher. Reject unknown tools, stale writes, paths outside approved roots, corrupt snapshots; no shell fallback. Host enforcement remains external and must be verified.
3. T25/T04: project profiling and one approved extractor adapter. Reuse existing scripts; parse source as data, not executable code. Record framework coverage, file fingerprints and source provenance; distinguish unsupported/partial extraction. Test synthetic API/function/dependency relationships and missing input.
4. T06: Atlas Map intended/observed/baseline graph, stable nodes and typed edges for APIs, functions, dependencies, data/trust boundaries, business operations and controls. Join B's domain pack through contract. Store provenance and uncertainty; graph query and adjacency index; compare expected graph fixture.
5. T07: Atlas Intel local advisory import with snapshot metadata, ecosystem-aware version matching, direct/transitive dependencies where resolved, stale/unknown status, source evidence and candidate reachability. Never equate match with exploitability; no arbitrary online lookup. Use synthetic advisory fixtures and supported ecosystem semantics; fail unknown if unsupported.
6. T08/T26: graph delta, reverse impact closure, content fingerprints, cache invalidation and context compilation; include mandatory rules regardless of relevance ranking. Compare incremental graph to full rebuild oracle, report missing coverage and widen scope if uncertain. Measure cold/warm latency and context size, not guessed savings.
7. T09/T16: validated DAG and worker contracts, business invariant obligations, scoped tools/rules/skills, change budget, risk candidates and escalation. Chain candidates are static hypotheses, not exploit proof. Reject cycles, stale graph revision, missing obligations and unauthorized scope. No live attack execution.
8. T10/T11: sequential dispatch via verified Cursor adapter or manual handoff; bounded retries and state transitions; accept scoped proposals, independently reconcile intended vs observed graph, reject stale/out-of-scope edits. Use C trace port; no duplicate runtime or autonomous dispatch claim.
9. T29/T19: integrate all approved PRs, run authorized end-to-end checks, review C benchmark and evidence, resolve regressions, update canonical tracker and release-candidate handover. Final QA is A's responsibility, but independent review is required for A-authored protected changes. External release authorization is not A's automatic right.

## DEV-B checklist

- T24: verify actual Cursor capabilities and native paths, build Cursor/manual adapter and bootstrap instructions. Draft skills for attack mapping, CVE analysis, business analysis, secure development and evidence review; use A's tool IDs and contracts, never call unapproved scripts. Rules/skills are instructions, not host enforcement. Test missing capabilities and manual fallback using mock contracts.
- T05: banking domain pack for the approved synthetic workflow, role/ownership/transaction invariants, state transitions, rule mappings and positive/negative examples. Domain owner must confirm applicability. Do not claim business certification.
- T14: legacy scope/debt triage adapter; distinguish pre-existing unrelated debt, affected debt and new risk; change budget and escalation. Do not rewrite Core or silently waive critical findings.
- Optional only after P0: T20 parallel Cursor adapter, T22 model-routing/advisory operations adapter (A retains CVE engine), T30 second framework/domain adapter, T32 research verification (approved external environment only). No optional feature blocks MVP.

## DEV-C checklist

- T27: trace envelope, error taxonomy and redacted diagnostics; mock event streams first. Avoid logging secrets, source or hidden model reasoning. Link task, graph revision and evidence.
- T12/T13: ledger and phase handoff, independent synthetic evidence fixture validation. Preserve provenance, coverage and source revision; reject stale, malformed or unmatched evidence and keep oracle labels isolated.
- T15/T17: static gate evaluation and external verification handoff; evidence invalidation on relevant source/policy/tool/advisory revision change. Negative cases: missing evidence, stale evidence, mandatory gate denial, incomplete coverage, unverified runtime. No claim of runtime safety.
- T28: targeted recovery coordination, bounded retry, checkpoint/replay tests against A storage, controlled uplift proposal workflow. Never self-approve or expand permissions.
- T18: matched baseline, independent oracle, synthetic greenfield and brownfield demos, actual metrics, failure cases and reproducible report. Freeze oracle before comparison; record NOT_RUN where execution is prohibited. Prepare delivery notes for A's final T19.

## Parallel working plan (seven-day hypothesis)

| Day | DEV-A | DEV-B | DEV-C | Integration target |
|---|---|---|---|---|
| 0–1 | T00, contracts/ports | Inventory Cursor; draft skills and domain fixtures | Draft oracle, trace/evidence fixtures and benchmark protocol | F00 reviewed; approved scope |
| 2 | Storage/Guard, discovery/extractor | Cursor/manual adapter and domain pack | Mock trace, ledger and evidence fixture validator | A01/A02/B01 when eligible |
| 3 | Graph, CVE, impact | Refine domain coverage and legacy fixtures | Mock gate, invalidation and recovery fixtures | A03 |
| 4 | Context, Planner, chain candidates, sequential lifecycle | Integration smoke review, legacy adapter draft | Trace integration | A04/A05/C01 |
| 5 | Reconciliation | Legacy triage integration | Ledger/evidence fixtures | A06/B02/C02 |
| 6 | Integration review, fixes | Review domain regressions and Cursor fallback | Static gate, invalidation, recovery | C03/C04/A07 |
| 7 | Final flow QA, release candidate | Demo support, independent review | Benchmark/demo and evidence report | C05/A08 |

This is a sequencing estimate, not a promise. A is the critical path and carries the largest workload; if delayed, cut P1/P2, keep one framework and one workflow, and ask B/C to prepare non-core fixtures or approved adapters rather than weaken gates. Drafts may proceed against frozen mock contracts; final acceptance cannot bypass the DAG. Re-estimate after inventory.

## Git/PR and review protocol

Use protected `main` and an integration branch `integration/atlas-mvp` if approved. Branch per PR from current integration head, e.g. `feat/A03-attack-map-cve`. No direct pushes to main, no force push of shared branches. A merges reviewed PRs into integration in dependency order; authors rebase/update and resolve their own conflicts within scope. No shared runtime KDB or secrets in Git. Use synthetic fixtures and per-branch state. If Git is not authorized, use approved patch review and a human-controlled integration workspace. A's PRs require C or B independent review (C default; B can substitute if independent and qualified); B/C PRs require A review. Protected policy/host approval requires authorized security owner, not just another developer. A is sole merge coordinator, not sole reviewer.

PR description must contain: PR ID/task IDs, scope/changed paths, contract version, dependencies and gates, test plan and PASS/FAIL/NOT_RUN with evidence, security impact, known limitations, rollback, tracker update proposal, reviewer and next action. No self-approval; no merge with failed required checks. If authorized execution unavailable, leave REVIEW/BLOCKED unless explicit approved static-only acceptance applies; never mark runtime tests passed. Do not edit central tracker concurrently. A updates it after merge and records commit/fingerprint. Use small PRs; avoid mega-PRs and unrelated refactors.

## Final integration QA owned by DEV-A

- Clean approved checkout and manifest/contract compatibility; no unapproved dependencies, tools or network actions.
- Greenfield: requirement -> domain -> intended graph -> risk/CVE -> DAG -> scoped worker -> observed graph -> drift -> evidence gate -> external handoff.
- Brownfield: baseline -> feature delta -> impact -> legacy debt/scope -> plan -> reconciliation -> gate; preserve unrelated code.
- Advisory-only update: approved local snapshot -> affected dependency -> impact review; no source change required.
- Negative cases: stale graph, malformed tool result, denied tool, out-of-scope proposal, missing mandatory evidence, stale advisory, interrupted checkpoint, unsupported framework and no subagents. Compare incremental vs full rebuild; test manual fallback.
- Review C's independent oracle and matched benchmark; report measured tokens/latency/cost/joint pass and limitations; no invented results.
- Resolve failures via scoped fix PRs; re-run affected and mandatory checks. Verify all required P0 tasks DONE with actual evidence, or report blocked/static-only scope accurately. A signs integration readiness; authorized security owner handles release approval. Merge integration to main only after required approvals; record exact commit and rollback point.

## Session handover for each developer

Read root HANDOVER.md and this plan. Declare DEV-A/B/C, assigned task, base commit, allowed paths, dependency status, gates and expected evidence. Start with T00 contribution or draft-only work if blocked. At session end submit owner-specific notes/PR description with actual changed files, evidence, blockers, improvement proposals and next action. A consolidates SESSION-STATE.md and tracking. Never treat this plan as execution authorization.

## Standalone scope
No commercial scanner dependency, adapter, import, fixture, demo step or product comparison. ATLAS produces its own findings using approved local tools and reasoning. Independent synthetic ground truth is held out from implementation agents; authorized external verification, if available, is distinct from ATLAS runtime. Offline CVE advisory snapshots remain in scope.
