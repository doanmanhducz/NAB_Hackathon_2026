# Scenario 01 · Delta map (view: proposed) — "Export transaction history"

> DRAFT · design-time only, no code exists · static, execution NOT_RUN · release NOT_ASSESSED

**Requirement (public synthetic):** a customer requests an export of one account's transactions for a date range, the job runs asynchronously, and the customer later retrieves the file. Behaviour rules H1–H4 come from `domain-packs/history-export.md` (DEV-B, PR #1; **owner approval pending, not bank policy**).

| Field | Value |
|---|---|
| Revision | `scn01-p1`, parent `boa-f86183a-b0` (baseline pin must match or stop with `STALE_REVISION`) |
| Records | `fixtures/demo-scenario-01/delta-nodes.jsonl` (32 new), `delta-edges.jsonl` (47 new) |
| Paths and symbols | Illustrative. `fn.*` symbols are UNKNOWN until code exists. |
| Nothing changed in baseline | Existing nodes/edges are untouched; the delta only adds. |

## What changes in the map

```mermaid
flowchart LR
  a["act.customer"] -->|e.p01 INVOKES| x1["ep.exp.create<br/>POST /exports (new)"]
  a -->|e.p02 INVOKES| x2["ep.exp.status<br/>GET /exports/{jobId} (new)"]
  a -->|e.p03 INVOKES| x3["ep.exp.download<br/>GET /exports/{jobId}/file (new)"]
  x1 -->|e.p07 HANDLED_BY| f1["fn.exp.create"]
  x3 -->|e.p08 HANDLED_BY| f3["fn.exp.download"]
  f1 -->|e.p09 WRITES| d1[("ds.export_jobs")]
  f1 -->|e.p10 WRITES| d3[("ds.audit_log")]
  p["fn.exp.processor"] -->|e.p11 READS| L[("ds.ledgerdb (existing)")]
  p -->|e.p12 CROSSES| b["bnd.processor"]
  p -->|e.p13 WRITES| d2[("ds.export_files<br/>account numbers + amounts")]
  p -->|e.p14 WRITES| d1
  f3 -->|e.p15 READS| d1
  f3 -->|e.p16 READS| d2
  f3 -->|e.p17 WRITES| d3
  x1 -.->|e.p27 REQUIRES, UNBOUND| j["ctl.jwt_rs256 (existing)"]
  x2 -.->|e.p28 REQUIRES, UNBOUND| j
  x3 -.->|e.p29 REQUIRES, UNBOUND| j
  x1 -.->|e.p30 REQUIRES, UNBOUND| c["ctl.acct_claim (existing)"]
  x3 -.->|e.p31 REQUIRES, UNBOUND| c
  classDef new fill:#e3f2fd,stroke:#1565c0
  classDef gap fill:#ffebee,stroke:#c62828
  classDef old fill:#eeeeee,stroke:#616161
  class x1,x2,x3,f1,f3,p,d1,d2,d3,b new
  class j,c gap
  class L old
```

Key: IDs as in the JSONL. Solid = proposed relationship from the requirement. **Dotted = a required control with no ENFORCES edge yet** (a *control gap*). Blue = new, grey = existing, red outline = existing control that new routes do not yet inherit. `fn.exp.status` has no handler record: who may read job status is an open owner question (see below).

## The three things the delta shows that a diff cannot yet
1. **Control gap, 5 edges.** The two controls that protect today's history read do not apply to the new routes automatically. Nothing in the existing code makes them apply.
2. **A new read path to `ds.ledgerdb`** (e.p11) that does not pass through the 100-row `ctl.history_limit`. The old cap does not cover it.
3. **New sensitive data at rest** (`ds.export_files`) and a new log/audit surface (`ds.audit_log`), both outside any baseline control.

## Open owner decisions (not invented here)
- Who may query job **status** independently of downloading? (domain pack leaves this open)
- Retention of generated files; joint accounts; delegation; retry of failed jobs: all explicitly out of scope in the domain pack.
- Where the feature lives: new service or an extension of an existing one (affects `bnd.processor` and the tool/network surface).

## Stale-pin negative case
If someone proposes against baseline `boa-f86183a-b1` while the accepted pin is `boa-f86183a-b0`, the review stops with `STALE_REVISION` and asks for a refreshed baseline. No edge is promoted, no CTA is issued. This is the same guardrail as EmployeeHub case E (PR #1).
