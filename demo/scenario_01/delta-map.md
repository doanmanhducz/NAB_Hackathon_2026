# Scenario 01 · Delta map (view: proposed) — "Export transaction history"

> DRAFT · design-time only, no code exists · static · execution NOT_RUN · release NOT_ASSESSED

**Requirement (public synthetic):** a customer requests an export of one account's transactions for a date range, the job runs asynchronously, and the customer later retrieves the file. Behaviour rules H1–H4 come from `domain-packs/history-export.md` (DEV-B, PR #1; **owner approval pending, not bank policy**).

| Field | Value |
|---|---|
| Revision | `scn01-p1`, parent `boa-f86183a-b0` (a draft projection; see baseline map). A mismatching parent pin stops with `STALE_REVISION`. |
| Records | `fixtures/demo-scenario-01/delta-nodes.jsonl` (33 new), `delta-edges.jsonl` (48 new) |
| Paths and symbols | Illustrative. `fn.*` symbols are UNKNOWN until code exists. |
| Baseline untouched | The delta only adds. It is an unpublished proposal, not an observed revision. |
| Certainty | `declared` (from requirement and domain pack) or `inferred`. Evidence refs: `MISSING`. |

## What changes in the map

```mermaid
flowchart LR
  a["Customer (existing)"] -->|boa:e:p01 INVOKES| x1["POST /exports (new)"]
  a -->|boa:e:p02 INVOKES| x2["GET /exports/:jobId (new)"]
  a -->|boa:e:p03 INVOKES| x3["GET /exports/:jobId/file (new)"]
  x1 -->|boa:e:p07 HANDLED_BY| f1["export.create"]
  x2 -.->|boa:e:p48 HANDLED_BY, handler UNKNOWN| f2["export.status"]
  x3 -->|boa:e:p08 HANDLED_BY| f3["export.download"]
  f1 -->|boa:e:p09 WRITES| d1[("export jobs")]
  f1 -->|boa:e:p10 WRITES| d3[("export audit log")]
  p["export.processor"] -->|boa:e:p11 READS| L[("ledger-db transactions (existing)")]
  p -->|boa:e:p12 CROSSES| b["Processor to ledger-db"]
  p -->|boa:e:p13 WRITES| d2[("export files: account numbers + amounts")]
  p -->|boa:e:p14 WRITES| d1
  f3 -->|boa:e:p15 READS| d1
  f3 -->|boa:e:p16 READS| d2
  f3 -->|boa:e:p17 WRITES| d3
  x1 -.->|boa:e:p27 REQUIRES, unbound| j["JWT RS256 verify (existing)"]
  x2 -.->|boa:e:p28 REQUIRES, unbound| j
  x3 -.->|boa:e:p29 REQUIRES, unbound| j
  x1 -.->|boa:e:p30 REQUIRES, unbound| c["Account claim match (existing)"]
  x3 -.->|boa:e:p31 REQUIRES, unbound| c
  classDef new fill:#e3f2fd,stroke:#1565c0
  classDef gap fill:#ffebee,stroke:#c62828
  classDef old fill:#eeeeee,stroke:#616161
  class x1,x2,x3,f1,f2,f3,p,d1,d2,d3,b new
  class j,c gap
  class a,L old
```

Solid = proposed relationship from the requirement. **Dotted `REQUIRES, unbound` = a required control with no ENFORCES edge yet** (a control gap). Blue = new, grey = existing, red outline = existing control that the new routes do not yet inherit.

**Key 1 · nodes** (`alias | stable ID | type`)

| Alias | Stable ID | Type |
|---|---|---|
| a | `boa:actor:customer` (baseline) | Actor |
| x1 | `boa:ep:export:POST:/exports` | Endpoint |
| x2 | `boa:ep:export:GET:/exports/:jobId` | Endpoint |
| x3 | `boa:ep:export:GET:/exports/:jobId/file` | Endpoint |
| f1 | `boa:fn:export.create` | Function |
| f2 | `boa:fn:export.status` (handler UNKNOWN) | Function |
| f3 | `boa:fn:export.download` | Function |
| p | `boa:fn:export.processor` | Function |
| d1 | `boa:data:export-jobs` | DataAsset |
| d2 | `boa:data:export-files` | DataAsset |
| d3 | `boa:data:export-audit-log` | DataAsset |
| L | `boa:data:ledger-db.transactions` (baseline) | DataAsset |
| b | `boa:boundary:processor-to-ledger-db` | Boundary |
| j | `boa:ctl:jwt-rs256-verify` (baseline) | Control |
| c | `boa:ctl:acct-claim-match` (baseline) | Control |

