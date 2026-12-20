# ATLAS — Map risk. Guide build.

**Adaptive Threat-Led Agent System** is a hackathon prototype for reviewing software changes. It maps Python, Spring Boot and React source relationships, then compares a proposed feature with the edited source. Separate tests check whether the feature behaves as intended.

## Run the transaction history demo

Use Python 3.11 from the repository root in an authorized development environment. The offline demo uses only the standard library. No model, database or server required.

```sh
python3 -I -B test_history.py fixtures/history_portal
python3 -I history_demo.py --offline
```

Open the printed `file://` URL. In **Python · live changes**, select **Added only** and search for `download`. The four matches show where the handler lives, which route invokes it, and its calls to `owns` and `audit`.

This replay uses a hand-written proposal and reference implementation. Expect **24 audited decisions**, **6 added implementation nodes** and **11 added relationships**. The other viewer tabs show a separate static reference, not the extracted Python app.

For a model-generated proposal, follow the [live Scenario 01 walkthrough](demo/scenario_01/LIVE.md). With a pinned `.atlas/CURRENT.json`, `/atlas` writes only a proposal. Review it before a separate implementation session edits source.

## Map a Python, Spring Boot or React project

```sh
python3 -I atlas.py .
```

With the development skill installed, use `/atlas Map this project.` instead of running the command yourself. The trusted skill folder needs `SKILL.md`, `atlas.py` and `SpringMap.java` together. The mapper detects languages by extension.

- **Spring Boot (Java):** requires a local JDK 17+ (`java` on PATH). The bundled helper uses the compiler parser only, not Maven, Gradle or the application. Maps top-level methods, controller mappings with a single literal path and verb, and simple field calls.
- **React:** requires local `tree-sitter` (tested 0.26.0), `tree-sitter-javascript` (0.25.0) for JS/JSX and `tree-sitter-typescript` (0.23.2) for TS/TSX, available to `python3 -I`. Maps top-level functions, arrow functions, JSX component references and relative imports.
- **Mixed projects:** matches root-relative `fetch` and `axios.get/post/...` calls to a unique Spring method and path, including simple path variables. `INVOKES` and Java/JS `CALLS` are inferred, not proof of runtime routing. Proxies, custom clients, aliases, dependency injection, nested scopes and dynamic mappings can produce missing or incorrect links. Run `python3 -I test_web.py` for the synthetic cross-stack check.
- **Python:** standard library only. Existing Python demo commands are unchanged.

Replace `.` with an authorized project directory. The mapper parses source without importing the application. Open the returned `map.md` for symbols, relationships and unresolved locations. The target’s `.atlas/poc/` stores a local `CURRENT.json` pointer and per-revision `manifest.json`, `graph/nodes.jsonl`, `graph/edges.jsonl` and `delta.json`. Keep `.atlas/` out of Git.

Run the command again after editing source. Scans reread and hash eligible files. Unchanged scans reuse the stored graph without parsing; changes trigger a full parse. Limits: 500 source files, 1 MiB per file, 16 MiB total. Dynamic calls, framework configuration and runtime authorization can remain unresolved. A missing edge does not prove a relationship is absent.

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
