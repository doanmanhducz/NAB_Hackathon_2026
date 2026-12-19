# Scenario 01 · live Python rehearsal

This is a separate, disposable transaction-history fixture. It does not run Bank of Anthos or replace the hand-built threat map, pilot results or oracle. Use a development machine with Python 3.11 and an approved Claude Code configuration. The Python tools use only the standard library. The model may require network access. Never attach real records.

## Fast path: deterministic offline rehearsal

```sh
python3 -I -B test_history.py fixtures/history_portal && python3 -I history_demo.py --offline
```

Open the printed file URL. This uses a **hand-authored** proposal and reference implementation, not model output. The runner validates the proposal against the fresh baseline, adds the reference source, compares graph changes and generates the interactive view. The reference is never copied into the model workspace in the live path below.

## Local evidence · 2026-12-20

Claude Code CLI with a configured model gateway generated a proposal, then a separate session wrote only `exports.py`. The successful CLI rehearsal supplied the synthetic files inline. The initial attempt timed out; the CLI required `Edit(./.atlas/proposals/atlas/history-csv-p1.json)` for the Write tool rather than a `Write(...)` permission. Never grant broad edit permissions to the proposal worker.

Generated candidate `2bb3e640e164` passed 24 audited decisions. All six implementation nodes and 11 direct relationships matched; 18 locations remained unresolved. The six proposed threats and five open questions are not evidence of enforcement. The offline reference viewer passed WebKit checks: three route cards, 19 total relationships, 11 additions, four download matches, and switching back to the static view. Stale proposal, corrupt graph and drift checks rejected bad inputs without changing either pointer. No independent acceptance or benchmark claim.

## 1. Establish the baseline for a live rehearsal now:

From the ATLAS root:

```sh
ROOT=$PWD
APP=$(python3 -I history_demo.py) && cd "$APP" && claude
```

The launcher copies the synthetic bank module, ticket, domain pack, native skill and proposal contract into a fresh directory. It extracts local source relationships, then pins a synthetic baseline at `.atlas/CURRENT.json`. The source identifier is a content digest, not a Git commit. Try `/atlas Show the pinned map only`.

## 2. Ask for the proposal

```text
/atlas Scenario 01 proposal only. Read request.md and the pinned baseline and domain pack. Produce the history-csv-p1 proposal per the bundled output contract. Include the exact intended implementation nodes and direct call edges described in the ticket. Do not implement.
```

Permit reads and one new proposal JSON only. Exit Claude, then run:

```sh
python3 -I "$ROOT/history_demo.py" "$APP"
```

Review `.atlas/proposals/atlas/history-csv-p1.md` and JSON. Check the identity, ownership at both decisions, terminal processing states, key scope, audit privacy and unresolved policy. The contract validator is structural, not a security gate. Stop on gaps. Approval for this exercise does not approve banking policy.

## 3. Implement separately after review

Start a new Claude session in `$APP`. Use a plain request, **not `/atlas`**. Allow only `exports.py` creation and reads. The proposal worker must never edit application code.

```text
Implement the synthetic request.md in exports.py only, following bank.py, the H1–H4 domain pack and the reviewed history-csv-p1 proposal. Use exact intended names and direct calls. No commands, edits to other files, packages or network. Do not change the baseline or proposal.
```

Review the Python source before executing it. Exit Claude, then run from the same shell:

```sh
python3 -I -B "$ROOT/test_history.py" "$APP" && python3 -I "$ROOT/history_demo.py" "$APP"
```

Open the printed `history-viewer.html` locally. Select **Added only**, filter by `download`, and inspect the caller and evidence lines. The original three tabs still describe the static reference, not this Python program. Restart at step 1 for a new rehearsal.

The check compares added File, Function and Endpoint IDs plus CONTAINS, HANDLED_BY and CALLS triples. It does not establish enforcement, concurrency safety or full data flow. Local candidate snapshots stay in `.atlas/poc/`; the original scenario pointer is not promoted. Runtime checks call reviewed Python functions in memory with trusted synthetic actors, not an HTTP service. No publication, deployment or release authorization.
