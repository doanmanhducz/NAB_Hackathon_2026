# ATLAS map · revision `boa-f86183a-c0`

> Generated from `graph/*.jsonl` by `atlas_map.py`. Do not edit. Canonical data is the JSONL.
> source `f86183a9952882d77c8ed30f8e48f051ec585c51` · view `baseline` · parent `None` · status `demo baseline built by code; treated as accepted for the demo; no DEV-A publication (D07 open)` · 137 nodes, 152 edges

Entry slice: 24 of 137 nodes (endpoints, their handlers, functions the handlers call). The whole graph is in `graph/*.jsonl`; agents read that.

```mermaid
flowchart LR
  n1["Endpoint: GET /balances/ accountId"]
  n2["Endpoint: GET /healthy"]
  n3["Endpoint: GET /ready"]
  n4["Endpoint: GET /version"]
  n5["Endpoint: GET /ready"]
  n6["Endpoint: GET /version"]
  n7["Endpoint: POST /transactions"]
  n8["Endpoint: GET /healthy"]
  n9["Endpoint: GET /ready"]
  n10["Endpoint: GET /transactions/ accountId"]
  n11["Endpoint: GET /version"]
  n12["Function: BalanceReaderController.getBalance(String,Stri…"]
  n13["Function: BalanceReaderController.liveness()"]
  n14["Function: BalanceReaderController.readiness()"]
  n15["Function: BalanceReaderController.version()"]
  n16["Function: LedgerWriterController.addTransaction(String,T…"]
  n17["Function: LedgerWriterController.getAvailableBalance(Str…"]
  n18["Function: LedgerWriterController.readiness()"]
  n19["Function: LedgerWriterController.version()"]
  n20["Function: TransactionValidator.validateTransaction(Strin…"]
  n21["Function: TransactionHistoryController.getTransactions(S…"]
  n22["Function: TransactionHistoryController.liveness()"]
  n23["Function: TransactionHistoryController.readiness()"]
  n24["Function: TransactionHistoryController.version()"]
  n16 -->|CALLS| n17
  n16 -->|CALLS| n20
  n1 -->|HANDLED_BY| n12
  n2 -->|HANDLED_BY| n13
  n8 -->|HANDLED_BY| n22
  n3 -->|HANDLED_BY| n14
  n5 -->|HANDLED_BY| n18
  n9 -->|HANDLED_BY| n23
  n10 -->|HANDLED_BY| n21
  n4 -->|HANDLED_BY| n15
  n6 -->|HANDLED_BY| n19
  n11 -->|HANDLED_BY| n24
  n7 -->|HANDLED_BY| n16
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
  class n24 new
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:balancereader:GET:/balances/{accountId} | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `n2 | boa:ep:balancereader:GET:/healthy | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:127`
- `n3 | boa:ep:balancereader:GET:/ready | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:116`
- `n4 | boa:ep:balancereader:GET:/version | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:106`
- `n5 | boa:ep:ledgerwriter:GET:/ready | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:119`
- `n6 | boa:ep:ledgerwriter:GET:/version | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:109`
- `n7 | boa:ep:ledgerwriter:POST:/transactions | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n8 | boa:ep:transactionhistory:GET:/healthy | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:147`
- `n9 | boa:ep:transactionhistory:GET:/ready | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:136`
- `n10 | boa:ep:transactionhistory:GET:/transactions/{accountId} | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n11 | boa:ep:transactionhistory:GET:/version | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:126`
- `n12 | boa:fn:balancereader:BalanceReaderController.getBalance(String,String) | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `n13 | boa:fn:balancereader:BalanceReaderController.liveness() | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:127`
- `n14 | boa:fn:balancereader:BalanceReaderController.readiness() | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:116`
- `n15 | boa:fn:balancereader:BalanceReaderController.version() | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:106`
- `n16 | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n17 | boa:fn:ledgerwriter:LedgerWriterController.getAvailableBalance(String,String) | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:215`
- `n18 | boa:fn:ledgerwriter:LedgerWriterController.readiness() | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:119`
- `n19 | boa:fn:ledgerwriter:LedgerWriterController.version() | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:109`
- `n20 | boa:fn:ledgerwriter:TransactionValidator.validateTransaction(String,String,Transaction) | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:63`
- `n21 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n22 | boa:fn:transactionhistory:TransactionHistoryController.liveness() | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:147`
- `n23 | boa:fn:transactionhistory:TransactionHistoryController.readiness() | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:136`
- `n24 | boa:fn:transactionhistory:TransactionHistoryController.version() | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:126`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:calls:LedgerWriterController.addTransaction(String,Transaction)--LedgerWriterController.getAvailableBalance(String,String) | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | CALLS | boa:fn:ledgerwriter:LedgerWriterController.getAvailableBalance(String,String) | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:166`
- `boa:e:calls:LedgerWriterController.addTransaction(String,Transaction)--TransactionValidator.validateTransaction(String,String,Transaction) | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | CALLS | boa:fn:ledgerwriter:TransactionValidator.validateTransaction(String,String,Transaction) | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:162`
- `boa:e:handled_by:GET-/balances/{accountId}--BalanceReaderController.getBalance(String,String) | boa:ep:balancereader:GET:/balances/{accountId} | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.getBalance(String,String) | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `boa:e:handled_by:GET-/healthy--BalanceReaderController.liveness() | boa:ep:balancereader:GET:/healthy | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.liveness() | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:127`
- `boa:e:handled_by:GET-/healthy--TransactionHistoryController.liveness() | boa:ep:transactionhistory:GET:/healthy | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.liveness() | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:147`
- `boa:e:handled_by:GET-/ready--BalanceReaderController.readiness() | boa:ep:balancereader:GET:/ready | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.readiness() | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:116`
- `boa:e:handled_by:GET-/ready--LedgerWriterController.readiness() | boa:ep:ledgerwriter:GET:/ready | HANDLED_BY | boa:fn:ledgerwriter:LedgerWriterController.readiness() | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:119`
- `boa:e:handled_by:GET-/ready--TransactionHistoryController.readiness() | boa:ep:transactionhistory:GET:/ready | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.readiness() | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:136`
- `boa:e:handled_by:GET-/transactions/{accountId}--TransactionHistoryController.getTransactions(String,String) | boa:ep:transactionhistory:GET:/transactions/{accountId} | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `boa:e:handled_by:GET-/version--BalanceReaderController.version() | boa:ep:balancereader:GET:/version | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.version() | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:106`
- `boa:e:handled_by:GET-/version--LedgerWriterController.version() | boa:ep:ledgerwriter:GET:/version | HANDLED_BY | boa:fn:ledgerwriter:LedgerWriterController.version() | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:109`
- `boa:e:handled_by:GET-/version--TransactionHistoryController.version() | boa:ep:transactionhistory:GET:/version | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.version() | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:126`
- `boa:e:handled_by:POST-/transactions--LedgerWriterController.addTransaction(String,Transaction) | boa:ep:ledgerwriter:POST:/transactions | HANDLED_BY | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`

Coverage: code structure only: Java controller routes (literal path and verb), top-level functions, simple calls; Python functions and calls. Not covered: Flask @app.route routes, library calls such as JWT verification, configuration, controls, threats. Services: balancereader, contacts, frontend, ledgerwriter, transactionhistory, userservice. Test files excluded.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
