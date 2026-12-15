# ATLAS V1.0.0 — Package checks
- This package is a standalone design baseline with a manual Cursor QA prototype. The 33-task DAG and 11 open decisions are retained. The project baseline is separate from task and fixture schema versions.
- The [SHA-256 manifest](manifest.sha256.json) lists the design, tracking and prototype files; it excludes itself, Git metadata and the pre-existing `RANDOM.md` placeholder.
- The [manual QA guide](adapters/manual/README.md) lists the ready, stale and missing-evidence cases and their expected review outcomes. These authored expectations are not a held-out oracle.
- Static checks passed: the three packets match the draft JSON Schema; fixture revision and evidence-reference differences match their documented cases. The tracker and team-plan baselines agree, the task graph is acyclic, and task and gate references resolve.
- Runtime, native Cursor workflow, host-authorization, independent review and external verification are `NOT_RUN`. Bibliography and performance claims are not verified.
