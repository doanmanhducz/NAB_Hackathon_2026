# ATLAS artifact for Bank of Anthos `f86183a`: what a target repository holds

> DRAFT · demo · owner approval UNAPPROVED · `changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`

This folder is what ATLAS proposes a team commits to its repository: a versioned, machine-readable map of the application with its threat model, plus generated views for people. The layout follows `docs/knowledge-base.md`. The record format follows `docs/graph-schema.md`, and the proposal shape follows `skills/atlas/OUTPUT-CONTRACT.md`. Drop `.atlas/` and `knowledge/` at the root of the target repository.

## Start here
| You are | Read |
|---|---|
| A developer or reviewer | `.atlas/revisions/boa-f86183a-c2/THREAT-MODEL.md`: threats by severity with the action and the evidence to expect, controls and gaps per endpoint, a diagram per service, open questions |
| An agent (`/atlas`, Cursor, Claude Code) | `.atlas/CURRENT.json`, then that revision's `graph/nodes.jsonl` and `graph/edges.jsonl`. Shortcuts: `.atlas/indexes/<revision>/endpoint-security.json`, `threats.json`, `by-service.json` |
| An auditor | `manifest.json` (file hashes, source commit, tools), `events.jsonl` (hash-chained journal), `ledger.jsonl` (what was accepted, by whom), `evidence-index.json` and `.atlas/evidence/<digest>/excerpt.json` (the cited lines) |

## How it was built: deterministic code for structure, AI for threats

| Revision | Built by | Content |
|---|---|---|
| `boa-f86183a-c0` | **Code, no model.** `atlas.py`, the teammate's mapper at `8639238` (Python `ast`, `SpringMap.java` for Spring Boot), then `tools/code_to_revision.py` | 137 nodes, 152 edges: 6 services, 31 files, functions, 11 Java routes, calls |
| `boa-f86183a-c1` | **Code, no model.** `tools/add_flask_routes.py` (Python `ast`): Flask routes and the functions nested in `create_app`, which the mapper does not see | 199 nodes, 280 edges, 33 endpoints |
| `boa-f86183a-c2` (CURRENT) | **AI, then checks.** `/atlas` threat-models the whole application on the c1 map (proposal `boa-threat-landscape-p1`, Sonnet 5.5, $0.98, 258 s). Validator, evidence and coverage checks pass, then the demo single writer (`tools/atlas_writer.py`) merges it | 271 nodes, 466 edges: 4 actors, 4 boundaries, 7 data assets, 28 controls (20 read in code with `path:line`), 5 invariants, 24 threat candidates (6 HIGH, 11 MEDIUM, 7 LOW), 31 control gaps, 8 UNKNOWN questions |

Deterministic code cannot produce the threat landscape: it sees structure, not meaning. The AI layer is held to rules that code checks:
- every record marked `extracted` cites a `path:line` that exists (305 references, none missing);
- every endpoint that is not a probe is assessed (18 of 18, plus 15 probes listed);
- REQUIRES and ENFORCES share a subject, so a gap is real;
- nothing is `verified`;
- the 72 records the model wrote keep status `candidate`, and the owner approval is UNAPPROVED (`docs/graph-schema.md`: no inferred edge is promoted by an LLM alone).

The 4 excerpts from secret-bearing files (`extras/jwt/jwt-secret.yaml`, database manifests and config) are withheld. Only their hashes and line numbers are kept.

## Top findings in the current revision (all pre-existing in Bank of Anthos)

| Severity | Threat | Where (from the map) |
|---|---|---|
| HIGH, CWE-321 | The JWT signing key is committed to the repository, so anyone can forge any customer | `extras/jwt/jwt-secret.yaml`, used by every authenticated route |
| HIGH, CWE-798 | Weak database passwords are committed in the manifests | `kubernetes-manifests/ledger-db.yaml:18`, `accounts-db.yaml:19` |
| HIGH, CWE-522 | The OAuth client receives the full session JWT; consent is an unbound cookie | `GET/POST /consent`, `GET /login` |
| HIGH, CWE-367 | Concurrent payments can pass the same balance check | `POST /transactions`, `POST /payment` |
| HIGH, CWE-319 | Credentials, SSN and session cookie travel over HTTP | `POST /login`, `POST /signup`, `GET /home`, `POST /payment` |
| HIGH, CWE-345 | A signed-in customer can credit accounts from an unverified external source | `POST /deposit`, `POST /transactions` |

A second, independent run (`landscape/runs/L1`) reached the same HIGH themes, in 24 threats with 7 HIGH.

## Pending proposal: the next feature, started from this revision
`.atlas/proposals/atlas/transaction-history-export-p1.json`, with its generated `.md`, is the export feature's threat model.
- Written by `/atlas` from `boa-f86183a-c2` (run F2, $0.63, 131 s).
- Valid against CURRENT.
- Reuses 4 existing threats, 4 existing controls (token verification and account match among them), a boundary, an actor and a data asset.
- Adds 3 routes, 9 threat candidates, 8 required controls and 24 control gaps, plus 10 UNKNOWN questions for the rules owner.

It stays a proposal until review. It is what a PR would carry.

## Life cycle
1. A developer runs `/atlas` on a feature. It reads `CURRENT.json`, reuses the revision's control and threat IDs, and writes one file: `.atlas/proposals/atlas/<feature>-p1.json`.
2. The PR carries the proposal and its generated `.md`. A required check runs the validator, the evidence check and the convention check.
3. CODEOWNERS review it. This was not run in the demo: owner decisions D04 and D07 are open.
4. On merge, the single writer publishes the next revision and replaces `CURRENT.json`. The journal and ledger record it.

The source it describes is the submodule `demo/scenario_01/bank-of-anthos` (pinned at `f86183a`). Every `path:line` resolves against it, and `manifest.json` `file_hashes` match it.

Rebuild this folder: `git submodule update --init --depth 1 demo/scenario_01/bank-of-anthos`, then `demo/scenario_01/landscape/build_artifact.sh bank-of-anthos landscape/runs/L2/boa-threat-landscape-p1.json landscape/runs/F2/transaction-history-export-p1.json`. The script works from `demo/scenario_01`, so paths are relative to it.

## Limits
- Static reading of one commit. Nothing was executed or tested, and reachability is not exploitability.
- The threat model was written by one model in one run and checked for form and reach, not for correctness. Two runs agree on the HIGH themes, but nobody has reviewed it.
- Code extraction misses library calls (for example `verifier.verify`), configuration and runtime routing. The AI adds those as controls only when it read the line.
- The single writer is a demo script, not an approved controller. Git is not the audit boundary.
