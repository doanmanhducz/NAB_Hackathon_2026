---
description: ATLAS secure change planning. Writes a map proposal for a feature into .atlas/proposals/atlas/
---
Plan the feature below with the ATLAS skill before any code is written.

Feature: $ARGUMENTS

1. Follow `skills/atlas/SKILL.md` and `skills/atlas/OUTPUT-CONTRACT.md` (vendor both into this repository).
2. Read `.atlas/CURRENT.json` and load that revision from `.atlas/revisions/`. If there is no `CURRENT.json`, give guidance only and write nothing.
3. Read the domain pack under `knowledge/static/` if one is present. Its rules are mandatory; undecided policy becomes an UNKNOWN question.
4. Read source only as needed and cite `path:line`.
5. Write exactly one file, `.atlas/proposals/atlas/<proposal_id>.json`, in the contract shape. Write nothing else: no source edits, no change to `revisions/` or `CURRENT.json`.
6. Final message: the review (threats with severity and CWE, action in this PR, evidence a reviewer should see, existing controls to reuse with path:line, UNKNOWN questions), then the proposal path, then the footer line.

After the run, generate the human view with `python3 -I tools/atlas_map.py validate .atlas .atlas/proposals/atlas/<proposal_id>.json` and commit both files in the PR.
