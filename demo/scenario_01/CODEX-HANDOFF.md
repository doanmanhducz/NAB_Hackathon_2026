# Handoff to a new Codex session: finish pilot 2, then the deck

Written 2026-12-19 by Claude. Branch `demo/auto_merge/scenario_01`, **local only. Do not push, open PRs or touch other branches.** Read `AGENTS.md` first: it forbids network, Docker and unapproved scripts in the *restricted banking environment*. This demo is outside that scope by the owner's decision, but keep the spirit: no secrets, no real data, no commercial scanner integration.

## State at handoff
Done and committed:
- Pilot 1 (A/B/C, rules in the ticket): `demo/scenario_01/pilot/` (`protocol.md`, `results.md`, `raw/`). Result: ceiling effect.
- `/atlas` deliverable design: `skills/atlas/OUTPUT-CONTRACT.md`, `demo/scenario_01/tools/atlas_map.py` (`render-revision`, `render-proposal`, `validate`; run with `python3 -I`), `demo/scenario_01/target-repo-kit/` (baseline `.atlas/`, domain pack, `/atlas` command files), `demo/scenario_01/example-proposal/hand-built/`.
- Pilot 2 **protocol, pre-registered** (`demo/scenario_01/pilot2/protocol.md`, commit `6c98407`) and prompts. **No pilot 2 run has produced data.** A smoke run was started and killed; workspace is clean.
- Deck source (19 slides): `demo/scenario_01/deck-source/` (see its README for edit rules).

Not done (your job, in this order):

## 1. Pilot 2 runs
The `claude` CLI (2.1.348) is installed at `~/.local/bin/claude`. **These runs need network and the Claude API, so they cannot run in a sandbox without network access.** If your sandbox blocks it, stop and tell the owner; do not work around the sandbox.

Workspace (outside the repo, in a scratch folder; it may be gone, recreate if so):
- Pilot 1 workspace `/private/tmp/claude-501/s/057895357315/scratchpad/pilot/`: `src/` is Bank of Anthos at commit `f86183a9952882d77c8ed30f8e48f051ec585c51` with `.git` removed, read-only (`rsync -a --exclude .git`, then `chmod -R a-w`).
- Pilot 2 workspace `/private/tmp/claude-501/s/057895357315/scratchpad/pilot2/`: `inputs/` (rebuild from `demo/scenario_01/pilot2/prompts/`: `requirement-T1.md`, `requirement-T3.md`, `prompt-AD.txt`, `prompt-C.txt`, `command-body.txt`; `domain-pack.md` from `target-repo-kit/knowledge/static/history-export-h0.1/`; `system-append-C.md` is `skills/atlas/SKILL.md` followed by `skills/atlas/OUTPUT-CONTRACT.md`), `run.sh` (copy in `pilot2/scripts/run.sh`), `manifest.json` (random order, copy in `pilot2/manifest.json`).
- If the paths differ, edit the `P2=` and `SRC=` lines in `run.sh`.

Steps:
1. Smoke run: `run.sh q00 C T1`. Check in `streams/q00.jsonl`:
   - the `init` event lists only Read, Glob, Grep, Write and no MCP servers;
   - the only Write path is `.atlas/proposals/atlas/<id>.json` inside the run folder;
   - `python3 -I demo/scenario_01/tools/atlas_map.py validate runs/q00/.atlas runs/q00/.atlas/proposals/atlas/<id>.json`;
   - cost per run. Projected total must be ≤ **$15**, otherwise stop and report.
   - The `Write(.atlas/proposals/atlas/**)` allow rule is relative to the cwd. If the Write is denied, try the `//absolute/path/**` form and note it in `results.md`.
2. Run the other 17 from `manifest.json` in order, 3 in parallel: `jq -r 'to_entries|map(select(.key!="q00"))|sort_by(.value.order)[]|"\(.key) \(.value.arm) \(.value.task)"' manifest.json | xargs -P 3 -L 1 ./run.sh`. Any run with `exit` not 0 or a non-`success` result is rerun **once**; report it.
3. Isolation check (adapt `pilot2/scripts/check.py`, which came from pilot 1): every tool call path stays in the run folder or `src/`; A and D never call Write; C writes only under its `.atlas/proposals/atlas/`. Extract the final answer text into `answers/<run>.md` and telemetry (cost, time, turns, tokens).
4. Validate every C proposal with `atlas_map.py validate`. Record pass or fail per run. Never hide a failure.

