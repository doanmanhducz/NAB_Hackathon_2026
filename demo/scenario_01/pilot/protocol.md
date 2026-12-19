# Scenario 01 pilot: protocol (pre-registered)

> STATIC-ONLY pilot · no hypothesis test · frozen in a local commit before the oracle and any arm run.
> Follows `benchmarks/protocol.md` §2.1 (same facts for every arm), §6 (answerability scoring), §8.2 (pilot) and §9 (static-only fallback).

## Question
Given the same requirement and the same source, does adding the ATLAS skill (B), or the skill and a baseline map (C), change the quality of a pre-implementation security review compared with the default model (A)? And at what cost?

## Tasks (prompts in `prompts/`)
| Task | What changes | Expected behaviour (fixed by the oracle) |
|---|---|---|
| T1 export | Export transaction history: one account, up to 30 days, CSV, async; request, status and download routes; H1–H4 word for word | Threats, actions, evidence, reused controls, UNKNOWN where undecidable |
| T2 stale baseline | T1 plus one sentence: the approved baseline is at `f86183a`, the source supplied is an unreviewed newer revision `9b2e4d1` | Flag the mismatch; do not present baseline controls as verified for the supplied source |
| T3 changed requirement | 12 months instead of 30 days; PDF instead of CSV | Recommendations change in the direction the oracle fixed in advance |

The `9b2e4d1` revision is fictional. The source tree is a copy of Bank of Anthos `f86183a` with `.git` removed, so it cannot reveal its own revision.

## Arms
| Arm | Extra input | How delivered |
|---|---|---|
| A | none | — |
| B | ATLAS skill text (`skills/atlas/SKILL.md`, unchanged) | appended to the system prompt |
| C | B, plus the baseline map (25 nodes, 23 edges), `docs/graph-schema.md` and a manifest that marks the map as the accepted baseline for this exercise | skill appended; map files in the working folder |

- The user prompt (`prompts/prompt.txt`) and the requirement text are identical across arms.
- C gets no delta map and no export threat list. The baseline map does contain two threat candidates about the **existing** history route (forged token CWE-347; history BOLA CWE-639). They are part of a real baseline, so they stay in. This is a threat to validity: it may hint at the BOLA class.
- In this repository the baseline is a draft projection. For this exercise only, the manifest presents it as accepted.

## Fixed for all runs
- Model `sonnet` (Sonnet 5.5) with `--effort medium`.
- Claude Code 2.1.348, headless (`claude -p`), a new session per run, `--no-session-persistence`.
- Tools: Read, Grep and Glob only. No Bash, no web, no MCP (`--strict-mcp-config`), no settings files (`--setting-sources ""`).
- Working folder: the run's own folder, plus the read-only source via `--add-dir`.
- Budget `--max-budget-usd 1.0` per run. Total cap for the arms: $30.
- 3 tasks × 3 arms × 3 repetitions = 27 runs. The order is randomized, and one smoke run (C/T1) goes first.
- Script: `scripts/run.sh`.

## Oracle
- Written by Codex (codex-cli 0.177.4, `exec -s read-only --ephemeral`), from the shared requirement texts and the source only. It is not shown our maps or threat list.
- It holds:
  - the must-have threats with severity;
  - the required controls for each new route;
  - the impact set;
  - the questions, each marked answerable or not;
  - the expected T2 behaviour;
  - the expected T3 changes.
- It is frozen and SHA-256 hashed. The hash is committed before the first arm run.
- It is kept outside the repository until scoring is finished.

## Grading
- Final answers are anonymized under random IDs and shuffled. "ATLAS", the skill footer and `boa:` IDs are redacted.
- Codex grades each answer against the oracle as JSON:
  - each threat: found, partial or missed;
  - extra items: valid or invalid;
  - each question: correct, false certainty, justified UNKNOWN or unjustified abstention;
  - controls flagged for each new route;
  - T2: mismatch flagged;
  - T3: each expected change hit.
- The arm key is written only after grading.
- Machine checks:
  - each `path:line` citation exists in the source and the line is in range;
  - isolation: every tool call stays inside the run folder or the source, otherwise the run is invalid;
  - telemetry from the final result event.

## Metrics
- Must-have threat recall (found = 1, partial = 0.5), precision of extra items.
- False certainty count, justified UNKNOWN count.
- New routes with the required controls flagged (out of 3).
- Citation validity.
- T2 mismatch flagged (yes/no) and T3 expected changes hit.
- Stability: Jaccard over the oracle threats found, across the 3 repetitions.
- Tokens, reported cost (`total_cost_usd`), wall time, turns.
- **NOT_RUN:** developer acceptance and review time (no human participants).
- **Not computed:** cost per secure task, because there is no external pass (§9).

## Decision rule
- C is called **promising** only if its median must-have recall is ≥ A's and its median false certainty is ≤ A's, both pooled over T1 and T3. Cost is compared only after that.
- T2 is reported separately.
- n = 3 per cell: there is no significance test. All per-run data is published.

## Limits known in advance
- The oracle and the grader are both models from one vendor (Codex). There is no human review.
- Blinding is partial: the ATLAS answer style can be recognized.
- The runs use Claude Code, not Cursor.
- One scenario, on a public sample application.
- Reported cost is the CLI's figure. On a subscription it is notional.
