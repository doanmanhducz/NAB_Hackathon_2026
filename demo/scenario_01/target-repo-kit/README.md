# Target-repo kit: what `/atlas` needs, and what it leaves, in an application repository

> DRAFT · demo · branch stays local · not an approved Cursor integration (capability matrix in `docs/cursor-integration.md` still UNKNOWN)

Copy this folder's contents into the application repository, for example a Bank of Anthos fork. Also vendor `skills/atlas/SKILL.md`, `skills/atlas/OUTPUT-CONTRACT.md` and `demo/scenario_01/tools/atlas_map.py`, the last one as `tools/atlas_map.py`.

| Path | Who writes it | Purpose |
|---|---|---|
| `.cursor/commands/atlas.md`, `.claude/commands/atlas.md` | maintainers | the `/atlas` command in Cursor or Claude Code |
| `.atlas/CURRENT.json` | single writer only | pointer to the accepted revision |
| `.atlas/revisions/<rev>/graph/*.jsonl`, `manifest.json` | single writer only | canonical map: agents read this |
| `.atlas/revisions/<rev>/MAP.md` | generated | human view: Mermaid and ID keys |
| `.atlas/proposals/atlas/<id>.json` | `/atlas` | proposed change to the map for one feature |
| `.atlas/proposals/atlas/<id>.md` | generated | human view of the proposal, reviewed in the PR |
| `knowledge/static/<snapshot>/domain-pack.md` | domain owner | business rules `/atlas` must apply |

Lifecycle:
1. A developer runs `/atlas <feature>`.
2. The proposal JSON and its Markdown go into the PR.
3. A required check validates them, and CODEOWNERS review.
4. On merge to master, the single writer publishes `revisions/<next>/` and updates `CURRENT.json`.
5. The next `/atlas` starts from that pin.

A reference proposal, built by hand, is in `../example-proposal/hand-built/`.
