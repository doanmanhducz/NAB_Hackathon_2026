# Handoff: next steps (written 2026-12-19, for the next session)

> **Newer state:** see `CODEX-HANDOFF.md` in this folder (pilot 2 protocol is committed; nothing has been run yet; deck source is in `deck-source/` with its own README). This note is kept as the original step list. Any agent that can run `claude -p` (Claude Code) or `codex exec` can continue; pilot 2 needs network and API access.

Plan: `PLAN-atlas-artifact-and-pilot2.md` in this folder (approved).
Branch `demo/auto_merge/scenario_01` stays **local**. **No push.** Commit trailer: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Done
- Pilot 1 (A/B/C, rules in the ticket): `pilot/` with results, a ceiling effect. Deck has 19 slides.
- Step 1 of the plan (commit `23adf8f`):
  - `skills/atlas/OUTPUT-CONTRACT.md`;
  - `tools/atlas_map.py` (`render-revision` / `render-proposal` / `validate`, run with `python3 -I`);
  - `target-repo-kit/` (baseline revision `boa-f86183a-b0`, `CURRENT.json`, generated `MAP.md`, domain pack under `knowledge/static/`, `/atlas` command files);
  - `example-proposal/hand-built/` (our delta as a proposal; it validates).

## Next (plan steps 2–7)
1. **Pilot 2 protocol**: `demo/scenario_01/pilot2/protocol.md` and prompts. Commit before any run.
   - Ticket **without** H1–H4: copy pilot 1 `requirement-T1.md` / `T3.md` and delete the "Business rules" section. Keep the deliverables list. T1 is 30 days CSV, T3 is 12 months PDF.
   - Arms:
     - A: ticket only.
     - D: ticket + `domain-pack.md` in the run folder.
     - C: ticket + a copy of `target-repo-kit/.atlas` + `knowledge/` in the run folder. Append `SKILL.md` + `OUTPUT-CONTRACT.md` + the command text to the system prompt. Tools `Read,Grep,Glob,Write`, with `--allowedTools "Read,Grep,Glob,Write(./.atlas/proposals/atlas/**)"`.
   - Size: 2 tasks × 3 arms × 3 reps = 18 runs, cap $15, `--max-budget-usd 1.0` each.
   - Truth: frozen `pilot/raw/oracle.json` (sha256 `37512b8a…`). Give the grader H1–H4 as the bank's policy. Primary metrics: must-have recall, **rule conflicts** (contradicting H1–H4), justified UNKNOWN.
   - Decision rule: D ≥ A means the domain pack helps. C ≥ D plus a valid map means the skill and map add value.
2. **Harness**: reuse `pilot/scripts/` (`run.sh`, `check.py`, `anonymize.py`, `score.py`, grader prompt) and copy them to `pilot2/scripts/`.
   - Adapt `run.sh` for arms A/D/C.
   - Make `check.py` fail any Write outside `runs/<id>/.atlas/proposals/atlas/`.
   - The workspace is `/private/tmp/claude-501/s/057895357315/scratchpad/pilot/` (source copy without `.git` in `src/`). Use a new `pilot2/` folder beside it.
   - Run `codex exec` with `< /dev/null`, or it hangs.
   - Bash 3.2: use `${EXTRA[@]+"${EXTRA[@]}"}`.
3. One C smoke run. Check the init event, the write paths and `atlas_map.py validate` on its proposal, then the cost. Then run the other 17, 3 in parallel.
4. Grading:
   - Codex blind grading of the final answers (T1, T3). Add a `rule_conflicts` count to the grader JSON.
   - Validate each C proposal with `atlas_map.py`. Report pass or fail per run.
   - Copy the best valid generated proposal (JSON + MD) to `example-proposal/generated/`.
5. `pilot2/results.md`, raw data, commit.
6. **Slides** (deck slug `42ad4fc7-1414-4833-9a41-56e15542202b`, live version `1797696413-8e6b`; local source in `deck-source/project/`):
   - new `method` slide, "How we ran the experiments": 5 steps (protocol first, key hashed, same model and tools, blind grading, rule applied) and the arms of both pilots;
   - `pilot` becomes "Two pilots";
   - new `artifact` slide, "What /atlas leaves in the repo": folder tree, lifecycle and a MAP.md excerpt;
   - `a-pilot` covers both pilots;
   - footers updated;
   - render-check locally (content bottom ≤ 920), then `publish_files` patch.
7. Sync `deck-source/`, README and SESSION-STATE. Commit locally.
