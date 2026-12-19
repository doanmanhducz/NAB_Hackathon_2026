# Scenario 01 · Cost and ROI model (parametric, **no measured numbers**)

> This file contains formulas and blanks. Every `UNKNOWN` must be measured before any figure is quoted. Aligned with `docs/model-routing.md`, `docs/quality-attributes.md` and `benchmarks/protocol.md` (PR #2, draft, D10 pending).

## Principle
Efficiency only counts if quality holds. Do not present a cost figure without the matching quality result (benchmark Q1 before Q2).

## Cost side (what running ATLAS at design time costs)
| Variable | Unit | Value |
|---|---|---|
| Input / output tokens per scenario | tokens | UNKNOWN |
| Model calls per scenario | count | UNKNOWN |
| Billed model cost per scenario | currency | UNKNOWN (no price is hardcoded) |
| Map build + review time, human | minutes | UNKNOWN |
| Failed or discarded runs | count and cost | UNKNOWN (included in the total) |
| Maintenance of domain pack / rules | hours per quarter | UNKNOWN |

**Cost per secure feature** = (all run costs + human minutes × rate) ÷ features that independently pass. Undefined if none pass.

## Return side (what catching a threat earlier saves)
| Variable | Meaning | Value |
|---|---|---|
| H | Design-time threats the map raised that a reviewer confirms are real problems | UNKNOWN |
| c_design | Cost to fix at design/PR time | UNKNOWN |
| c_ci | Cost to fix after a CI/CD scan finds it (re-work, rebuild, re-review) | UNKNOWN |
| c_late | Cost to fix after a late-stage test or in production | UNKNOWN |
| p | Share of H that existing stages would have caught anyway | UNKNOWN |
| F | False alarms the map raised (review time wasted) | UNKNOWN |

**Net benefit ≈ H × (1−p) × (c_late − c_design) + H × p × (c_ci − c_design) − F × review_cost − cost per secure feature**

`p` is the honest term: ATLAS adds value mainly where existing scanners cannot see the problem, such as **authorization and business-rule design flaws** (boa:tc:export-bola-jobid, boa:tc:export-after-ownership-change, boa:tc:export-key-collision), which depend on intent, not on a known-bad code pattern. For well-known patterns, expect `p` to be high and ATLAS's marginal value low.

## How to fill it in for scenario 01
1. Run the review of this scenario with a pinned model and record tokens, calls, minutes (pilot arm in `benchmarks/protocol.md`).
2. Ask an independent reviewer which of the 8 candidates are real design gaps for this feature (H) and which are noise (F). Record both.
3. Estimate `c_design`, `c_ci`, `c_late` from the team's own history, not from industry averages.
4. Report the range and the sample size. A single scenario is an anecdote, not an ROI.

## Positioning and limits
Early design-stage input to the dev team and a focus list for the later stages. It does not replace, import from or score existing scanners (see README).

## Break-even and what to measure (added after the DVF assessment)
- **Break-even minutes per review** = (cost of one ATLAS review, model plus human minutes) ÷ (value of a minute of reviewer or developer time). Compare it with the minutes actually saved in the pilot. Both sides are UNKNOWN today. Time saved only has economic value if the team uses the freed capacity.
- **Four measures to report first:** review time reduction; share of recommendations a developer accepts; share of items with a valid file-and-line source; cost per review.
- An earlier illustrative dollar example from the DVF assessment is deliberately **not** used here: its inputs were assumed. See [dvf-review.md](dvf-review.md).

## First measurement (pilot, 19 Dec 2026)
Model cost of one pre-implementation review, CLI-reported: A $0.234, B $0.258, C $0.271 mean per run (27 runs, $6.87 in all). See [pilot/results.md](pilot/results.md). Minutes saved and the value of a minute remain UNKNOWN, so break-even is still not computable.
