# Atlas Core — orchestration
State machine: INTAKE → BASELINE_OR_DESIGN → PLAN → DISPATCH → RECONCILE → STATIC_GATE → HANDOFF. Side states BLOCKED, WAIT_APPROVAL, REPLAN, FAILED, EXTERNAL_VERIFICATION_PENDING. Release approval external. Each transition requires expected revision, actor, policy version, event ID, evidence and reason. Idempotent replay; bounded retries; budget/time limit; fail closed on malformed output, stale state or denied tool.

Scheduler validates DAG acyclic, dependency success, interface contracts and write-scope conflicts. Sequential default. Optional parallel only with approved isolation; serialize overlapping files, migrations and shared interfaces. Workers read fixed graph revision and submit proposals, never write canonical KDB. Core validates base revision and conflict, commits via single writer, requeues stale tasks. Manual mode uses same contracts with human dispatch and no claim of automation.

Events: ticket received, graph snapshot committed, advisory imported, plan approved, task assigned, worker proposal, evidence stale, gate result, escalation. No automatic network polling. Persist checkpoint after accepted transition. Orchestrator never delegates policy enforcement to an LLM. Human approves scope expansion, critical business unknowns, exceptions and release.

## Cursor dispatch boundary
Core computes eligible tasks deterministically; actual agent dispatch is Cursor-mediated or manual unless a verified approved API exists. Use typed ports and static registry. Trace all accepted transitions and failures; recovery follows recovery-strategy.md. Sequential M1 first; M2 optional. Never invoke arbitrary commands or create an unapproved agent runtime to bypass missing native features.
