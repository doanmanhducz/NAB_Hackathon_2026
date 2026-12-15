# ATLAS V1.0.0 — Architecture QA
Review scope: earlier design drafts, owner constraints and baseline design consistency. No implementation or target environment tested. Prior research and model figures not independently verified. Findings below are design corrections, not runtime evidence.

| ID | Severity | Issue in prior design | Baseline resolution | Status |
|---|---|---|---|---|
| Q01 | Critical | SQLite required by graph/storage | File-native snapshots and indexes | Design resolved |
| Q02 | Critical | Network advisory fetch / autonomous scans | Approved offline imports only | Design resolved |
| Q03 | Critical | Tests/CI/Docker assumed executable by agent | External authorized verification; no release claim | Design resolved |
| Q04 | Critical | Markdown/hook treated as boundary | Host enforcement; manual no-execution fallback | Environment gate open |
| Q05 | High | Parallel writers and multi-file inconsistency | Single writer, atomic manifest, recovery | Implementation pending |
| Q06 | High | Git/worktree/subagents assumed | Sequential/manual default, optional capabilities | Design resolved |
| Q07 | High | CVE match conflated with risk | Version/applicability/reachability separated | Implementation pending |
| Q08 | High | Inferred graph edges and chain certainty | Provenance, coverage, unknowns, independent evidence | Implementation pending |
| Q09 | High | QA reduction could skip mandatory checks | Evidence invalidation; external gate preserved | Design resolved |
| Q10 | High | Tool scripts can bypass policy | Pinned registry, host ACL, no generated execution | Environment gate open |
| Q11 | High | Offline confused with model air gap | Approved inference endpoint separate | Environment gate open |
| Q12 | Medium | YAML parser despite zero dependencies | JSON machine config; Markdown/YAML examples only | Design resolved |
| Q13 | Medium | Commercial capability or novelty overstated | Independent baseline benchmark; fixture labeled | Evidence pending |
| Q14 | Medium | Model price/performance hardcoded | Provider-neutral, measured billing | Evidence pending |
| Q15 | Medium | Research cutoff confused with CVE age | 2024+ papers; all relevant historical CVEs | Design resolved |
| Q16 | Medium | Novelty and seven-day feasibility assumed | Hypotheses, scope gates, provisional plan | Evidence pending |
| Q17 | Medium | No handover/state | HANDOVER and SESSION-STATE | Design resolved |

Remaining blockers: D01–D08, actual scripts and banking stack, host enforcement, approved model and data handling, business oracle, research verification and trademark. No production release or security certification. Design QA verdict: suitable as conditional implementation blueprint; not validated runtime architecture. Package checks are recorded separately in PACKAGE-CHECKS.md.

## Cursor integration and maintainability review
| ID | Issue | Resolution | Status |
|---|---|---|---|
| Q18 | Cursor native features assumed | Capability matrix and manual fallback | Environment pending |
| Q19 | Core could grow into runtime/IDE | Minimal ports and static registry | Design addressed |
| Q20 | Incremental cache could miss dependencies | Full rebuild oracle and conservative invalidation | Test pending |
| Q21 | Adapter discovery could execute code | Read-only profiling and approved registry | Test pending |
| Q22 | Debug logs could leak source | Redacted trace and retention | Test pending |
| Q23 | Self-uplift could bypass policy | Proposal queue, independent approval and rollback | Design addressed |
| Q24 | Task completion ambiguous | Machine tracker, gates and evidence requirements | Design addressed |
| Q25 | Database wording ambiguous | File-native baseline; optional adapter separate; no live DB access | User/environment confirmation pending |
| Q26 | Performance targets mistaken for results | Explicit hypotheses and matched benchmark | Evidence pending |

Document QA only; no runtime, Cursor feature, research, model or benchmark validation. All implementation tasks remain TODO. See the [T00 readiness draft](readiness-t00.md) and [package checks](../PACKAGE-CHECKS.md).
