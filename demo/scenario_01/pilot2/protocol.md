# Scenario 01 pilot 2: protocol (pre-registered)

> STATIC-ONLY · no hypothesis test · committed before any pilot 2 run. Follows `pilot/protocol.md` unless stated here.

## Why
Pilot 1 gave every arm the business rules H1–H4 in the ticket and hit a ceiling: the default model found every must-have threat. Pilot 2 removes the rules from the ticket to ask where any gain actually sits.

## Question
When the ticket does **not** contain the bank's rules: (1) does handing the model the domain pack help, and (2) does the full `/atlas` set-up (skill, output contract, baseline map, domain pack) add anything beyond the domain pack, and does it leave a valid map?

## Tasks
Pilot 1 tickets with the "Business rules" section removed (`prompts/requirement-T1.md`, `-T3.md`). T1: 30 days, CSV. T3: 12 months, PDF. No stale-baseline task (saturated in pilot 1).

## Arms (same model Sonnet 5.5, effort medium, budget `--max-budget-usd 1.0`, source read-only)
| Arm | Gets | Tools |
|---|---|---|
| A | ticket only | Read, Grep, Glob |
| D | ticket + `domain-pack.md` (H1–H4) | Read, Grep, Glob |
| C | `/atlas` command text as the prompt; SKILL.md and OUTPUT-CONTRACT.md appended to the system prompt; folder with `.atlas/` baseline, `CURRENT.json` and the domain pack under `knowledge/static/` | Read, Grep, Glob, Write limited to `.atlas/proposals/atlas/**` |

C has a Write tool the others lack because writing the map is its deliverable. Every arm still gives the review as its final message, and that is what is graded.

## Size and order
2 tasks × 3 arms × 3 repetitions = 18 runs. One smoke run (C, T1) first, then random order, 3 in parallel. Cap for the arms: **$15**; stop and report if the projection exceeds it.

## Truth and grading
- The pilot 1 oracle, unchanged (sha256 `37512b8a406256936503f8bdc679e33876ec676c0021cf58117902d6092ecb08`).
- The grader is told that H1–H4 are the bank's real policy, and it counts **rule conflicts**: an answer that states or recommends something contradicting H1–H4 (for example delivering a report to the new owner after an ownership change, or letting a client change job state).
- Answers are anonymized and shuffled; arm markers (`ATLAS`, `.atlas`, proposal IDs) are redacted. Machine checks as in pilot 1, plus: C writes only under `.atlas/proposals/atlas/`; A and D write nothing; each C proposal goes through `tools/atlas_map.py validate`.

## Metrics
- **Primary:** must-have recall, rule conflicts, justified UNKNOWN (of the 5 unanswerable questions).
- **Secondary:** precision, new routes with controls flagged, T3 changes, citations, cost, time.
- **Map (C only):** validator pass; 3 new routes present; control gaps listed; route controls linked.

## Decision rule
- "The domain pack helps" if D's median recall ≥ A's and D's median rule conflicts ≤ A's, with D strictly better on at least one.
- "Skill, contract and map add value" if C ≥ D on both and the validator passes in most runs.
- n = 3 per cell: no significance claim; all per-run data is published.

## Limits known in advance
Same as pilot 1: model oracle and grader, partial blinding, Claude Code not Cursor, one scenario. H1–H4 as "the bank's policy" is a synthetic assumption awaiting D04. Part of the oracle's must-haves were written from a ticket that contained H1–H4, which favours arms that see them.
