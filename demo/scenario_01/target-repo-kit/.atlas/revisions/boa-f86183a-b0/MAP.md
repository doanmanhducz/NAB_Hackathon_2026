# ATLAS map · revision `boa-f86183a-b0`

> Generated from `graph/*.jsonl` by `atlas_map.py`. Do not edit. Canonical data is the JSONL.
> source `f86183a9952882d77c8ed30f8e48f051ec585c51` · view `baseline` · parent `None` · status `demo baseline: draft projection treated as accepted for the demo; no DEV-A publication (D07 open)` · 25 nodes, 23 edges

```mermaid
flowchart LR
  n1["Actor: Authenticated bank customer"]
  n2["Boundary: Browser to frontend"]
  n3["Boundary: Frontend to backend services"]
  n4["Service: frontend"]
  n5["Endpoint: /home"]
  n6["Function: frontend.home"]
  n7["Service: userservice"]
  n8["Endpoint: /login"]
  n9["Service: transactionhistory"]
  n10["Endpoint: /transactions/ accountId"]
  n11["Function: transactionhistory.TransactionHistoryControlle…"]
  n12["Service: ledgerwriter"]
  n13["Endpoint: /transactions"]
  n14["Service: contacts"]
  n15["Endpoint: /contacts/ username"]
  n16["DataAsset: ledger-db transactions"]
  n17["DataAsset: accounts-db users and contacts"]
  n18["Operation: View own transaction history"]
  n19["Invariant: A user may read only the account named in thei…"]
  n20["Control: JWT signature verified with RS256 public key"]
  n21["Control: Path accountId must equal token acct claim"]
  n22["Control: History capped at HISTORY_LIMIT, default 100"]
  n23["Control: Contact label must match ^ 0-9a-zA-Z 0-9a-zA-Z…"]
  n24["ThreatCandidate: Forged or altered token"]
  n25["ThreatCandidate: Read another customer's history by changing ac…"]
  n1 -->|b01 INVOKES| n5
  n4 -->|b02 EXPOSES| n5
  n5 -->|b03 HANDLED_BY| n6
  n5 -->|b04 CROSSES| n2
  n6 -->|b05 INVOKES| n10
  n10 -->|b06 CROSSES| n3
  n9 -->|b07 EXPOSES| n10
  n10 -->|b08 HANDLED_BY| n11
  n11 -->|b09 READS| n16
  n11 -->|b10 IMPLEMENTS| n18
  n18 -->|b11 SUBJECT_TO| n19
  n20 -->|b12 ENFORCES| n10
  n21 -->|b13 ENFORCES| n10
  n22 -->|b14 ENFORCES| n11
  n12 -->|b15 EXPOSES| n13
  n13 -->|b16 WRITES| n16
  n14 -->|b17 EXPOSES| n15
  n15 -->|b18 WRITES| n17
  n23 -->|b19 ENFORCES| n15
  n7 -->|b20 EXPOSES| n8
  n24 -->|b21 MITIGATED_BY| n20
  n25 -->|b22 MITIGATED_BY| n21
  n25 -->|b23 VIOLATES| n19
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 new
  class n2 new
  class n3 new
  class n4 new
  class n5 new
  class n6 new
  class n7 new
  class n8 new
  class n9 new
  class n10 new
  class n11 new
  class n12 new
  class n13 new
  class n14 new
  class n15 new
  class n16 new
  class n17 new
  class n18 new
  class n19 new
  class n20 new
  class n21 new
  class n22 new
  class n23 new
  class n24 threat
  class n25 threat
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:actor:customer | Actor | declared | declared: app purpose`
- `n2 | boa:boundary:internet-to-frontend | Boundary | inferred | inferred: frontend is the only user-facing service`
- `n3 | boa:boundary:frontend-to-backend | Boundary | extracted | boa@f86183a:src/frontend/frontend.py:790-799 (service URIs)`
- `n4 | boa:svc:frontend | Service | extracted | boa@f86183a:src/frontend/frontend.py`
- `n5 | boa:ep:frontend:GET:/home | Endpoint | extracted | boa@f86183a:src/frontend/frontend.py:99`
- `n6 | boa:fn:frontend.home | Function | extracted | boa@f86183a:src/frontend/frontend.py:100`
- `n7 | boa:svc:userservice | Service | extracted | boa@f86183a:src/accounts/userservice/userservice.py`
- `n8 | boa:ep:userservice:POST:/login | Endpoint | extracted | boa@f86183a:src/accounts/userservice/userservice.py:230`
- `n9 | boa:svc:transactionhistory | Service | extracted | boa@f86183a:src/ledger/transactionhistory/`
- `n10 | boa:ep:transactionhistory:GET:/transactions/:accountId | Endpoint | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n11 | boa:fn:transactionhistory.TransactionHistoryController.getTransactions | Function | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:167`
- `n12 | boa:svc:ledgerwriter | Service | extracted | boa@f86183a:src/ledger/ledgerwriter/`
- `n13 | boa:ep:ledgerwriter:POST:/transactions | Endpoint | extracted | boa@f86183a:src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n14 | boa:svc:contacts | Service | extracted | boa@f86183a:src/accounts/contacts/contacts.py`
- `n15 | boa:ep:contacts:POST:/contacts/:username | Endpoint | extracted | boa@f86183a:src/accounts/contacts/contacts.py:93`
- `n16 | boa:data:ledger-db.transactions | DataAsset | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/Transaction.java:37-59`
- `n17 | boa:data:accounts-db | DataAsset | inferred | boa@f86183a:src/accounts/contacts/db.py`
- `n18 | boa:op:view-own-history | Operation | inferred | inferred from endpoint javadoc`
- `n19 | boa:inv:own-account-only | Invariant | inferred | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:157 (javadoc)`
- `n20 | boa:ctl:jwt-rs256-verify | Control | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/JWTVerifierGenerator.java:60`
- `n21 | boa:ctl:acct-claim-match | Control | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175-182`
- `n22 | boa:ctl:history-limit-100 | Control | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionCache.java:62,69`
- `n23 | boa:ctl:contact-label-regex | Control | extracted | boa@f86183a:src/accounts/contacts/contacts.py:170`
- `n24 | boa:tc:forged-token | ThreatCandidate | inferred | inferred from JWT use`
- `n25 | boa:tc:history-bola | ThreatCandidate | inferred | inferred from path parameter`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:b01 | boa:actor:customer | INVOKES | boa:ep:frontend:GET:/home | inferred | MISSING`
- `boa:e:b02 | boa:svc:frontend | EXPOSES | boa:ep:frontend:GET:/home | extracted | MISSING`
- `boa:e:b03 | boa:ep:frontend:GET:/home | HANDLED_BY | boa:fn:frontend.home | extracted | MISSING`
- `boa:e:b04 | boa:ep:frontend:GET:/home | CROSSES | boa:boundary:internet-to-frontend | inferred | MISSING`
- `boa:e:b05 | boa:fn:frontend.home | INVOKES | boa:ep:transactionhistory:GET:/transactions/:accountId | extracted | MISSING`
- `boa:e:b06 | boa:ep:transactionhistory:GET:/transactions/:accountId | CROSSES | boa:boundary:frontend-to-backend | extracted | MISSING`
- `boa:e:b07 | boa:svc:transactionhistory | EXPOSES | boa:ep:transactionhistory:GET:/transactions/:accountId | extracted | MISSING`
- `boa:e:b08 | boa:ep:transactionhistory:GET:/transactions/:accountId | HANDLED_BY | boa:fn:transactionhistory.TransactionHistoryController.getTransactions | extracted | MISSING`
- `boa:e:b09 | boa:fn:transactionhistory.TransactionHistoryController.getTransactions | READS | boa:data:ledger-db.transactions | inferred | MISSING`
- `boa:e:b10 | boa:fn:transactionhistory.TransactionHistoryController.getTransactions | IMPLEMENTS | boa:op:view-own-history | inferred | MISSING`
- `boa:e:b11 | boa:op:view-own-history | SUBJECT_TO | boa:inv:own-account-only | inferred | MISSING`
- `boa:e:b12 | boa:ctl:jwt-rs256-verify | ENFORCES | boa:ep:transactionhistory:GET:/transactions/:accountId | extracted | MISSING`
- `boa:e:b13 | boa:ctl:acct-claim-match | ENFORCES | boa:ep:transactionhistory:GET:/transactions/:accountId | extracted | MISSING`
- `boa:e:b14 | boa:ctl:history-limit-100 | ENFORCES | boa:fn:transactionhistory.TransactionHistoryController.getTransactions | extracted | MISSING`
- `boa:e:b15 | boa:svc:ledgerwriter | EXPOSES | boa:ep:ledgerwriter:POST:/transactions | extracted | MISSING`
- `boa:e:b16 | boa:ep:ledgerwriter:POST:/transactions | WRITES | boa:data:ledger-db.transactions | extracted | MISSING`
- `boa:e:b17 | boa:svc:contacts | EXPOSES | boa:ep:contacts:POST:/contacts/:username | extracted | MISSING`
- `boa:e:b18 | boa:ep:contacts:POST:/contacts/:username | WRITES | boa:data:accounts-db | inferred | MISSING`
- `boa:e:b19 | boa:ctl:contact-label-regex | ENFORCES | boa:ep:contacts:POST:/contacts/:username | extracted | MISSING`
- `boa:e:b20 | boa:svc:userservice | EXPOSES | boa:ep:userservice:POST:/login | extracted | MISSING`
- `boa:e:b21 | boa:tc:forged-token | MITIGATED_BY | boa:ctl:jwt-rs256-verify | inferred | MISSING`
- `boa:e:b22 | boa:tc:history-bola | MITIGATED_BY | boa:ctl:acct-claim-match | inferred | MISSING`
- `boa:e:b23 | boa:tc:history-bola | VIOLATES | boa:inv:own-account-only | inferred | MISSING`

Coverage: partial: history read path, contacts label validation, ledger write path. Other services not mapped.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
