# ATLAS V1.0.0 — Architecture
## 1. Product and boundaries
ATLAS is a business-aware, graph-driven, tool-augmented security control plane for AI-assisted software development in restricted enterprise environments. Core loop: Orchestrator → Planner → scoped worker contracts → independent reconciliation → graph/evidence update → gate/replan. It operates independently of commercial security platforms and does not replace authorized testing. Goal: fewer redundant QA calls and safer scoped changes; improvement must be measured.

## 2. Logical architecture
```mermaid
flowchart TD
 R[Requirement or feature ticket] --> O[Atlas Core]
 O --> P[Atlas Planner]
 P <--> M[Atlas Map and Memory]
 D[Approved business profile] --> M
 I[Offline advisory snapshot] --> M
 P --> V[Validated DAG and contracts]
 V --> W[Sequential or approved parallel workers]
 W --> X[Proposed changes and evidence]
 X --> Q[Independent reconciliation and static gate]
 Q --> O
 Q --> H[Human AppSec or authorized CI]
 O --> M
 G[Atlas Guard: host permissions and tool allowlist] --> W
 G --> Q
```

| Module | Responsibility |
|---|---|
| Core | Deterministic lifecycle, scheduling, retries, budget, state and escalation |
| Planner | LLM proposes design, threats, task DAG, scoped obligations; validated by Core |
| Map | Typed graph, intended/observed/baseline/delta, provenance and bounded retrieval |
| Domain | Business classification, approved workflow and invariants |
| Intel | Local dependency/advisory matching, applicability and reachability status |
| Memory | File-native snapshots, event journal, indexes and checkpoints |
| Toolkit | Skills, rules and approved script adapters |
| Guard | Policy validation and host-enforced permissions; no prompt-only boundary |
| Trace / Verify | Ledger, evidence, static reconciliation, handoffs and gates |
| Context / Router | Relevant subgraph and approved model selection; budget |
| Evidence handoff | Record independent authorized verification evidence; no autonomous execution |

## 3. Greenfield
Requirements → domain profile → owner-approved critical invariants → intended graph G0 and threat candidates → validated task DAG → workers (sequential default) → proposed patch and graph delta → independent extraction of observed G1 → reconcile drift → static gate → external verification pending or authorized release decision. Planned package versions are provisional until resolved. Worker cannot approve own high-risk change. Replan when material drift, scope conflict or missing evidence occurs.

## 4. Brownfield
Read-only baseline at source fingerprint/commit; record parser coverage, unknown edges and existing debt. Map proposed feature onto baseline and compute impacted closure including business operations, controls, dependencies and callers. Unrelated debt gets owner ticket; related debt gets review; unacceptable or critical unknown risk blocks affected scope and escalates. Planner sets change budget (paths, interfaces, dependencies, migrations). No broad refactor. Reconcile patch against baseline and intended delta; preserve approved debt with expiry. New approved advisory import can trigger impact review without code change.

## 5. Runtime modes
M0 manual: Markdown contracts, human invokes approved tools and transfers outputs. M1 local: approved Python controller and file-native storage, sequential dispatch. M2 optional: host-supported parallel workers with isolated write scopes and single KDB writer. Same schemas and gates across modes. No mandatory database, Docker, Git, third-party packages, web search, or subagents. Git/worktrees only if approved; otherwise human-controlled patch handoff and file fingerprints. If no approved runtime, M0 cannot claim automated enforcement or graph extraction.

## 6. Security boundary and release
Agent reasoning and source edits only within host-approved scope. Tools parse code as data; no import/execute application, package install, arbitrary shell, HTTP, Docker, live pentest. Host permissions must enforce these restrictions; if unavailable, manual mode with no execution. Static evidence is not runtime proof. Distinguish STATIC_READY, EXTERNAL_VERIFICATION_PENDING, BLOCKED and RELEASE_APPROVED. Only authorized human/release system may approve release with required external evidence. No deployment by ATLAS.

## 7. Suggested repository layout
```text
atlas-harness/
  AGENTS.md
  agents/                 # Markdown roles
  skills/                 # SKILL.md
  rules/                  # Markdown + executable JSON policy
  tools/                  # approved scripts + registry.json
  policies/               # JSON, protected from worker writes
  schemas/                # contracts and validation
  knowledge/static/       # approved advisory and domain snapshots
  .atlas/                 # project state, protected writer
  fixtures/               # synthetic only by default
  docs/
```
No executable harness in this design package. Use JSON for machine configuration (standard library has no YAML parser). Store sensitive evidence separately with ACLs and retention. See module docs for contracts.

## 8. Cursor integration and implementation layout
Cursor-native integration is the default delivery adapter, not a required dependency of graph, storage or security logic. Use a small modular monolith with explicit ports and a static plugin registry; do not build a distributed agent runtime, separate IDE, server or general plugin marketplace. Core owns state transitions, contract validation, task eligibility, budget and revision checks. Adapters own Cursor interaction, language extraction, storage and optional model routing. Guard owns policy decisions; actual enforcement is outside agent control. Cursor dispatch is human/agent-mediated unless a supported and approved programmatic API is proven. Do not claim deterministic agent spawning from deterministic DAG scheduling.

```text
atlas-harness/
  AGENTS.md
  .cursor/{rules,skills,agents}/  # only supported, approved native integration
  core/                         # state machine, contracts, scheduler
  ports/                        # stable interfaces
  adapters/{cursor,manual,storage,language}/
  modules/{map,domain,intel,verify,context,trace}/
  tools/                        # reviewed scripts, protected registry
  policies/ schemas/ knowledge/static/ fixtures/ tests/ docs/
  .atlas/                       # per-project protected state
  tracking/                     # implementation tracking, not runtime KDB
```

One workspace can expose the entire developer workflow; external advisory curation, host enforcement, model inference and authorized runtime verification remain external trust boundaries. The harness never connects to a production banking database merely because it is attached to a repository. Database schema/migration files may be analyzed as data; live database access requires a separate approval and is outside MVP.

Project onboarding discovers supported language, framework, dependency ecosystem, source boundaries and domain profile; unknowns degrade explicitly. First build a baseline, then update incrementally with content fingerprints and dependency-aware invalidation. Keep global mandatory rules and independent security checks. Quality attributes are acceptance requirements, not demonstrated performance. See [engineering principles](engineering-principles.md), [Cursor integration](cursor-integration.md), [plugin architecture](plugin-architecture.md), [performance](performance-design.md), [quality attributes](quality-attributes.md) and [controlled uplift](self-uplift.md).

## Standalone scope
No commercial scanner dependency, adapter, import, fixture, demo step or product comparison. ATLAS produces its own findings using approved local tools and reasoning. Independent synthetic ground truth is held out from implementation agents; authorized external verification, if available, is distinct from ATLAS runtime. Offline CVE advisory snapshots remain in scope.
