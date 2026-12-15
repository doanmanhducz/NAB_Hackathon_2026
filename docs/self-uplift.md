# Controlled self-uplift and continuous improvement
ATLAS and the implementing Cursor agent may inspect their own approved artifacts, trace failures, detect repeated manual steps, propose new skills/rules/tools/adapters, improve context retrieval and simplify architecture. This is structured engineering feedback, not autonomous training or self-granted permissions.

## Improvement loop
1. Observe: collect approved trace, regression, benchmark or maintenance evidence; redact sensitive data.
2. Diagnose: identify root cause and affected contracts; distinguish observed facts from hypotheses.
3. Propose: create improvement record (ID, trigger, baseline, affected modules, risk, alternatives, expected benefit, tests, rollback, owner). Classify as documentation-only, compatible module change, contract/architecture change or protected security change.
4. Review: ordinary scoped code changes follow task approval; architecture/schema changes require ADR and migration/compatibility review; policy, registry, permissions, provider, mandatory checks and acceptance thresholds require independent authorized owner approval. Never approve own changes.
5. Implement only approved scope in a synthetic or authorized workspace. Newly generated scripts remain unapproved until reviewed and pinned. No arbitrary execution, installation, network or live tests.
6. Validate using authorized fixture tests and matched benchmark. Reject if security coverage regresses, scope expands or evidence is missing. Compare before/after and record cost/latency and quality.
7. Promote via authorized release process, update versions, tracker, ADR and handover. Keep rollback to prior approved artifact; never rewrite history. If not approved, retain proposal only.

## What Cursor should proactively improve
- Reuse and normalize existing scripts; eliminate duplicate skills and conflicting rules.
- Identify graph extraction gaps and unsupported constructs; propose coverage fixtures, not invented edges.
- Find oversized context, redundant QA, cache misses, repeated retries and excessive coupling; propose bounded improvements.
- Detect stale docs, schema drift, invalid dependencies, broken links and unclear ownership.
- Suggest new domain packs and language adapters only after one vertical slice works.
- Propose stronger negative tests and independent review for high-risk changes.

Forbidden: changing policy or tool allowlist to make a test pass, lowering acceptance thresholds after observing results, modifying gold labels, silently changing architecture, auto-executing generated code, adding unapproved providers, or claiming verification without evidence. No recursive self-improvement loop: one proposal per identified issue, bounded budget, human prioritization. Use tracking/improvements.json as proposal queue and link approved work to a task. Improvement is optional until P0 is complete; critical defects are blockers, not feature creep.
