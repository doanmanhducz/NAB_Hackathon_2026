# Atlas Map — graph schema
Directed typed property multigraph. Store relevant symbols and evidence, not entire AST centrally. Separate baseline, intended, observed and proposed views; revisions immutable. Optional approved CPG adapter.

| Layer | Nodes | Relations |
|---|---|---|
| Code | File, Function, CallSite, Source, Sink | CONTAINS, CALLS, FLOWS_TO, CONTROL_DEPENDS_ON |
| Application | Repo, Service, Endpoint, Event, DataAsset | EXPOSES, HANDLED_BY, INVOKES, READS, WRITES, PUBLISHES, CONSUMES |
| Dependency | PackageVersion, Release, Advisory | USES, DEPENDS_ON, AFFECTED_BY, CONTAINS |
| Identity/trust | Actor, Role, Permission, Boundary, Control | REQUIRES, ENFORCES, CROSSES, OWNS |
| Business | Domain, Capability, Operation, State, Invariant | IMPLEMENTS, TRANSITIONS_TO, SUBJECT_TO |
| Risk | ThreatCandidate, CWE, CVE, Condition, Impact | HAS_PRECONDITION, HAS_EFFECT, VIOLATES, MITIGATED_BY |
| Delivery | Task, Worker, Rule, Finding, Evidence, Change | ASSIGNED_TO, APPLIES, CHANGES, VERIFIES, SUPPORTS |

Node fields: id, type, namespace, attributes, provenance, certainty, status. Edge fields: id, source, target, relation, provenance, certainty, evidence_refs. Snapshot manifest: schema_version, revision, parent, source fingerprint, view, tool versions, coverage, file hashes. Certainty: declared, extracted, inferred, verified (scope explicit); owner approval separate. Stable IDs from namespace + qualified symbol or method/path; explicit rename map. Unknown dynamic dispatch, reflection, config and external links recorded, not silently dropped. Validate endpoint existence, edge type compatibility, uniqueness, ACL and provenance. No inferred edge promoted by LLM alone.

Extraction: inventory → framework route/handler/middleware → symbol/call graph → data/control flow if supported → lockfile/SBOM → business bindings → threat candidates. Cross-repo only authorized contracts and approved evidence. Bounded BFS/DFS, reverse dependency closure, graph diff and topological sort; cap depth/size and report truncation. Global config change or parser failure requires broad re-extraction. Reachability is not exploitability.

Example (synthetic): Endpoint api.transfer HANDLED_BY Function fn.transfer; fn.transfer IMPLEMENTS Operation op.transfer; op.transfer SUBJECT_TO Invariant inv.authorized; fn.transfer USES PackageVersion pkg.demo; pkg.demo AFFECTED_BY Advisory adv.demo. Link evidence to each assertion; demo advisory is fictional. Chain risk records shared invariant, ordered or unordered conditions, controls, supporting and contradicting evidence, uncertainty and owner. Do not generate live exploit requests.
