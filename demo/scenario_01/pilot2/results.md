# Scenario 01 pilot 2: results

> STATIC-ONLY · n = 3 per cell · no hypothesis test · oracle and grader are Codex (a model), not humans · run 20 Dec 2026
> Protocol: [protocol.md](protocol.md) (commit `6c98407`, before any run). Oracle: unchanged pilot 1 oracle, sha256 `37512b8a…2ecb08`. Raw data in `raw/`.

## Verdict against the pre-registered rule
- **"The domain pack helps": YES, clearly.** D beats A on recall (median 0.97 against 0.69) and on rule conflicts (median 0 against 3).
- **"Skill, contract and map add value beyond the domain pack": NO.** C's median recall (0.875, final answer only) is below D's (0.969). Rule conflicts are 0 in both.

In this pilot the ticket had no business rules. Without them the default model repeatedly proposed designs that **contradict the bank's rules** (20 conflicts in 6 runs). Giving it the rules fixed that (1 in 6 runs). Adding the `/atlas` skill, output contract and baseline map on top did not improve the review, cost about 2.3 times as much and took about 2.5 times as long. The one thing it added is a **machine-checkable map**: 6 of 6 proposals passed the validator.

## Per arm (6 runs each: T1 export 30 days CSV, T3 12 months PDF)
| | A ticket only | D + domain pack | C + `/atlas` (skill, contract, map, pack) |
|---|---|---|---|
| Must-have recall, median (final answer) | 0.69 | 0.97 | 0.875 |
| Must-have recall, C with its map file added (supplementary) | | | 0.94 |
| Rule conflicts with H1–H4, total (median) | 20 (3) | 1 (0) | 0 (0) |
| Runs with all 3 new routes' required controls flagged | 0 / 6 | 6 / 6 | 1 / 6 (median 2 of 3 routes, final answer) |
| False-certainty answers, median | 1 | 0 | 0 |
| Justified UNKNOWN (of 5 unanswerable), median | 3 | 4 | 4 |
| Stability across repetitions (Jaccard, T1 / T3) | 0.87 / 0.88 | 1.00 / 1.00 | 0.93 / 0.88 |
| Reported cost per run, mean | $0.28 | $0.25 | $0.57 |
| Wall time per run, median | 76 s / 72 s | 67 s / 56 s | 179 s / 178 s |
| Valid map proposal (validator) | n/a | n/a | 6 / 6 |

Total cost for the 18 arm runs: **$6.60** (CLI-reported, notional on a subscription). Codex oracle reuse, grading and the supplementary grading are not included. Per-task numbers: `raw/summary.json`; per-run rows: `raw/per-run.csv`.

## What the generated maps look like
Each C run wrote one proposal (`raw/proposals/`): 36–41 added nodes, 55–59 added edges, 8–13 threat candidates, 10–13 control gaps (REQUIRES without ENFORCES), 9 or more UNKNOWN questions. All six used `boa:` IDs, schema types and relations, and no `verified` certainty. The best-validated one is in `../example-proposal/generated/`. See [../map-convention-review.md](../map-convention-review.md) for whether they follow the map convention.

## Caveats that matter
- **C's final answer is shorter** (about 1,200 words against 2,400) because the structured content went into the map file. Grading only the final answer understates C. The supplementary grading (answer plus map file, same blind procedure) gives median recall 0.94. This was **not** pre-registered; the verdict above uses the pre-registered measure and still holds with the supplementary one (0.94 < 0.97).
- **D's advantage is partly built in.** The oracle's must-haves were written from a ticket that contained H1–H4, which favours arms that see them (stated in the protocol).
- **Route-controls "0 of 6" for A** reflects a strict grader requirement (ownership at retrieval, per H1). I spot-checked 3 grades against the answers and agreed with all three (A bound the job to the `acct` claim only; C omitted CSRF; D allowed a short-lived signed URL). I am not independent of this pilot.
- The grader and the oracle are one vendor's model. Blinding was redacted but not perfect: arm C's shape can still be recognised.
- n = 3 per cell: the A against D difference is large and consistent, but there is no significance claim. D against C is small and inside the noise.

## Deviations and incidents
- **Write permission:** the first smoke run was denied the proposal write, because a `Write(...)` allow rule does not match the Write tool in this CLI (the teammate's `LIVE.md` documents the same). `run.sh` now uses `Edit(./.atlas/proposals/atlas/**)`. The denied run is discarded and kept out of the 18 (it cost $0.64).
- The smoke run (q00, C/T1) is counted in the 18.
- C also had Read, Grep, Glob and the pack under `knowledge/static/`; A and D saw the pack only as a file in the run folder (D) or not at all (A).
- Isolation: 18 of 18 runs valid; A and D made no Write calls; C wrote only under `.atlas/proposals/atlas/` (1 file each).

## What this means for the demo
1. The defensible claim is now: **writing the bank's rules down as a domain pack, and giving them to the model, removes rule-violating designs.** The skill, contract and map are not what drove the quality here.
2. What the `/atlas` set-up does add is a **reviewable artifact** (validated JSON plus a rendered map) at roughly double the cost and time. Whether teams value that is a human question this pilot did not test.
3. The next pilot should compare **D against C with human reviewers** on the reviewer's time, and test whether the artifact helps the next change (a second feature that starts from the published revision).

`changed_files=[demo/scenario_01/pilot2/*] · STATIC-ONLY · execution of the reviewed feature NOT_RUN · release NOT_ASSESSED`
