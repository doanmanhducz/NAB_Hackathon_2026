# ATLAS V1.0.0 — Cursor-Native Engineering Blueprint
2026-12-15 | Design baseline and manual QA prototype | Hackathon draft

**Adaptive Threat-Led Agent System — Map the risk. Guide the build.**

Try the [manual QA prototype in Cursor](adapters/manual/README.md), or start with the [T00 readiness and gap review](docs/readiness-t00.md), [HANDOVER](HANDOVER.md), [AGENTS](AGENTS.md), and [session state](SESSION-STATE.md). The machine-readable [tracker](tracking/tasks.json) is canonical: all tasks are TODO and environment decisions are OPEN. No executable harness, customer code, approved scripts, live advisory data or benchmark results are included.

V1.0.0 is the project baseline, not a production release or a contract schema version. Cursor is the primary interface; the core is portable. No database, Docker, arbitrary network access, arbitrary command execution or SDK is required. File-native persistence remains mandatory for the baseline. Optional database adapters are future work only in explicitly approved environments.

## Reading map
- Design: [architecture](docs/architecture.md), [ADRs](docs/architecture-decisions.md), [QA](docs/qa-review.md), [engineering principles](docs/engineering-principles.md), [quality attributes](docs/quality-attributes.md).
- Runtime: [Cursor integration](docs/cursor-integration.md), [plugin architecture](docs/plugin-architecture.md), [discovery](docs/project-discovery.md), [orchestrator](docs/orchestrator-design.md), [planner](docs/planner-design.md), [execution policy](docs/execution-policy.md).
- Intelligence: [graph](docs/graph-schema.md), [domain](docs/business-domain.md), [CVE](docs/cve-mapping.md), [memory](docs/knowledge-base.md), [toolkit](docs/skill-rule-tool.md).
- Engineering: [performance](docs/performance-design.md), [observability](docs/observability.md), [recovery](docs/recovery-strategy.md), [documentation](docs/documentation-strategy.md), [model routing](docs/model-routing.md), [controlled uplift](docs/self-uplift.md).
- Delivery: [plan](docs/plan-tracking.md), [benchmark](docs/benchmark-strategy.md), [demo](docs/demo-plan.md), [research basis](docs/research-basis.md), [research gap](docs/research-gap.md), [package checks](PACKAGE-CHECKS.md).


## Three-developer delivery addendum
See [docs/team-delivery-plan.md](docs/team-delivery-plan.md) and the canonical `tracking/team-plan.json` for ownership, PR sequencing and role handovers. DEV-A is the sole merge coordinator and canonical tracker writer; independent review and enterprise approvals remain mandatory. All tasks remain TODO and all gates OPEN. The task DAG and role ownership are retained; T13 and D03 now cover independent evidence fixtures. No commercial scanner integration is in scope.

## Standalone scope
No commercial scanner dependency, adapter, import, fixture, demo step or product comparison. ATLAS produces its own findings using approved local tools and reasoning. Independent synthetic ground truth is held out from implementation agents; authorized external verification, if available, is distinct from ATLAS runtime. Offline CVE advisory snapshots remain in scope.
