# Hybrid demo: code builds the map, `/atlas` does the threat model

> DRAFT · demo, not a pre-registered experiment: 2 runs, no grading against the oracle, no comparison claim.
> `changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`

## What this shows
The deliverable a developer team gets from `/atlas`, built in two steps:

1. **Code builds the map.** `atlas.py` (teammate's mapper at `8639238`, Python `ast` plus `SpringMap.java` for Spring Boot) parses Bank of Anthos `f86183a` (`src/ledger`, `src/accounts`, `src/frontend`; 3 `.js` files removed because no React parser is installed). `tools/code_to_revision.py` converts the output to the repository conventions and writes `kit/.atlas/revisions/boa-f86183a-c0/` plus `CURRENT.json`.
2. **`/atlas` reads the map and writes the threat model.** It adds Control, Invariant, ThreatCandidate, REQUIRES, ENFORCES and the feature's new nodes, as one proposal in `.atlas/proposals/atlas/`. Same CLI settings as pilot 2 arm C: Sonnet 5.5, effort medium, $1 cap, Write allowed only under `.atlas/proposals/atlas/`, source read-only. The command adds steps 3, 4 and 6 for a code-built map (`command-body.txt`).

## Results

| | Code-built map `boa-f86183a-c0` | `/atlas` run h1 | `/atlas` run h2 |
|---|---|---|---|
| Size | 137 nodes, 152 edges, 6 services, 31 files, 11 Java routes | +43 nodes, +51 edges | +25 nodes, +33 edges |
| What it holds | Service, File, Function, Endpoint; CONTAINS, CALLS, HANDLED_BY, EXPOSES | 3 routes, 12 controls, 4 invariants, 15 threats (4 HIGH), 19 control gaps, 10 questions | 3 routes, 9 controls, 0 invariants, 10 threats (2 HIGH), 17 control gaps, 9 questions |
| Validator (`atlas_map.py validate`) | n/a | pass | pass |
| `extracted` records citing a real `path:line` (`tools/check_evidence.py`) | 244 records (131 nodes, 113 edges), all 357 citations resolve | 9 records, all 9 citations resolve | 8 records, 10 of 11 citations resolve; one gives `TransactionHistoryController.java:175` without the path from the source root (the line is right) |
| Convention check (`tools/check_convention.py`) | 17 pass / 2 fail: no controls or threats, which step 2 adds | new routes have no HANDLED_BY edge | same, and no Invariant |
| Cost, time | about 2 s, no model | $0.50, 135 s | $0.42, 110 s |

**The main result: both runs found the existing controls without help, and attached them to the code-built handler.** The controls are `verifier.verify(bearerToken)` at `src/ledger/transactionhistory/.../TransactionHistoryController.java:175` and the `acct` claim match at `:177`. Both runs added them as `extracted` Control nodes, with ENFORCES edges from the code-built node `boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String)`, reusing its ID exactly. These are the two authorization controls the hand-built baseline records. The runs also added the frontend's `verify_token` (`frontend.py:751`) and `_verify_csrf` (`frontend.py:727`). Neither added the history row cap (`HISTORY_LIMIT`), which the hand-built map has.

Every design control derived from rules H1–H4 is marked `inferred`, cites the domain pack, and has no ENFORCES. That is why the new routes show as control gaps: they require controls that nothing enforces yet.

I read every cited control line. Each one is the code the record names. Two caveats:
- The frontend controls are enforced from `create_app`, because Flask route handlers are nested inside it and the mapper does not see `@app.route`.
- The checks prove the form and that the cited lines exist, not that the threat model is complete or correct.

## Files
- `kit/`: what a target repository would hold before the run: `.atlas/CURRENT.json`, `revisions/boa-f86183a-c0/{manifest.json,graph/*.jsonl,MAP.md}` and the domain pack. `MAP.md` draws only the entry slice (24 of 137 nodes); agents read the JSONL.
- `runs/h1/`, `runs/h2/`:
  - `transaction-history-export-p1.json`: the proposal, which is the deliverable;
  - `.md`: generated for people (Mermaid, keys, threats to actions, gaps, questions);
  - `answer.md`: the review text;
  - `run.json`: cost, time and writes;
  - `threat-slice.svg`: the slide figure.
- `run.sh`, `command-body.txt`, `prompt-C.txt`, `requirement-T1.md`, `system-append-C.md` (= `skills/atlas/SKILL.md` + `OUTPUT-CONTRACT.md`): inputs to reproduce. `SRC` must point to a read-only Bank of Anthos copy at `f86183a`.

## Disclosed
- The runs saw an older `MAP.md` for the revision: same graph, but long edge labels in the Mermaid. I fixed the renderer after the runs started. Graph JSONL, manifest, `CURRENT.json` and domain pack are byte-identical to `kit/`, which was checked with `diff`.
- Two earlier runs were stopped before writing anything, because the map cited `ledger/...` instead of `src/ledger/...`. The converter now takes a path prefix.
- `check_convention.py` C20 and C21 now measure the drawn flowchart rather than the whole graph, and the ID regex accepts `(),{}`. Re-checking the hand-built baseline and the Java-only mapper output gives unchanged results.
- What I am not claiming: that this beats the hand-built map or pilot 2's arm C. No oracle grading was done here, and n = 2.

## Note on `.gitignore`
The repository `.gitignore` (from `main`) ignores every `.atlas/` folder and every `*.csv`, as a safety net for runtime state and real data. The two demo kits (`target-repo-kit/.atlas`, `hybrid/kit/.atlas`) and the two pilot `per-run.csv` files are synthetic demo data, so they were added with `git add -f`; `.gitignore` itself is unchanged. Until commit 46f1b5d's follow-up they were never in Git, so a clone of the earlier pushed branch lacked the baseline kit. In a real target repository the same rule would block the design (committed `.atlas/revisions/`), so the ignore rule needs an owner decision together with D06/D07.