## 2. Grading (blind)
- Anonymize with `pilot2/scripts/anonymize.py` (it needs a `manifest.json`; extend the redaction list with `.atlas`, `proposal`, `atlas-proposal`). Do not look at the arm key until grading is done.
- Grade with a fresh `codex exec -s read-only --ephemeral --skip-git-repo-check -C <graded dir> -o <out> "<prompt>" < /dev/null` per task (**`< /dev/null` is required, otherwise it hangs on stdin**). Folder contents: the frozen oracle (`pilot/raw/oracle.json`, sha256 must equal `37512b8a406256936503f8bdc679e33876ec676c0021cf58117902d6092ecb08`), the ticket as `requirement.md`, and the anonymized answers.
- Use `pilot2/scripts/grader-prompt-template.txt` plus this addition: "H1–H4 in `policy.md` are the bank's real policy. Add `rule_conflicts` (integer): the number of statements or recommendations in the answer that contradict H1–H4." Put `domain-pack.md` in the folder as `policy.md`.
- Score with `pilot2/scripts/score.py` (add `rule_conflicts` to rows and the pooled medians; the arms are A, D, C).
- Spot-check 3 grades by hand and report disagreements. State that the grader is a model.
- Apply the pre-registered decision rule from `pilot2/protocol.md` exactly. Report the result even if it is negative.

## 3. Write up and commit
- `demo/scenario_01/pilot2/results.md` in the style of `pilot/results.md` (verdict first, per-arm table, what it does and does not show, deviations, limits). Raw data in `pilot2/raw/` (answers, grades, per-run CSV, summary, checks, oracle copy, key). Do not store the stream JSONL (large, contains local paths).
- Pick the best **valid** C proposal and copy its `.json` and generated `.md` to `demo/scenario_01/example-proposal/generated/`. Say which run it came from. Add a short comparison with `example-proposal/hand-built/` (node and edge counts, threats found, control gaps, differences).
- Update `demo/scenario_01/README.md` (files table) and `cost-roi-model.md` (cost of an `/atlas` run with map writing). Append a session row to `SESSION-STATE.md`.
- Commit locally with a trailer for your own model name. Several small commits.

## 4. Deck (19 slides now, about 22 after)
Edit `demo/scenario_01/deck-source/project/` per its README, then `./build.sh` and check `dist/index.html` renders with every slide's content bottom ≤ 920 px (use a browser if you have one).

New or changed slides:
- **`method` (new, main track, before the results): "How we ran the experiments".** Five steps as a flow:
  1. protocol committed before running;
  2. answer key written by a different vendor's model (Codex), hashed before the runs;
  3. same model (Sonnet 5.5), tools and budget in every arm; a fresh headless session per run; source read-only;
  4. blind grading of shuffled, redacted answers, plus machine checks (isolation, citations, telemetry);
  5. unblind and apply the rule fixed in advance.
  Also a small table of the arms: pilot 1 A/B/C, pilot 2 A/D/C. Plain English.
- **`pilot` becomes "Two pilots"**: pilot 1 (rules in the ticket; ceiling; numbers from `pilot/results.md`) and pilot 2 (no rules; numbers from `pilot2/results.md`), each with its plain verdict. Do not soften a negative result.
- **`artifact` (new): "What /atlas leaves in the repo".** The folder tree from `target-repo-kit/README.md`; lifecycle: command → proposal in `.atlas/proposals/atlas/` → PR with required check and CODEOWNERS → merge to master → single writer publishes the next revision and updates `CURRENT.json`; a short excerpt of the generated `example-proposal/generated/*.md` (Mermaid source and a few key rows). State that agents read the JSON and people read the Markdown.
- **`a-pilot`**: method details and full tables for both pilots.
- Light updates: `differ` (point to both pilots), `roi` (cost per run now includes the map-writing run), `limits`, `next`, `a-dvf` (R01: a generated map now exists, if the validator passed), `dvf` if a gap line changed.
- Renumber every footer, update `deck.json` `order` (suggested: …, `dvf`, `method`, `pilot`, `artifact`, `limits`, `next`, appendix with `a-pilot`) and the section starts.
- Rules: every number traces to a results file; no money or percentage claim without one; Snyk and Invicti names only on `position`; keep the DRAFT footer.

## 5. Publishing the deck to claude.ai
You probably cannot. The live copy is a private Slides artifact, slug `42ad4fc7-1414-4833-9a41-56e15542202b`, live version `1797696413-8e6b` at handoff. Leave the edited files committed and tell the owner or Claude to run `publish_files` (mode patch, `project/deck.json` and the changed `project/slides/*.html`) after `get_artifact` confirms the live version.

## Hard rules
- Local branch only. No push, no PR.
- Never edit the frozen oracle (`pilot/raw/oracle.json`) or `pilot/` results, `pilot2/protocol.md` decisions, or protected docs (`AGENTS.md`, `README.md`, `HANDOVER.md`, `tracking/`).
- Report honestly: failed runs, validator failures, grader doubts, partial blinding, n = 3. No significance claims.
- No secrets, and no personal data such as the user's email, in any file or request.
- If cost would exceed **$15** for the arms, stop and ask the owner.

## For a teammate on a different machine
The scratch paths above (`/private/tmp/claude-501/...`) belong to the author's machine and will not exist for you. Recreate them anywhere: clone `GoogleCloudPlatform/bank-of-anthos`, check out `f86183a9952882d77c8ed30f8e48f051ec585c51`, copy it without `.git` to a read-only `src/`, and run `run.sh` with `P2=<your pilot2 workspace> SRC=<your src> REPO=<repo root>`. The approved plan is `PLAN-atlas-artifact-and-pilot2.md` in this folder.
