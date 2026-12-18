# Scenario 01 · Baseline map (view: baseline)

> DRAFT · public source, no customer data · static reading only, execution NOT_RUN · release NOT_ASSESSED

| Field | Value |
|---|---|
| Revision | `boa-f86183a-b0` (parent: none) |
| Source | Bank of Anthos (Google, Apache-2.0), commit `f86183a9952882d77c8ed30f8e48f051ec585c51`, shallow clone read offline |
| Coverage | **Partial.** Read: frontend `/home` path, transaction history, ledger writer, contacts label validation, JWT verification. Not read: balance reader internals, userservice signup, k8s manifests, IaC, load generator. |
| Records | `fixtures/demo-scenario-01/baseline-nodes.jsonl` (25), `baseline-edges.jsonl` (23) |
| Certainty | `extracted` = read at the cited line. `inferred` = reasoned from code, not traced. Nothing is `verified`. |

## What the map says

```mermaid
flowchart LR
  n1["act.customer"] -->|e.b01 INVOKES| n2["ep.fe.home<br/>GET /home"]
  n2 -->|e.b04 CROSSES| nB1["bnd.internet"]
  n2 -->|e.b03 HANDLED_BY| n3["fn.fe.home"]
  n3 -->|e.b05 INVOKES| n4["ep.hist.get<br/>GET /transactions/{accountId}"]
  n4 -->|e.b06 CROSSES| nB2["bnd.cluster"]
  n4 -->|e.b08 HANDLED_BY| n5["fn.hist.get"]
  n5 -->|e.b09 READS| n6[("ds.ledgerdb")]
  n5 -->|e.b10 IMPLEMENTS| n7["op.view_history"]
  n7 -->|e.b11 SUBJECT_TO| n8["inv.own_account"]
  c1["ctl.jwt_rs256"] -->|e.b12 ENFORCES| n4
  c2["ctl.acct_claim"] -->|e.b13 ENFORCES| n4
  c3["ctl.history_limit<br/>default 100"] -->|e.b14 ENFORCES| n5
  n9["ep.lw.post<br/>POST /transactions"] -->|e.b16 WRITES| n6
  n10["ep.ct.post<br/>POST /contacts/&lt;username&gt;"] -->|e.b18 WRITES| n11[("ds.accountsdb")]
  c4["ctl.label_regex"] -->|e.b19 ENFORCES| n10
  t1["tc.b1 forged token<br/>CWE-347"] -->|e.b21 MITIGATED_BY| c1
  t2["tc.b2 read other's history<br/>CWE-639"] -->|e.b22 MITIGATED_BY| c2
  classDef ctl fill:#e8f5e9,stroke:#2e7d32
  classDef thr fill:#fff3e0,stroke:#ef6c00
  class c1,c2,c3,c4 ctl
  class t1,t2 thr
```

Key: each box label starts with the stable record ID; edge labels give the edge ID and relation. `ep.us.login`, `svc.*` and `ep.lw.post`'s caller are in the JSONL but omitted here for size; omission is display-only, not coverage.

## Reading it
- The one path that matters for the new function is **customer → /home → history endpoint → ledger-db**. Two controls guard it: signature check (`ctl.jwt_rs256`) and "path account must equal token account" (`ctl.acct_claim`).
- `ctl.history_limit` caps what a normal history read returns (100 by default). Anything that reads more than that is a **new** path, not covered by this control.
- Free text reaching transaction rows is only the contact label, constrained to alphanumerics and spaces (≤30). This matters for CSV injection (`tc.p8` in the delta).
- Two threat candidates already have a mitigation edge. A candidate with a mitigation edge is a **hypothesis that a control exists**, not proof it works; evidence is still `NOT_RUN`.