**Key 2 · edges** (`edge ID | source ID | relation | target ID`, plus certainty)

| Edge ID | Source | Relation | Target | Certainty |
|---|---|---|---|---|
| `boa:e:p01` | `boa:actor:customer` | INVOKES | `boa:ep:export:POST:/exports` | declared |
| `boa:e:p02` | `boa:actor:customer` | INVOKES | `boa:ep:export:GET:/exports/:jobId` | declared |
| `boa:e:p03` | `boa:actor:customer` | INVOKES | `boa:ep:export:GET:/exports/:jobId/file` | declared |
| `boa:e:p07` | `boa:ep:export:POST:/exports` | HANDLED_BY | `boa:fn:export.create` | declared |
| `boa:e:p08` | `boa:ep:export:GET:/exports/:jobId/file` | HANDLED_BY | `boa:fn:export.download` | declared |
| `boa:e:p09` | `boa:fn:export.create` | WRITES | `boa:data:export-jobs` | declared |
| `boa:e:p10` | `boa:fn:export.create` | WRITES | `boa:data:export-audit-log` | declared |
| `boa:e:p11` | `boa:fn:export.processor` | READS | `boa:data:ledger-db.transactions` | declared |
| `boa:e:p12` | `boa:fn:export.processor` | CROSSES | `boa:boundary:processor-to-ledger-db` | inferred |
| `boa:e:p13` | `boa:fn:export.processor` | WRITES | `boa:data:export-files` | declared |
| `boa:e:p14` | `boa:fn:export.processor` | WRITES | `boa:data:export-jobs` | declared |
| `boa:e:p15` | `boa:fn:export.download` | READS | `boa:data:export-jobs` | declared |
| `boa:e:p16` | `boa:fn:export.download` | READS | `boa:data:export-files` | declared |
| `boa:e:p17` | `boa:fn:export.download` | WRITES | `boa:data:export-audit-log` | declared |
| `boa:e:p27` | `boa:ep:export:POST:/exports` | REQUIRES | `boa:ctl:jwt-rs256-verify` | declared |
| `boa:e:p28` | `boa:ep:export:GET:/exports/:jobId` | REQUIRES | `boa:ctl:jwt-rs256-verify` | declared |
| `boa:e:p29` | `boa:ep:export:GET:/exports/:jobId/file` | REQUIRES | `boa:ctl:jwt-rs256-verify` | declared |
| `boa:e:p30` | `boa:ep:export:POST:/exports` | REQUIRES | `boa:ctl:acct-claim-match` | declared |
| `boa:e:p31` | `boa:ep:export:GET:/exports/:jobId/file` | REQUIRES | `boa:ctl:acct-claim-match` | declared |
| `boa:e:p48` | `boa:ep:export:GET:/exports/:jobId` | HANDLED_BY | `boa:fn:export.status` | declared |

**Exclusions (display only):** invariant, operation, proposed-control and threat-candidate nodes and their edges (`boa:e:p18`–`p26`, `p32`–`p47`) are in the JSONL but not drawn; they are shown in [threats-and-cta.md](threats-and-cta.md). Drawn: 15 nodes / 20 edges.

## What the delta shows that a diff cannot yet
1. **Control gap, 5 edges.** The two controls that protect today's history read are not bound to the new routes. Nothing in the existing code makes them apply.
2. **A new read path to `boa:data:ledger-db.transactions`** (`boa:e:p11`) that does not pass through `boa:ctl:history-limit-100`.
3. **New sensitive data at rest** (`boa:data:export-files`) and a new audit/log surface (`boa:data:export-audit-log`), outside any baseline control.

## Open owner decisions (not invented here)
- Who may read job **status** independently of download? The domain pack leaves this open, so `boa:fn:export.status` has an UNKNOWN handler and no access rule is proposed.
- Retention of generated files, joint accounts, delegation and retry of failed jobs: explicitly out of scope in the domain pack.
- Whether the feature lives in a new service or an existing one: affects `boa:boundary:processor-to-ledger-db`.

## Stale-pin negative case
If a proposal names baseline `boa-f86183a-b1` while the pin is `boa-f86183a-b0`, the review stops with `STALE_REVISION` and requests refreshed inputs only. No edge is promoted and no action is issued. Same guardrail as EmployeeHub case E (PR #1).

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
