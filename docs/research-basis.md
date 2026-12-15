# Research verification notice
The bibliography below was inherited from earlier design notes. Graph research window 2024–2026. This pass is architectural/document QA, not a new literature search: titles, dates, DOI links, publication status and numerical claims have not been independently reverified. Treat entries as candidate reading list, not validated SOTA or proof of novelty. Before making external claims, verify publisher metadata and full text; remove any unverified entry. Dynamic-testing methods inform external authorized verification only, not ATLAS runtime. Historical CVE data is not subject to the paper date cutoff.

# ATLAS V1.0.0 — Research basis and open questions

Date: 2026-12-15. Research inclusion window: 2024-01-01 through 2026-12-15. This is a targeted, abstract-led survey, not a systematic review or an exhaustive SOTA ranking. Reported results are not independently reproduced. Living technical documentation is separated from dated research. Older foundational papers are excluded from the core evidence table.

## 1. Recent graph and vulnerability research

| Research | Method / contribution | ATLAS adaptation | Limitation |
|---|---|---|---|
| [LLMxCPG, USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/lekssays) | CPG traversal and focused code slicing for LLM vulnerability detection | Tool-backed graph extraction and task-specific context | Code detection, not business workflow or orchestration |
| [VulEval, 2024 preprint](https://arxiv.org/abs/2404.15596) | Call graph dependency retrieval and repository-level evaluation | Benchmark interprocedural graph retrieval | C/C++ corpus; not banking-specific |
| [JITVul, ACL 2025](https://aclanthology.org/2025.acl-long.1490/) | Paired vulnerable/fixed commits and agent reasoning | Regression and agent evaluation | Agents remain inconsistent |
| [GraphFVD, Computers & Security 2025](https://doi.org/10.1016/j.cose.2025.104350) | Property graph for fine-grained vulnerability detection | Compare graph representation granularity | Not a development harness |
| [RLV, JSS 2026](https://doi.org/10.1016/j.jss.2025.112756) | Repository context retrieval and refinement | Worker context selection | Function-level detection focus |
| [Tracing Vulnerabilities in Maven, MSR 2025](https://doi.org/10.1109/MSR66628.2025.00064) | CVE lifecycle and package dependency graph | Versioned dependency graph and advisory monitoring | Ecosystem-level results do not establish runtime reachability |
| [Impact assessment of third-party library vulnerabilities through vulnerability reachability analysis, Computers & Security 2025](https://doi.org/10.1016/j.cose.2025.104546) | Reachability with attention to path constraints | Distinguish affected versions from reachable vulnerable code | Reachability does not establish exploitability |
| [RESTlogic, 2024](https://doi.org/10.32604/cmc.2023.047051) | API resource lifecycle and logic testing | API workflow and state model | Evaluated in cloud REST services, not banking |
| [LLM-SID, Journal of Engineering and Applied Science 2026](https://doi.org/10.1186/s44147-026-01100-9) | Semantic CPG, state transitions, domain-specific multi-agent logic analysis | Business workflow graph and invariant verification | Power-system domain; transfer to banking unproven |
| [APIGFUZZ, IEEE MAPR 2026](https://doi.org/10.1109/MAPR72750.2026.11685825) | Operation-level parameter-flow graph and stateful API testing | API dependency representation and independent test oracles | Black-box testing, not development planning |
| [LLM-Enhanced Evolutionary Dependency Graphs, Mathematics 2026](https://doi.org/10.3390/math14142593) | Structural-semantic dependency evolution graph | Investigate backports and cross-version CVE mapping | Requires independent validation on target ecosystem |
| [ThreatWeaver, Computers & Security 2026](https://www.sciencedirect.com/science/article/pii/S0167404826001586) | Incremental logical attack graph based on changing evidence | Graph delta and local recomputation | Enterprise network/SOC setting, not source-code workflow |

### 1.1 Priority reading and design implications

1. LLMxCPG: use static-analysis-backed slices instead of feeding entire repositories to workers. The paper reports 67.84–90.93% reduction in code size, not a measured ATLAS token saving.
2. LLM-SID and RESTlogic: represent business operations, approved invariants and state transitions explicitly; validate domain mappings with owners. LLM-SID overlaps materially with the proposed business graph and multi-agent approach, so those alone cannot establish novelty.
3. APIGFUZZ: represent API producer/consumer relations and use independent stateful test oracles in authorized test environments.
4. Maven and reachability studies: preserve package identity, resolved version, release, vulnerable symbol where available, and reachability status. Unknown is not safe.
5. ThreatWeaver: investigate incremental recomputation and evidence invalidation; do not transfer its network benchmark results to ATLAS.
6. VulEval and JITVul: evaluate graph retrieval and detection on independent benchmarks, plus separate synthetic banking fixtures.

### 1.2 Graph architecture decision (proposed)

Keep the existing multi-layer property graph architecture. Separate observed code facts, proposed design, business-owner-approved invariants and inferred risk candidates. Use typed, versioned edges with provenance and confidence. Maintain code slices in analyzer backends and link relevant symbols to the application graph. Represent API workflow/state, dependency versions and release evidence as separate linked layers. Chain-risk candidates require evidence and authorized validation; graph connectivity alone is insufficient. The planner consumes impacted subgraphs and produces task DAGs, rule assignments and verification obligations. Evaluate this integration rather than claiming graph-based vulnerability detection itself is novel.

### 1.3 Living implementation references (not dated research)

- [Joern CPG documentation](https://docs.joern.io/code-property-graph/): graph extraction/query backend; measure language coverage.
- [CodeQL path queries](https://codeql.github.com/docs/writing-codeql-queries/creating-path-queries/): import data-flow evidence subject to license and coverage.

## 2. Business logic and dependency standards
- [OWASP Business Logic Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Business_Logic_Security_Cheat_Sheet.md): use explicit workflow state, invariants, authorization, concurrency and idempotency checks. Adapt to domain pack and independent tests.
- [OWASP WSTG Business Logic](https://owasp.github.io/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/10-Business_Logic/00-Introduction_to_Business_Logic): application-specific context is important. Generic scanners alone are insufficient.
- [OWASP Business Logic Abuse Top 10](https://owasp.github.io/www-project-top-10-for-business-logic-abuse/): state/transition and memory-based modeling. Supports business workflow graph rationale; not evidence ATLAS is novel.
- [OSV schema](https://ossf.github.io/osv-schema/): living technical specification for affected versions and interoperability; not counted as a research paper.
- [OpenVEX specification](https://github.com/openvex/spec/blob/main/OPENVEX-SPEC.md): product-specific vulnerability status and evidence. Use as export model, not automatic waiver.

## 3. Research-inspired hypotheses
Commercial security products informed design exploration only; no product integration or comparative product claim is in scope.

| Proposed differentiator | Testable question |
|---|---|
| Design-first security planning | Does graph-informed planning reduce new vulnerabilities before first independent evaluation? |
| Business profile and cross-component reasoning | Does it improve detection of invariant violations across authorized repos compared with matched Cursor baseline? |
| Legacy change budget | Does it reduce unrelated changes without losing functionality/security? |
| Evidence invalidation | Can it reduce redundant QA calls while maintaining independent pass rate? |
| Finding-to-rule feedback | Does approved rule reuse reduce recurrence on held-out tickets? |

## 4. Research gaps and follow-up
Graph extraction, attack graphs, contextual vulnerability prioritization and agentic review already exist. Proposed contribution is their integration into development orchestration with intended/observed graph reconciliation, business invariants and evidence-driven task scheduling. Novelty is not established. Next review: graph-based threat modeling, API workflow security, commercial cross-application AppSec, incremental graph analysis, model-based testing and business process mining. Record search strings, dates, inclusion criteria and full-text assessment before research publication. No numerical performance claims for ATLAS yet.
