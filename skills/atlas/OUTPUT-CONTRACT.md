# ATLAS `/atlas` output contract · draft 0.1

> DRAFT · demo proposal (IMP-DEMO-01 pending) · `SKILL.md` is unchanged; this file only fixes **where** and **in what shape** a `/atlas` run leaves its map.
> Layout follows `docs/knowledge-base.md`: canonical JSON/JSONL, Markdown generated for people, workers propose and a single writer publishes.

## Where things live in the target repository
```text
.atlas/
  CURRENT.json                                  # accepted revision pointer. Single writer only
  revisions/<revision>/manifest.json            # revision, parent, source commit, coverage, file hashes
  revisions/<revision>/graph/nodes.jsonl        # canonical baseline graph (docs/graph-schema.md)
  revisions/<revision>/graph/edges.jsonl
  revisions/<revision>/MAP.md                   # generated human view. Never edited by hand
  proposals/atlas/<proposal_id>.json            # written by /atlas. The only path /atlas may write
  proposals/atlas/<proposal_id>.md              # generated from the JSON by the renderer
knowledge/static/<snapshot>/domain-pack.md      # approved domain rules, read-only
```

## What `/atlas` does
1. Read `.atlas/CURRENT.json` and load the revision it names.
   - If there is no `CURRENT.json`, the mode is BROWNFIELD_INIT: give guidance only and write nothing.
   - If the requirement names a different base revision, stop with `STALE_REVISION`.
2. Read the domain pack under `knowledge/static/` if one is present. Its rules are mandatory, and its approval status is copied.
3. Read source only as needed. Cite `path:line` from the source root.
4. Write exactly **one** file, `.atlas/proposals/atlas/<proposal_id>.json`, in the shape below. Never edit `revisions/` or `CURRENT.json`.
5. End with the review as the final message: threats, actions, evidence, controls to reuse, UNKNOWN questions. Then the proposal path, and the usual last line: `changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`. The `changed_files` field refers to application source; the proposal file is the map deliverable.

## Proposal JSON (one object)
```json
{
  "schema": "atlas-proposal/0.1",
  "proposal_id": "<kebab-case feature slug>-p1",
  "worker": "atlas",
  "status": "proposed",
  "parent_revision": "<exactly CURRENT.json revision>",
  "source_commit": "<from the parent manifest>",
  "feature": {"title": "...", "requirement": "<one-paragraph summary>"},
  "domain_rules": [{"id": "H1", "pack": "<pack id and version>", "approval": "<as stated in the pack>"}],
  "graph_delta": {
    "add_nodes": [{"id": "", "type": "", "namespace": "", "attributes": {}, "provenance": "", "certainty": "declared|extracted|inferred", "status": "proposed"}],
    "add_edges": [{"id": "", "source": "", "target": "", "relation": "", "provenance": "", "certainty": "", "evidence_refs": []}],
    "remove_node_ids": [],
    "remove_edge_ids": []
  },
  "threats": [{"node_id": "<a ThreatCandidate node in add_nodes>", "title": "", "cwe": "", "severity": "HIGH|MEDIUM|LOW",
               "affects": ["<node ids>"], "action": "<what to do in this PR>", "evidence_expected": "<test or check>", "later_stage_hint": ""}],
  "control_gaps": [{"requires_edge": "<edge id>", "subject": "<node id>", "control": "<node id>", "why": ""}],
  "questions": [{"id": "Q1", "question": "", "status": "UNKNOWN", "reason": "", "owner": ""}],
  "coverage": {"read": ["<paths>"], "limits": ""}
}
```

### Rules
- **IDs**: `namespace:kind:name`, for example `boa:ep:exportsvc:POST:/exports`. Reuse parent IDs exactly; never rename them. New edges get stable IDs (`<ns>:e:<proposal short>-NN`).
- **Endpoints**: every edge endpoint exists in `add_nodes` or in the parent revision.
- **Node types and relations** come only from the layers in `docs/graph-schema.md`. A feature like this typically uses Service, Endpoint, Function, DataAsset, Actor, Boundary, Control, Operation, State, Invariant and ThreatCandidate, with EXPOSES, HANDLED_BY, INVOKES, READS, WRITES, CROSSES, REQUIRES, ENFORCES, IMPLEMENTS, TRANSITIONS_TO, SUBJECT_TO, VIOLATES, MITIGATED_BY and HAS_EFFECT.
- **Control gap**: a REQUIRES edge with no ENFORCES edge from the same subject to the same control, in parent plus delta. List each one in `control_gaps`.
- **Certainty**:
  - nothing is `verified`;
  - `extracted` needs a `path:line` in `provenance` or `evidence_refs`;
  - a design that is not written yet is `inferred`.
- **Policy**: undecided policy becomes a question with `UNKNOWN`. Never invent a rule.
- **No HTML** in any string. Keep labels short; the renderer builds the Mermaid.

## Generated Markdown (people)
The renderer turns a revision, or a proposal plus its parent, into Markdown. It contains:
- a header with the pins;
- a Mermaid `flowchart LR`, with parent context in grey, new items in blue and control gaps as dashed red edges;
- the `alias | stable ID | type` and `edge ID | source | relation | target` keys;
- tables of threats, actions and evidence;
- the control gaps, the UNKNOWN questions and the coverage.

The Mermaid is a projection: agents read the JSON, people read the Markdown.

## Promotion (after review)
1. The PR carries the proposal JSON and its generated Markdown.
2. A required check validates the proposal: schema, unique IDs, endpoints, parent equal to `CURRENT.json`, Mermaid rules.
3. CODEOWNERS review it.
4. On merge to master, the single writer (a CI job or maintainer, D07) publishes `revisions/<next>/` with `parent = <old>` and replaces `CURRENT.json`.
5. The next `/atlas` run starts from the new pin.

Until D07 is approved, promotion is manual and labelled as such.
