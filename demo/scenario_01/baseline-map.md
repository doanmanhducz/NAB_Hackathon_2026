# Scenario 01 · Baseline map (view: baseline)

> DRAFT · public source, no customer data · static reading only · execution NOT_RUN · release NOT_ASSESSED

| Field | Value |
|---|---|
| Revision | `boa-f86183a-b0` (parent: none). **A draft projection, not an accepted revision.** No `.atlas/CURRENT.json` or manifest was published by DEV-A. |
| Handoff status | Under `skills/atlas/SKILL.md` this is a `BROWNFIELD_INIT` situation: an existing project with no accepted map. The right next step is a DEV-A read-only inventory and baseline pin before any scoped development. The delta in this demo is shown as conceptual guidance on top of this draft. |
| Source | Bank of Anthos (Google, Apache-2.0), commit `f86183a9952882d77c8ed30f8e48f051ec585c51`, shallow clone read offline |
| Coverage | **Partial.** Read: frontend `/home` path, transaction history, ledger writer, contacts label validation, JWT verification. Not read: balance reader internals, userservice signup, k8s manifests, IaC, load generator. |
| Records | `fixtures/demo-scenario-01/baseline-nodes.jsonl` (25), `baseline-edges.jsonl` (23) |
| Certainty | `extracted` = read at the cited line. `inferred` = reasoned, not traced. Nothing is `verified`. Evidence refs: `MISSING` for every record (no runtime evidence exists). |

## What the map says

```mermaid
flowchart LR
  n1["Customer"] -->|boa:e:b01 INVOKES| n2["GET /home"]
  n2 -->|boa:e:b04 CROSSES| b1["Internet to frontend"]
  n2 -->|boa:e:b03 HANDLED_BY| n3["frontend.home"]
  n3 -->|boa:e:b05 INVOKES| n4["GET /transactions/:accountId"]
  n4 -->|boa:e:b06 CROSSES| b2["Frontend to backend"]
  n4 -->|boa:e:b08 HANDLED_BY| n5["getTransactions"]
  n5 -->|boa:e:b09 READS| n6[("ledger-db transactions")]
  n5 -->|boa:e:b10 IMPLEMENTS| n7["View own history"]
  n7 -->|boa:e:b11 SUBJECT_TO| n8["Own account only"]
  c1["JWT RS256 verify"] -->|boa:e:b12 ENFORCES| n4
  c2["Account claim match"] -->|boa:e:b13 ENFORCES| n4
  c3["History limit 100"] -->|boa:e:b14 ENFORCES| n5
  n9["POST /transactions"] -->|boa:e:b16 WRITES| n6
  n10["POST /contacts/:username"] -->|boa:e:b18 WRITES| n11[("accounts-db")]
  c4["Contact label regex"] -->|boa:e:b19 ENFORCES| n10
  t1["Forged token CWE-347"] -->|boa:e:b21 MITIGATED_BY| c1
  t2["Read other's history CWE-639"] -->|boa:e:b22 MITIGATED_BY| c2
  classDef ctl fill:#e8f5e9,stroke:#2e7d32
  classDef thr fill:#fff3e0,stroke:#ef6c00
  class c1,c2,c3,c4 ctl
  class t1,t2 thr
```

**Key 1 · nodes** (`alias | stable ID | type`)

| Alias | Stable ID | Type |
|---|---|---|
| n1 | `boa:actor:customer` | Actor |
| n2 | `boa:ep:frontend:GET:/home` | Endpoint |
| n3 | `boa:fn:frontend.home` | Function |
| n4 | `boa:ep:transactionhistory:GET:/transactions/:accountId` | Endpoint |
| n5 | `boa:fn:transactionhistory.TransactionHistoryController.getTransactions` | Function |
| n6 | `boa:data:ledger-db.transactions` | DataAsset |
| n7 | `boa:op:view-own-history` | Operation |
| n8 | `boa:inv:own-account-only` | Invariant |
| n9 | `boa:ep:ledgerwriter:POST:/transactions` | Endpoint |
| n10 | `boa:ep:contacts:POST:/contacts/:username` | Endpoint |
| n11 | `boa:data:accounts-db` | DataAsset |
| b1 | `boa:boundary:internet-to-frontend` | Boundary |
| b2 | `boa:boundary:frontend-to-backend` | Boundary |
| c1 | `boa:ctl:jwt-rs256-verify` | Control |
| c2 | `boa:ctl:acct-claim-match` | Control |
| c3 | `boa:ctl:history-limit-100` | Control |
| c4 | `boa:ctl:contact-label-regex` | Control |
| t1 | `boa:tc:forged-token` | ThreatCandidate |
| t2 | `boa:tc:history-bola` | ThreatCandidate |

