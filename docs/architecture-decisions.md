# ATLAS V1.0.0 — Architecture decisions (ADR register)
| ID | Decision | Status / rationale |
|---|---|---|
| ADR01 | ATLAS working name | User selected; trademark pending |
| ADR02 | Offline-first advisory and no agent browsing | User constraint; approved model endpoint separate |
| ADR03 | Restricted execution, approved scripts only | User constraint; host enforcement required |
| ADR04 | File-native, no SQLite or mandatory DB | Conservative baseline based on user constraint |
| ADR05 | JSON/JSONL + Markdown; Python stdlib | Proposed; runtime approval pending |
| ADR06 | Single writer, immutable snapshots, journal | Proposed; recovery tests required |
| ADR07 | Sequential default, optional parallel workers | Proposed; host capability pending |
| ADR08 | Multi-layer graph, intended vs observed | User direction; schema proposed |
| ADR09 | Domain packs + owner-approved invariants | User direction; certification internal only |
| ADR10 | Static evidence first; external runtime gate | User constraint; release policy pending |
| ADR11 | Standalone harness; no commercial scanner integration or benchmark dependency | Accepted by project owner |
| ADR12 | Provider-neutral routing | Proposed; approved models and cost measurements pending |
| ADR13 | 2024–present graph literature | User direction; prior bibliography needs verification |
| ADR14 | One framework and synthetic banking MVP | Proposed; framework not selected |

New ADR: ID, date, context, options, decision, owner, consequences, evidence, supersedes. No silent policy changes.

## Integration and engineering decisions
| ID | Decision | Status / rationale |
|---|---|---|
| ADR15 | Cursor-first, portable core; manual adapter always available | User direction; exact native capabilities pending |
| ADR16 | Small modular monolith with static plugin contracts | Proposed; no dynamic loading or distributed runtime |
| ADR17 | Discovery and explicit capability negotiation | Proposed; unknown coverage must remain visible |
| ADR18 | Incremental analysis and dependency-aware invalidation | Proposed; full rebuild oracle and security parity required |
| ADR19 | Trace IDs, typed errors, targeted recovery | Proposed; redact logs and test replay |
| ADR20 | Storage port, file adapter only in baseline | Proposed; future database adapter requires separate approval |
| ADR21 | Controlled self-uplift, no autonomous policy mutation | Proposed; independent approval and regression evidence |
| ADR22 | Machine-readable implementation tracker with evidence gates | Proposed; no fabricated completion |
| ADR23 | No direct production database access | Conservative interpretation; separate approval required |
