# Scenario 01 pilot: results

> STATIC-ONLY pilot · n = 3 per cell · no hypothesis test · oracle and grader are Codex (model), not humans · run 19 Dec 2026
> Protocol: [protocol.md](protocol.md) (commit `6428750`). Oracle digest committed before the first arm run (`f84b8a0`, sha256 `37512b8a…2ecb08`, matches `raw/oracle.json`).

## Verdict against the pre-registered rule
**C is not "promising".** Pooled over T1 and T3, median must-have recall is A 1.00 · B 1.00 · C 0.97. C is below A by one item graded "partial" instead of "found". Median false certainty is 0 in every arm.

The honest reading is a **ceiling effect**. All 27 runs touched every must-have threat in the oracle, at least partially, and every run flagged the T2 baseline mismatch. With the business rules H1–H4 written into the requirement, the default model (A) already covered what the oracle asked for. The pilot therefore **cannot show** any quality benefit from the ATLAS skill (B) or from the skill plus a baseline map (C) on this task. It also shows no harm beyond noise.

## Per arm (all 3 tasks, 9 runs each)
| | A default | B + skill | C + skill + map |
|---|---|---|---|
| Runs with every must-have fully "found" | 7 / 9 | 5 / 9 | 5 / 9 |
| Runs with every must-have at least partly found | 9 / 9 | 9 / 9 | 9 / 9 |
| All 3 new routes with required controls flagged | 7 / 9 | 7 / 9 | 5 / 9 |
| False-certainty answers, total | 1 | 0 | 1 |
| Justified UNKNOWN (of 5 unanswerable questions), median | 4 | 4 | 3 |
| Precision of items, median | 1.00 | 1.00 | 0.93 |
| T2: baseline mismatch flagged | 3 / 3 | 3 / 3 | 3 / 3 |
| File:line citations that resolve in the source | 236 / 236 | 194 / 194 | 209 / 209 |
| Stability across repetitions (Jaccard of threats found, per task) | 1.00 | 1.00 | 1.00 |
| Reported cost, mean per run | $0.234 | $0.258 | $0.271 |
| Reported cost, 9 runs | $2.11 | $2.33 | $2.44 |
| Wall time, median | 62 s | 60 s | 65 s |
| Answer length, median words | 2189 | 1983 | 2335 |

Total cost for the 27 arm runs: **$6.87** (CLI-reported, notional on a subscription). Codex oracle and grading used about 0.2 M tokens; that is not included.

Per-task medians and ranges are in `raw/summary.json`, per-run rows in `raw/per-run.csv`.

## What this does and does not show
- **Shows:** with the requirement and the business rules written down, a general model reviewing public code reached the oracle's must-have list in every run, for about a quarter of a dollar a run and about one minute. The ATLAS skill and the baseline map added roughly 10 % and 16 % to the cost per run with no measurable quality gain here.
- **Does not show:**
  - whether ATLAS helps when the rules are **not** in the ticket. That is the likely real-world case, and every arm here was given H1–H4.
  - anything about developer acceptance or review time (NOT_RUN, no humans).
  - cost per secure task (not computed, no external pass).
  - anything about Cursor.
- **Plausible explanation, untested:** the value may lie in having the business rules written as a domain pack at all, rather than in the skill or the map. All three arms got that pack. A next pilot needs an arm without it.

## Method notes and deviations
- **Harness bug:** the first batch skipped all 9 arm A runs. Bash 3.2 with `set -u` fails on an empty array, so `claude` was never invoked. The script was fixed (`${EXTRA[@]+…}`) and the 9 runs were executed once. No run was dropped.
- **Citation checker:** paths elided with `.../`, ambiguous basenames and answer-defined aliases (one answer used `TH/` for the transaction-history folder) are resolved by file name, then the line is checked against the file length. This tests that the file exists and the line is in range, not that the line says what the answer claims.
- **Blinding was partial:** 3 of 27 anonymized answers still carried recognizable markers (`INCREMENTAL`, a Mermaid map).
- **Grader strictness on T3:** every arm scored 2 of 7 expected changes (median). In a hand spot-check of 3 grades I agreed with the T2 flag on one answer. On T3 I disagreed: one answer that covered 12-month boundary tests and `application/pdf` delivery was still marked as missing those changes. The T3 absolute numbers are therefore understated, equally for all arms. I am not independent of this pilot.
- **Isolation:** every run had only Read, Grep and Glob, no MCP. A fresh empty auto-memory folder was created for each run. No tool call read outside the run folder or the source copy (27/27).
- The baseline map given to C contains two threat candidates about the existing history route (stated in the protocol).

## Next pilot (to make the comparison informative)
1. Remove the ceiling: use a realistic ticket without H1–H4 in every arm, and give the domain pack only to the ATLAS arms (that tests the domain-pack claim directly). Add harder or less explicit features.
2. Use a human-written or human-reviewed oracle and a human grader sample.
3. Add a timed review by developers or security reviewers: acceptance rate and decision time.
4. Run in Cursor if that is the target tool.

`changed_files=[demo/scenario_01/pilot/*] · STATIC-ONLY · execution of the reviewed feature NOT_RUN · release NOT_ASSESSED`
