# ATLAS V1.0.0 — T00 Cursor readiness and design QA
2026-12-15 · F00 draft · Authoring baseline: `4d64d80` plus the local blueprint · Review: pending

## What exists
Reviewed all 42 design-package files: root handover and package metadata, 28 design/QA documents, three role handovers, and five tracking files. There is no harness runtime, `.cursor/` integration, schema, approved script, test suite, target repository, curated advisory snapshot, or held-out oracle in the starting package. The Git base is `4d64d80`; the pre-existing working-tree deletion of `RANDOM.md` is outside this review. See the [package manifest](../manifest.sha256.json) for the published baseline; the base commit does not identify the initial untracked design files.

ATLAS is a defensive development loop: pin the requirement and source revision, define expected behavior, scope the change, reconcile proposed versus observed behavior, and hand off evidence to an independent reviewer. Cursor is the primary interaction surface; the portable core is not an IDE or an autonomous dispatch service. The owner is DEV-A; DEV-B and independent reviewer DEV-C are not yet named.

## Capability profile
These are observations, not enterprise approvals. No ATLAS capability is currently classified `SUPPORTED_APPROVED`.

- Cursor build/version — `UNKNOWN`; this IDE session is available, but its installed build and policy were not verified.
- Project rules and `AGENTS.md` — workspace guidance is present in this session. Native project-rule loading, scoping, precedence and approval are `UNKNOWN`.
- Skills and agents — this session advertises skills and a coding agent, but repo skill discovery, custom agents and approved task dispatch are `UNKNOWN`. The M0 prompt is explicitly attached; it does not rely on discovery.
- Subagents and hooks — a subagent interface is advertised, but isolation, permission inheritance and approval are `UNKNOWN`; hook support/configuration is `UNKNOWN`. Neither is needed for the draft.
- File access — design reads and local authoring are available. Host restrictions, approved roots, symlink handling, single-writer enforcement and target access are `UNKNOWN`.
- Launcher/test runner — `UNKNOWN`; no approved entrypoint, digest or denial evidence supplied. Git delivery is separate from target tool authorization.
- Model and data — inference is available for this session; endpoint, approved catalog, retention, source classification and billing for ATLAS are `UNKNOWN`.
- Indexing/internal storage — `UNKNOWN`; no approval for target indexing, caches or Cursor bookkeeping. Local file-native ATLAS state does not establish how Cursor stores data.
- SDK and automated dispatch — `UNKNOWN` and not in the draft; no runtime or API assumption.

## Gaps to close
1. **P0 — integrated tool execution has no verified boundary.** D07/D09 must separate what the IDE exposes from what host policy actually denies. Confirm roots, tool allowlist, launcher and authorized runner before M1. Rule and hook configuration cannot prove denial.
2. **P0 — shape checks cannot answer semantic questions.** D06 needs a distinction between structural validation and checks of references, revision matches, evidence lineage, reviewer independence and mandatory obligations. A JSON Schema success is not a gate success. Define typed failures and tests for each layer before freezing F00.
3. **P0 — one gate status can hide two facts.** [Architecture](architecture.md) and [documentation strategy](documentation-strategy.md) distinguish static readiness and external verification but do not specify a common machine-readable representation for both at once. For D06 review, propose separate static, external and release outcomes with a blocking reason; keep external release authority unchanged.
4. **P0 — commit and recovery need exact invariants.** [Storage](knowledge-base.md) and [recovery](recovery-strategy.md) describe crash windows but do not settle lock ownership or event replay semantics across restart. In T02 specify when publication is durable, duplicate-event behavior, and operator action after invalid `CURRENT`; test on the approved filesystem. Source and graph revisions need separate checks in M1.
5. **P1 — the PR plan is ambiguous about completion.** [F00](team-delivery-plan.md) bundles T00, T01 and T23; waiting for a single all-or-nothing merge can leave T00 unaccepted and successors blocked. Review T00 independently before freezing schemas. B01’s abbreviated `merge_after` does not express that T25 (in A02) precedes T05 and T03 (in A01) precedes T24. Use the canonical task DAG, including internal topological review for bundled tasks; do not treat the PR labels as executable scheduling data.
6. **P1 — research claims still need independent verification.** Project and tracker baseline labels are now aligned at 1.0.0, and the research gap no longer calls for commercial validation. Independent verification of the remaining bibliography and claims is still open; do not make novelty, performance, production, or commercial comparison claims.

## Open decisions for DEV-A to route
- **D01:** Which first framework/runtime and filesystem are authorized? Obtain atomic rename and locking evidence.
- **D02:** Is there an existing script to reuse? Supply reviewed version, digest, inputs, outputs and side effects.
- **D03:** Who owns the separate fixture/oracle and how is access isolated from authors?
- **D04:** Which synthetic banking flow and invariant set may be demonstrated? Is the deliverable static-only or is there an independent oracle?
- **D05:** Which endpoint and data classification, retention and billing terms apply, or is planning manual?
- **D06:** Who will review F00 contracts, semantic checks and the static/external gate policy?
- **D07:** Who owns host restrictions, approved roots, launcher and the authorized test runner?
- **D08:** Who curates and verifies advisory imports, or should the demo use fictional data only?
- **D09:** What is the installed Cursor build and what policy applies to native features, indexing and internal storage?
- **D10:** What baseline, budget, oracle, metrics and preregistered thresholds will the benchmark use?
- **D11:** Is the optional database adapter out of scope? No decision is needed for M0/M1 baseline.

## First eligible work and handoff
T00 has no dependencies or decision gate. Proposed status: `REVIEW`, not `DONE`. Acceptance: match the inventory to the original package, preserve `UNKNOWN` capability statuses and all eleven `OPEN` decisions, and have DEV-C (or an independent qualified reviewer) confirm that no permission or runtime evidence is implied. Evidence: this report; [M0 draft](../adapters/manual/README.md); [session record](../SESSION-STATE.md). Inventory and desk review are static; executable and independent verification are `NOT_RUN`.

The preliminary F00 artifacts are `adapters/manual/README.md`, `adapters/manual/cursor-prompt.md`, `schemas/drafts/m0-review.schema.json`, and `fixtures/manual-review/`. They describe a human-directed, synthetic QA review, not T24 acceptance, approved contracts, tooling or release policy. Desk-check the ready, stale and missing-evidence cases without treating expected outputs as an oracle. Estimated effort for this first draft and desk review: 2–4 engineering hours, excluding external review.

Next: DEV-A records the T00 review in `tracking/tasks.json` once reviewed. Draft T01 remains allowed; formal T01 acceptance requires T00 accepted and D06 approved. Proposed next files are `schemas/{graph,plan,worker,tool,event,evidence,gate}.schema.json` and `fixtures/contracts/`; require positive shape cases and negative malformed, incompatible-version, duplicate-ID, stale-revision and dangling-reference cases. Include an authorized test plan and independent contract review before freezing. Do not start T23 or promote M0 to native integration on the strength of the draft.

Uplift proposal for owner review: make the visible handoff and evidence-state separation the first acceptance demo. Baseline: M0 is described in prose only and gate states are ambiguous across documents. Benefit: a reviewer can expose stale inputs and missing evidence before runtime work. Alternatives: wait for full F00 or build an automatic adapter first. Risk: the demo envelope is mistaken for an approved contract; mitigate with a draft schema ID, synthetic inputs and no auto-loading. Regression check: the stale and missing-evidence cases stay blocked and no case claims external or release approval. Rollback: remove the M0 draft artifacts; no canonical contract or gate changes. DEV-A may submit this to `tracking/improvements.json`; approval remains pending.
