# Performance design
## Hot path
Inventory/hash -> graph delta -> reverse impact closure -> context compile -> validated plan -> scoped execution -> targeted verification -> commit. First onboarding may be expensive; measure cold and warm paths separately. Never skip mandatory global checks. Use deterministic tools for inventory, matching, graph traversal, schema and DAG validation.

## Cache and invalidation
Cache keys include source content digest, extractor/tool version, schema, config, dependency/advisory snapshot, policy/domain revision, scope and coverage. Separate immutable observations from derived indexes. Cache only approved, non-secret artifacts under retention policy. On changed file, invalidate dependent edges, callers, controls and business invariants; on global config, parser changes, uncertain dynamic dispatch or incomplete coverage widen to full rebuild. Advisory updates invalidate affected packages/releases without source changes. Evidence reuse requires exact relevant fingerprints and valid coverage; no stale evidence promotion. Compare incremental output to full rebuild oracle; any unexplained mismatch disables incremental path for that scope.

## Resource controls
Bound graph depth, nodes, memory, tool output, execution time, context tokens, retries and total task budget. Return partial/unknown with omitted scope; critical omissions block. Shard indexes by namespace/package, load on demand, compact only with approved retention. Use content-addressed immutable shards and atomic manifest publication if snapshot copying becomes bottleneck; defer until profiling. Single writer remains. No unbounded event replay or full-repository prompt.

## Context and scheduling
Always include mandatory policy and contract; rank relevant graph/source/evidence; lazy-load skills; record selection and omissions. Use single-model baseline before routing. Parallelize only independent contracts with proven isolation; measure scheduling overhead and conflict rate. Track cold/warm latency, p50/p95, peak memory, graph size, cache hit/miss, invalidation breadth, token and tool calls, cost per independently passing task. Profile before optimizing. Targets in quality-attributes.md are hypotheses, not measured results.
