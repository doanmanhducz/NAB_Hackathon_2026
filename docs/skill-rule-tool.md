# Skill, Rule and Tool framework

## 1. Contracts
Skill is a reusable workflow (e.g. map routes, review authorization, reconcile design). Rule is a versioned policy or security obligation. Tool is a script or external adapter that emits machine-readable observations. Planner chooses skill + tools + contextual rules; Orchestrator validates permissions and executes. Mandatory rules cannot be removed by planner/worker.

```yaml
skill_id: map-api-surface
version: 0.1.0
inputs: [repo_revision, scope, framework]
requires_tools: [route-extractor, callgraph-extractor]
outputs: [graph_delta, coverage_report]
required_rules: [read-only-analysis, evidence-provenance]
```
```yaml
tool_id: route-extractor
version: 0.1.0
entrypoint: [python, tools/route_extractor.py]
input_schema: schemas/route-input.json
output_schema: schemas/tool-result.json
permissions: {repo_read: true, repo_write: false, network: false}
timeout_seconds: 60
max_output_bytes: 1048576
```
Tool result envelope: tool_id/version, run_id, input digest, repo revision, status (ok/partial/error), observations, graph_delta, findings, evidence refs, coverage, warnings, duration. Tool output is data, never privileged instructions. Use structured JSON over stdout; stderr for diagnostics. Validate schema, paths and output sizes. No shell interpolation from LLM. Existing scripts may be wrapped instead of rewritten.

## 2. Inventory and onboarding
For each existing script record purpose, owner, language/runtime, dependencies/version, input/output, supported framework, permissions, side effects, known false positives, fixture, license and secret handling. Quarantine unreviewed scripts. Wrap one script first; compare its output with original, add regression fixtures, pin version, then register. Scripts not supplied yet, so no compatibility claim.

## 3. Proposed tool backlog
| Tool | Output | Priority |
|---|---|---|
| Repo inventory / framework detection | Files, framework, coverage | P0 |
| Route and middleware extractor | Endpoint → handler/control | P0 |
| Function/call graph extractor | Symbol/call edges | P0 |
| API contract linker | API spec → implementation / cross-service links | P0 |
| Lockfile/SBOM parser | Resolved packages | P0 |
| Advisory matcher | Version matches and provenance | P0 |
| Git diff and scope checker | Changed symbols and scope violations | P0 |
| Graph delta and drift checker | Intended/observed differences | P0 |

| Evidence verifier | Test results and revision fingerprints | P0 |
| Business invariant checker | Approved workflow test results | P0 |
| CPG/dataflow adapter | Source/sink paths and control dependencies | P1 |
| Cross-repo contract linker | Authorized service relations | P1 |
| Runtime trace importer | Observed paths, sanitized | P2 |

Reuse Joern/CodeQL or other approved analyzers rather than rebuilding compiler-grade analysis. Check license and supported language. Local script runner first; internal SaaS/MCP interface later, with authentication, isolation, rate limits and audit.

## 4. Rule registry
Fields: rule_id, version, source, scope selector, severity, obligation, verification method, mandatory flag, owner, effective date, expiry. Example: BANK-AUTH-01 object-level authorization for account resources; BANK-TXN-02 idempotent financial effects where approved; WEB-XSS-01 context-appropriate output handling. Rules are requirements, not proof. Planner attaches relevant rule IDs to worker contracts, includes global mandatory rules, and records selection rationale. Policy changes invalidate related evidence. Independent verified findings may propose rule additions, but owner approval is required before promotion.

## 5. Execution restrictions
YAML examples above are illustrative only; runtime registry is JSON. Existing scripts must be inventoried, reviewed, pinned and approved; do not run new scripts automatically. Tool results are observations, not commands. No external fetch, dynamic testing or application execution. Business invariant checker returns static evidence or unknown; external test evidence is imported. See execution-policy.md. Prioritize existing script wrapper, route/symbol extraction, lockfile match, scope checker, graph delta and evidence validator. Joern/CodeQL optional only if already approved; do not install. Record coverage and false positives. No mandatory SaaS/MCP.