**Key 2 · edges** (`edge ID | source ID | relation | target ID`, plus certainty)

| Edge ID | Source | Relation | Target | Certainty |
|---|---|---|---|---|
| `boa:e:b01` | `boa:actor:customer` | INVOKES | `boa:ep:frontend:GET:/home` | inferred |
| `boa:e:b03` | `boa:ep:frontend:GET:/home` | HANDLED_BY | `boa:fn:frontend.home` | extracted |
| `boa:e:b04` | `boa:ep:frontend:GET:/home` | CROSSES | `boa:boundary:internet-to-frontend` | inferred |
| `boa:e:b05` | `boa:fn:frontend.home` | INVOKES | `boa:ep:transactionhistory:GET:/transactions/:accountId` | extracted |
| `boa:e:b06` | `boa:ep:transactionhistory:GET:/transactions/:accountId` | CROSSES | `boa:boundary:frontend-to-backend` | extracted |
| `boa:e:b08` | `boa:ep:transactionhistory:GET:/transactions/:accountId` | HANDLED_BY | `boa:fn:transactionhistory.TransactionHistoryController.getTransactions` | extracted |
| `boa:e:b09` | `boa:fn:transactionhistory.TransactionHistoryController.getTransactions` | READS | `boa:data:ledger-db.transactions` | inferred |
| `boa:e:b10` | `boa:fn:transactionhistory.TransactionHistoryController.getTransactions` | IMPLEMENTS | `boa:op:view-own-history` | inferred |
| `boa:e:b11` | `boa:op:view-own-history` | SUBJECT_TO | `boa:inv:own-account-only` | inferred |
| `boa:e:b12` | `boa:ctl:jwt-rs256-verify` | ENFORCES | `boa:ep:transactionhistory:GET:/transactions/:accountId` | extracted |
| `boa:e:b13` | `boa:ctl:acct-claim-match` | ENFORCES | `boa:ep:transactionhistory:GET:/transactions/:accountId` | extracted |
| `boa:e:b14` | `boa:ctl:history-limit-100` | ENFORCES | `boa:fn:transactionhistory.TransactionHistoryController.getTransactions` | extracted |
| `boa:e:b16` | `boa:ep:ledgerwriter:POST:/transactions` | WRITES | `boa:data:ledger-db.transactions` | extracted |
| `boa:e:b18` | `boa:ep:contacts:POST:/contacts/:username` | WRITES | `boa:data:accounts-db` | inferred |
| `boa:e:b19` | `boa:ctl:contact-label-regex` | ENFORCES | `boa:ep:contacts:POST:/contacts/:username` | extracted |
| `boa:e:b21` | `boa:tc:forged-token` | MITIGATED_BY | `boa:ctl:jwt-rs256-verify` | inferred |
| `boa:e:b22` | `boa:tc:history-bola` | MITIGATED_BY | `boa:ctl:acct-claim-match` | inferred |

Provenance for each record is in its JSONL `provenance` field (file:line in the pinned commit). **Exclusions (display only, not coverage):** edges `boa:e:b02`, `b07`, `b15`, `b17`, `b20`, `b23` and the nodes only they touch (service nodes, `userservice` login) are in the JSONL but not drawn. Counts: 25 nodes / 23 edges in the records; 19 nodes / 17 edges drawn.

## Reading it
- The path that matters for the new function is **customer → /home → history endpoint → ledger-db**. Two controls guard it: signature check and "path account must equal token account".
- `boa:ctl:history-limit-100` caps what a normal history read returns (default 100). A read that goes beyond that is a **new** path, not covered by this control.
- The only free text reaching transaction rows is the contact label, limited to alphanumerics and spaces (≤30). This matters for `boa:tc:export-csv-formula`.
- A threat with a mitigation edge is a **hypothesis that a control exists**, not proof it works.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
