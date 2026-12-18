# DEV-A context rehearsal · B-L1

Public synthetic input, authored by DEV-B to exercise the documented DEV-A interface. Not a real dispatch, approval, frozen schema or repository scan. Pair with `history-heading.md` and `domain-packs/history-export.md`. All referenced paths and IDs are fictional data, not files to open.

## Planner and worker contract

| Input | Value |
|---|---|
| plan_id / task_id / case | plan-8 / title-1 / B-L1 |
| base_revision / current_revision / candidate_revision | demo-7 / demo-7 / demo-8 |
| base source fingerprint / current source fingerprint | src-7 / src-7 |
| graph_revision / current graph revision | g7 / g7 |
| policy / required global rules | policy-3 / scope@1, evidence@1 |
| dependencies | inventory-7: satisfied in simulation only |
| read paths / write paths | `demo/history-heading.md` / `demo/history-heading.md` |
| interface and budget | One heading substitution only. No interface, dependency, migration, access, filter, formatting or ordering changes. |
| skill / tools | atlas / none |
| contextual rules / business invariants | H1, H2, H3, H4 from H v0.1; D04 approval pending |
| affected nodes | file.heading, op.export, op.retrieve |
| acceptance | Proposed heading is `Transaction history`; preserve all other behavior and access checks. |
| evidence required | candidate heading diff, preserved filter and formatting evidence, ownership review, independent H1–H4 disposition |

Supplied mock rule text: `scope@1` permits only the exact paths and behavior budget above. `evidence@1` requires evidence pinned to the candidate for each mandatory check. Neither rule grants actual permission. No external checks supplied.

## Map excerpt

Baseline view `g7`, source fingerprint `src-7`, namespace `demo`, provenance `map-7/history` unless noted. All facts declared for this mock, not observed or verified. This is a bounded human-readable projection, not a serialized graph snapshot.

| ID | Type | Meaning |
|---|---|---|
| file.heading | File | `demo/history-heading.md` |
| fn.render | Function | renders heading |
| op.export | Operation | history report generation |
| op.retrieve | Operation | report retrieval |
| inv.owner | Invariant | H1 ownership at retrieval |
| pkg.format | PackageVersion | fictional formatter 1.0 |
| adv.demo | Advisory | fictional advisory; source `offline-2` |

| Edge | Source | Relation | Target | Evidence reference |
|---|---|---|---|---|
| e1 | file.heading | CONTAINS | fn.render | map-7/history |
| e2 | fn.render | IMPLEMENTS | op.export | map-7/history |
| e3 | op.retrieve | SUBJECT_TO | inv.owner | map-7/history |
| e4 | fn.render | USES | pkg.format | map-7/history |
| e5 | pkg.format | AFFECTED_BY | adv.demo | offline-2 |

## Impact and context supplied by planner

- Impact revision `g7`, fingerprint `src-7`. L1 excluded with supporting `map-7/help` record in the case. L2 concerns `op.retrieve`; coverage of actual ownership enforcement is unknown. L3 caller coverage omitted; impact unresolved. The listed affected nodes are supplied by the planner, not necessarily connected within this excerpt.
- Coverage partial. Account authorization implementation, audit operation and job deduplication details omitted. No proposed or observed candidate graph. No candidate evidence.
- Offline snapshot `offline-2`: fictional version match only. Applicability and reachability unknown. No dependency upgrade in the budget.
