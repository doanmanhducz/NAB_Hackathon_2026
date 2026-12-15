# Atlas Planner
Inputs: requirement, approved domain profile, source fingerprint, relevant graph revision, impact closure, debt, local CVE snapshot, mandatory rules, approved tools and budget. Outputs structured proposal: plan_id, base_revision, tasks, dependencies, affected nodes, security obligations, change budget, required evidence, assumptions, unknowns, approvals and escalation. Validate schema, acyclicity, references, policy and budget before dispatch.

Worker contract: task_id, base source fingerprint, graph revision, allowed read/write paths, interface contract, dependencies, relevant subgraph, business invariants, skill IDs, mandatory/contextual rule IDs and versions, tool IDs, acceptance criteria, evidence requirements, budget. Worker result: patch or changed files, action IDs, proposed graph delta, evidence refs, unresolved risks, coverage, requested scope changes. No self-approval.

Context loading: global policy → task contract → relevant skills/rules → bounded graph slice → source evidence → previous decisions. Record omissions and truncation. Replan only on material drift, failure, stale revision, new relevant advisory or approval change. Unknown critical evidence escalates; never loop indefinitely. Deterministic scheduling, matching and validation do not require LLM calls.

## Performance and adaptation
Use project profile and capability matrix to select supported adapters. Context compiler records cache keys, selected rules/skills, omissions and budget; mandatory rules always present. If critical context omitted, block/replan. Compare incremental impact with full rebuild on fixtures. Propose improvements via self-uplift.md, not silent contract changes.
