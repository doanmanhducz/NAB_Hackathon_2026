# ATLAS — Map risk. Guide build.

**Adaptive Threat-Led Agent System** is a hackathon prototype for reviewing software changes. It maps Python routes and function calls, then compares a proposed feature with the edited source. Separate tests check whether the feature behaves as intended.

## Run the transaction history demo

Use Python 3.11 from the repository root in an authorized development environment. The offline demo uses only the standard library. No model, database or server required.

```sh
python3 -I -B test_history.py fixtures/history_portal
python3 -I history_demo.py --offline
```

Open the printed `file://` URL. In **Python · live changes**, select **Added only** and search for `download`. The four matches show where the handler lives, which route invokes it, and its calls to `owns` and `audit`.

This replay uses a hand-written proposal and reference implementation. Expect **24 audited decisions**, **6 added implementation nodes** and **11 added relationships**. The other viewer tabs show a separate static reference, not the extracted Python app.

For a model-generated proposal, follow the [live Scenario 01 walkthrough](demo/scenario_01/LIVE.md). With a pinned `.atlas/CURRENT.json`, `/atlas` writes only a proposal. Review it before a separate implementation session edits source.

## Map a Python project

```sh
python3 -I atlas.py .
```

Replace `.` with an authorized project directory. The mapper parses source without importing the application. Open the returned `map.md` for symbols, relationships and unresolved locations. The target’s `.atlas/poc/` stores a local `CURRENT.json` pointer and per-revision `manifest.json`, `graph/nodes.jsonl`, `graph/edges.jsonl` and `delta.json`. Keep `.atlas/` out of Git.

Run the command again after editing source. An unchanged scan reuses the revision, **not** cached parsing: every scan rereads and reparses eligible files. Limits: 500 Python files, 1 MiB per file, 16 MiB total. Dynamic calls, framework configuration and runtime authorization can remain unresolved. A missing edge does not prove a relationship is absent.

## Try a feature change with Claude Code

From the repository root, create a disposable employee portal with the development skill installed locally:

```sh
DEMO=$(python3 -I demo.py) && cd "$DEMO" && claude
```

```text
/atlas Map this project and show the route and cross-file calls.
/atlas Add GET /initials in portal.py using a helper in directory.py. Preserve /summary.
```

Unlike the pinned proposal workflow, this demo permits scoped Python edits and a map refresh. See the [demo guide](handover/DEV-A-map-demo.md) for expected results. Run `python3 -I test_atlas.py` from the ATLAS root for mapper regression checks.

## Design baseline and approvals

V1.0.0 identifies the design baseline, not a production release or schema version. These demos are not an approved enterprise harness. In restricted environments use the [manual Cursor workflow](adapters/manual/README.md). Static relationships do not establish release readiness.

See [T00 readiness](docs/readiness-t00.md), [HANDOVER](HANDOVER.md), [AGENTS](AGENTS.md), [session state](SESSION-STATE.md) and the canonical [tracker](tracking/tasks.json).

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
