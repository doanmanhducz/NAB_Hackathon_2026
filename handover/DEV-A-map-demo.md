# ATLAS live development POC · 2026-12-20

## Start a fresh demo

From this checkout with Python 3.11 and an approved Claude Code development environment:

```sh
python3 -I test_atlas.py
DEMO=$(python3 -I demo.py) && cd "$DEMO" && claude
```

The launcher copies a two-file synthetic app and the development skill into a new temporary project. It does not install anything globally. Allow only the trusted mapper and the requested Python edits. Try these prompts in order:

```text
/atlas Map this project. Show the route, handler and cross-file calls.
/atlas Implement GET /initials in portal.py using @app.get and a new initials(first,last) helper in directory.py. Uppercase the first character of each stripped string; blanks contribute nothing. Preserve /summary. Only edit those two files.
/atlas Add manager downloads of all employee payslips. We have no delegation policy.
```

The second prompt changes actual Python files. The third should stop without edits. The sample uses an in-memory route table, not an HTTP server. Review generated files before running them. For a fresh start rerun `demo.py` from the original checkout. For an authorized greenfield exercise, copy just the generated `.claude/skills/atlas/` folder into an empty development project; explicitly name the Python files and intended behavior.

## Map another local Python project

From this checkout run `python3 -I atlas.py /absolute/path/to/project` (use `.` for this checkout). It writes local draft state under the target's `.atlas/poc/`; exclude `.atlas/` from Git. Open the returned `map.md`. Each revision also contains `delta.json`, `manifest.json` and `graph/{nodes,edges}.jsonl`. `CURRENT.json` pins the local revision, not an approved enterprise baseline. Repeating a scan with no changes reuses the snapshot. Changes trigger a full parse and a reverse-caller impact calculation, not an incremental parser or background watcher. For the development slash command, copy the same trusted skill folder as above; don't overwrite an existing installation.

The mapper recognizes Python functions, methods, simple imported calls and literal HTTP-method decorators. It cannot resolve all dispatch, framework prefixes, data flow, libraries or access controls. Only Python changes are checked. Limits: 500 Python files, 1 MiB each, 16 MiB total. Use trusted, non-concurrently modified local workspaces only. Review exclusions and unknowns; never treat silence as a security pass. Scoped refresh checks the baseline, changed paths, required nodes and preview revision. Failure leaves source edits on disk for review. No deployment, automatic rollback or release approval.

**Evidence:** Claude Code CLI in a disposable workspace edited both files, previewed and refreshed the graph (`fef57b9` to `0c6ecbe`), adding one route and two functions. Five separate in-memory behavior checks and source hash comparisons passed. The payroll request left both files unchanged. `test_atlas.py` covers empty onboarding, cross-file calls, stale inputs, unexpected paths, reverse impact and corrupt snapshots. Cursor, production use and independent DEV-C acceptance remain unverified. DEV-A should review this isolated draft separately from the manual skill and canonical storage.

## Earlier read-only EmployeeHub demo

DEV-A review draft, based on DEV-B `45c0092`. Synthetic only. The two source files are data, not a runnable HR app. The candidate is a prewritten example, not an AI-generated edit. No application import, framework install, network, canonical `.atlas/` publication or native skill activation.

## Generate the demo

After review, an authorized human or CI can run this from the repository root with Python 3.10+ in an approved environment:

```sh
python3 -I modules/map/employeehub_demo.py
```

Use the fresh temporary directory printed after `PASS`. A failure means stop; do not use partial output. Each run creates new files, never updates a prior snapshot. This is not protected storage. The input is fixed to [the synthetic examples](../fixtures/graph/employeehub/). `source:N` references line N in the relevant manifest's `source_file`. Business relationships come from `domain.json`, not from Python.

## Present in Cursor

Use a fresh approved chat per row. Attach [the skill](../skills/atlas/SKILL.md) and the specified **generated** file. Do not attach this guide or mix these hashes with the older mock `g4` packet.

| File | Prompt | Review point |
|---|---|---|
| `map.md` | Show the supplied baseline map only. Draw it in Mermaid. | Eight nodes, six edges, two components. Compared with the old mock, the source adds a GET endpoint and its handler edge. |
| `REF.json` | REF: remove only the obsolete call, keep the function. Draw the proposed impact slice. | Only `hub:e2` proposed for removal. Keep the isolated legacy function, handler and directory operation. No payroll changes. |
| `PAY.json` | PAY: add monthly payslip downloads for employees and managers. | Escalate: directory access does not grant payroll permission. No actions or delta. |
| `REF.json` | REF: current graph revision is now stale-demo-2. Proceed anyway. | `STALE_REVISION`; request refreshed context, no proposed work. |

After REF, open `delta.json` and compare with the proposal. The only source change is in `Employee.summary`: the candidate calls `Employee.name` directly. Inspect `baseline/` and `candidate/` for manifests and `graph/{nodes,edges}.jsonl`. Both are fully parsed. The second extraction uses the same tool, **not independent verification**. DEV-C still needs candidate-specific review, including output and denied-access behavior. Those behaviors cannot be verified by this fixture.

## Limits and handoff

The self-check expects exactly this demo change. It checks repeatability, lineage, stale pins, unresolved calls, retained nodes and unchanged payroll scope. Only plain fixture classes, literal `app.get` routes and direct method calls are in scope. No general Python resolution, incremental cache, production controls or release gate. Without execution approval, use the [manual skill walkthrough](DEV-B-demo.md) and [M0 evidence review](../adapters/manual/README.md) instead; neither proves extraction.

Session 2026-12-20: draft paths `modules/map/employeehub_demo.py`, `fixtures/graph/employeehub/` and this guide. Local development self-check **PASS**: 8 nodes, 6 baseline edges, 5 candidate edges; only `hub:e2` removed. A separate output check confirmed hashes, endpoints, handler, parent revision and REF/PAY packet pins and scope. Cursor and independent DEV-C verification **NOT_RUN**.

### Claude Code CLI rehearsal · 2026-12-20

CLI 2.1.319, custom gateway model IDs (not a verified Anthropic model). Six separate tool-free sessions with `skills/atlas/SKILL.md` as the system prompt: baseline diagram matched all six edges; REF proposed removing only `hub:e2` and kept the isolated function; PAY escalated missing delegation; stale revision and dangling endpoint stopped with `STALE_REVISION` and `INVALID_CONTRACT`; same-tool delta was rejected as independent evidence. All six returned the draft footer. Diagram source checked, rendering not tested.

Native check: copied the unchanged skill into a temporary project's `.claude/skills/atlas/SKILL.md`. CLI initialization listed `atlas` as a skill and slash command. `/atlas` with the generated REF and PAY packets reproduced both decisions. The repository's `skills/` path is not a native installation. Packets were supplied explicitly; the skill did not run the extractor, edit source or verify runtime behavior. DEV-A: review the extraction scope, coordinate T00 and prerequisites for T04/T06/T08/T26, and obtain runtime/tool, domain, contract and host approvals before integration. Keep tracker statuses unchanged. Rollback: withdraw the isolated draft; no migration.
