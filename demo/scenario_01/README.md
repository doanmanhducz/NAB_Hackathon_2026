# Scenario 01 · Shift-left threat map for a new function

> DRAFT · public source · static · execution NOT_RUN · release NOT_ASSESSED · no task status changed (all 33 stay TODO)

## What this is
A threat map of a public, education-grade bank application (**Bank of Anthos**, Google, Apache-2.0, commit `f86183a`) and **how the map changes when a new function is added** ("export transaction history"). Each change ends in a call to action for the developer.

Branch `demo/auto_merge/scenario_01` = `main` + PR #1 (`khoa/dev-b`: ATLAS skill, EmployeeHub POC, history-export domain pack) + PR #2 (`draft/C05-benchmark-protocol`). Merged **locally only**; nothing pushed, PRs untouched.

## Positioning
Current flow: requirement → Cursor implements → review → push to GitHub → CI/CD runs **Snyk** (SCA, SAST, IaC) and **Invicti** (DAST).

ATLAS is a **design-time complement**, not an alternative:
- It acts *before* code exists, on the requirement and the existing map.
- It outputs a focus list for the developer and reviewer, and route/dependency hints for the later stages.
- It does **not** run, import, score or compare against those tools. It claims nothing about what they would or would not find.
- Naming the products here is positioning context only. The repository's "Standalone scope" (`AGENTS.md`, `README.md`, `HANDOVER.md`) forbids product comparison and demo steps naming scanners; a scope amendment is proposed in `tracking/improvements.json` (IMP-DEMO-01) for DEV-A to approve. Until then, names appear in this README only.

## Files
| File | Purpose |
|---|---|
| [baseline-map.md](baseline-map.md) | How the history read works today, controls and threat hypotheses |
| [delta-map.md](delta-map.md) | What the new function adds; control gaps shown as dotted edges |
| [threats-and-cta.md](threats-and-cta.md) | Threat candidate → developer action → reviewer evidence → hint for later stages |
| [cost-roi-model.md](cost-roi-model.md) | Formulas and blanks, no invented numbers |
| [demo-script.md](demo-script.md) | 7-minute walkthrough |
| [viewer.html](viewer.html) | Offline interactive map (open in a browser, no network): baseline, delta, click a threat, PR mock tab |
| [pr-comment-mock.md](pr-comment-mock.md) | What the developer would see in a PR, and how it could fit the workflow. A mock, not a running integration |
| [dvf-review.md](dvf-review.md) | DVF assessment (from a separate Codex session) and what it changed in the deck |
| [pilot2/](pilot2/) | Pilot 2: ticket without the bank's rules, arms A / D (domain pack) / C (`/atlas`). Domain pack helps clearly; skill, contract and map add a validated artifact but no review gain |
| [map-convention-review.md](map-convention-review.md) | Do code-generated and model-generated maps follow the map convention? |
| [bank-of-anthos/](bank-of-anthos/) | Git submodule: GoogleCloudPlatform/bank-of-anthos pinned at `f86183a9952882d77c8ed30f8e48f051ec585c51`, the exact source every map, `path:line` and pilot refers to. `git submodule update --init --depth 1 demo/scenario_01/bank-of-anthos`. Not copied into this repository (it contains a demo JWT private key and demo database passwords) |
| [atlas-artifact/](atlas-artifact/README.md) | **The deliverable.** The complete `.atlas/` a target repository holds: three revisions (structure by code, then the whole-application threat model by AI), state, ledger, journal, evidence, indexes, `THREAT-MODEL.md` with a diagram per service, and the pending export-feature proposal |
| [landscape/](landscape/) | How the artifact was made: code-built map, two threat-landscape runs, the single writer, two feature runs from the published revision |
| [hybrid/](hybrid/) | Demo run end to end: the teammate's mapper builds the map from Java and Python, `/atlas` adds the threat model as one validated proposal (2 runs, $0.92). Kit, proposals, generated Markdown, slide figure. |
| [pilot/](pilot/) | A/B/C pilot: pre-registered protocol, 27 headless runs, Codex oracle and blind grading, results (ceiling effect; no measurable gain for the ATLAS arms on this task) |
| [deck-source/](deck-source/) | Source of the 23-slide deck (main track 15 slides + 8 appendix slides). The live copy is a private claude.ai Slides artifact |
| `../../fixtures/demo-scenario-01/ID-MAP.md` | Old draft ID to qualified ID table |
| `../../fixtures/demo-scenario-01/*.jsonl` | Machine-readable nodes/edges (`docs/graph-schema.md` fields) |

## Success criteria
1. The map yields actions a developer can take in the same PR.
2. The cost versus return is expressed as a measurable model, accepted by the owner.

## Limits (read before presenting)
- Coverage of the target is partial and listed in `baseline-map.md`. Anything not read is `UNKNOWN`.
- The new function does not exist in the target; paths and symbols are illustrative. Business rules come from a synthetic domain pack whose owner approval is pending.
- Threats are candidates from static reasoning. Reachability is not exploitability. No runtime evidence exists.
- No Cursor was available, so the M0 prompt, EmployeeHub POC and the PR #1 skill were **not exercised**. PR #1 itself records that its follow-up fixes are untested.
- One scenario is an anecdote. ROI needs the benchmark (D10) and an independent oracle (D03).

## Reproduce
Clone the target at the pinned commit, read the cited file:line from the `provenance` of each record. No command needs to run the target application.
