# Session state — ATLAS V1.0.0
- Date: 2026-12-15. Owner requested a fresh V1.0.0 documentation baseline and publication to the existing GitHub repository. The owner is DEV-A; DEV-B and independent reviewer DEV-C are not yet named.
- Authoring base: `4d64d80` (`origin/random-init`) plus the local blueprint files. No target source fingerprint, enterprise approval or runtime evidence was supplied.
- Changes: unified version labels in project docs and trackers; added [T00 readiness](docs/readiness-t00.md), [M0 manual Cursor prototype](adapters/manual/README.md), draft schema and synthetic fixtures; refreshed the package manifest.
- Tracker: 0/33 tasks DONE; all TODO in the canonical tracker; D01–D11 OPEN. T00 review packet is ready for independent review. The M0 draft does not accept T01, T24 or a runtime gate.
- Evidence: blueprint inventory and static review in [T00](docs/readiness-t00.md); package checks in [PACKAGE-CHECKS.md](PACKAGE-CHECKS.md). Runtime, Cursor integration, authorization and external verification: `NOT_RUN`.
- Blockers: target stack and script inventory, host enforcement, approved model/runtime, Cursor build/policy, business oracle, advisory imports and benchmark protocol. No ADR or decision approval changed.
- Next: DEV-A shares the T00 packet with an independent reviewer, runs the three manual cases via the M0 guide, and records the reviewed T00 result in `tracking/tasks.json`. Then settle D06 and draft/review T01 in `schemas/` and `fixtures/contracts/` as laid out in the T00 report.

## Append each session
Session/date | task IDs/status | changed files | source fingerprint | evidence/test status | approvals/ADRs | risks/blockers | improvement proposals | exact next action.


## Three-developer delivery addendum
See [docs/team-delivery-plan.md](docs/team-delivery-plan.md) and the canonical `tracking/team-plan.json` for ownership, PR sequencing and role handovers. DEV-A is the sole merge coordinator and canonical tracker writer; independent review and enterprise approvals remain mandatory. All tasks remain TODO and all gates OPEN. The task DAG and role ownership are retained; T13 and D03 now cover independent evidence fixtures. No commercial scanner integration is in scope.

## Standalone scope
Commercial scanner integration and comparison are out of scope. T13 covers independent evidence fixture validation; D03 governs fixture provenance and oracle isolation.

## Session 2026-12-18 · demo scenario 01 (draft)
Session/date | task IDs/status | changed files | source fingerprint | evidence/test status | approvals/ADRs | risks/blockers | improvement proposals | exact next action.

2026-12-18 | none changed (all 33 TODO; D01–D11 OPEN) | branch `demo/auto_merge/scenario_01`: local merge of `origin/khoa/dev-b` (PR #1) and `origin/draft/C05-benchmark-protocol` (PR #2); added `demo/scenario_01/*`, `fixtures/demo-scenario-01/*.jsonl`; removed stray `RANDOM.md` | target Bank of Anthos `f86183a9952882d77c8ed30f8e48f051ec585c51` (public, Apache-2.0, partial static read); no enterprise source | static DRAFT only; Cursor, M0 cases, EmployeeHub POC and PR #1 skill NOT_RUN; no independent review | no approvals granted; PRs #1/#2 not merged on GitHub, nothing pushed | no host enforcement, no oracle, owner approval of the history-export domain pack pending (D04); product names in demo README need DEV-A sign-off | IMP-DEMO-01 PROPOSED | DEV-A reviews the branch; DEV-C independently checks the 8 threat candidates and the baseline coverage list; decide whether to open a PR from the demo branch.

2026-12-19 | none changed (all 33 TODO; D01–D11 OPEN) | branch `demo/auto_merge/scenario_01` (local only, nothing pushed): IDs renamed to `boa:<kind>:<qualified>` with `fixtures/demo-scenario-01/ID-MAP.md`; node/edge keys added under both maps; baseline marked a draft projection (BROWNFIELD_INIT); `boa:fn:export.status` and `boa:e:p48` added (58 nodes, 71 edges); `demo/scenario_01/viewer.html` (offline map, tested in a browser: 19/17 and 15/20 elements drawn, all 8 threats highlight); `pr-comment-mock.md`; `deck-source/` (14 slides) | target Bank of Anthos `f86183a9952882d77c8ed30f8e48f051ec585c51`, partial static read | static DRAFT; viewer and deck layout checked locally (no overflow); ATLAS skill applied by Claude in a text session, Cursor NOT_RUN; no independent review | none granted; IMP-DEMO-01 still PENDING; scanner names appear only on the deck's positioning slide | baseline is not an accepted revision; domain pack owner approval pending (D04); no extractor, no CI runner (D07) | none new | video (deferred): timed narration script over viewer.html; DEV-C independent review of the 8 candidates; then decide whether to push the branch and open a PR.
