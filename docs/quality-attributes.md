# Quality attributes and acceptance
All numeric targets are proposed engineering goals; establish baseline and owner-approved thresholds before evaluation. No security tradeoff for performance.

| Attribute | Proposed target | Measurement |
|---|---|---|
| Security and functional quality | Non-inferior independent pass rate; aim higher | Held-out authorized oracle; threshold preregistered |
| Input tokens | 30–50% reduction vs matched baseline | Actual telemetry; cold/warm separately |
| LLM calls | 20–40% reduction | Count retries and failures |
| Cost per secure task | 20–40% reduction | All costs / independently passing tasks |
| Unrelated edits | 50% reduction | Gold scope and diff |
| Incremental latency | Faster than full rebuild with equivalent required evidence | p50/p95, graph size, memory |
| Recovery | All committed fixture transitions recover | Crash/replay tests |
| Unauthorized execution / mandatory gate bypass | Zero in authorized negative test suite | Host evidence; not universal guarantee |
| Adaptability | Second fake or real adapter without core edits | Contract tests and diff |
| Debuggability | Every failed fixture has trace and actionable reason | Trace audit |
| Maintainability | Versioned contracts, bounded modules, rollback | Independent review |

Record actual values, sample size, variance, failures and unavailable metrics. If external oracle unavailable, report static-only quality and do not calculate secure-task pass or cost as if runtime verified. A performance improvement that reduces required coverage fails acceptance. No hardcoded model price or vendor superiority claim.
