# Threat landscape run: AI threat-models the whole application on the code-built map

> DRAFT · demo · `changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`

The finished artifact is in [`../atlas-artifact/`](../atlas-artifact/README.md). This folder holds how it was made.

| Step | Files | Result |
|---|---|---|
| Map by code (deterministic) | `kit/.atlas/revisions/boa-f86183a-c0` (teammate's `atlas.py` plus `tools/code_to_revision.py`) and `boa-f86183a-c1` (`tools/add_flask_routes.py`) | 199 nodes, 280 edges, 33 endpoints (11 Java, 22 Flask); convention 17 pass / 2 fail, the 2 being the missing security layer |
| Threat landscape by AI, 2 runs | `run.sh`, `command-body.txt`, `prompt.txt`, `runs/L1`, `runs/L2` | Both valid. 18 of 18 non-probe endpoints assessed, plus 15 probes. L1: 24 threats (7 HIGH), 23 controls (14 read in code), 32 gaps, $1.15. L2: 24 threats (6 HIGH), 28 controls (20 read in code), 31 gaps, $0.98. Every cited line exists. Both ended at the account usage limit after writing the proposal, so there is no final summary message |
| Publish (single writer, deterministic) | `build_artifact.sh`, `events/`, `tools/atlas_writer.py` | L2 merged as `boa-f86183a-c2` with state, ledger, events, evidence and indexes; convention 19 pass / 0 fail for `MAP.md` and `THREAT-MODEL.md` |
| Next feature from the published revision, 2 runs | `run-feature.sh`, `feature-command.txt`, `runs/F1`, `runs/F2` | F2 is valid: it reuses 4 existing threats, 4 existing controls, a boundary, an actor and a data asset, and adds 3 routes, 9 threats and 24 gaps, for $0.63 in 131 s. F1 is **invalid**: it lists existing threats the feature makes worse in `threats` without a new node, which the contract does not allow. F2 is the pending proposal in the artifact |

## What this shows and what it does not
- Code gives the structure reliably. Only the AI layer produced actors, boundaries, data assets, controls, threats and gaps, and code checks hold it to form: validator, `path:line` existence, coverage, convention.
- The two landscape runs agree on the HIGH themes: committed JWT key, HTTP, OAuth token handling, payment race, unverified external deposits, committed DB passwords. Agreement is not correctness, and nobody has reviewed them.
- Starting from the published revision, the feature run reused existing IDs instead of re-deriving them. It was not cheaper than the runs on the bare map (h1/h2: $0.42 to $0.50). n = 2, no oracle grading.
- Contract gap found: there is no field for "existing threat made worse by this feature". The fix belongs in `OUTPUT-CONTRACT.md`, for example a `worsened_threats` list of parent ThreatCandidate IDs.
