# ATLAS map · revision `boa-f86183a-c2`

> Generated from `graph/*.jsonl` by `atlas_map.py`. Do not edit. Canonical data is the JSONL.
> source `f86183a9952882d77c8ed30f8e48f051ec585c51` · view `baseline` · parent `boa-f86183a-c1` · status `DRAFT: security layer from proposal boa-threat-landscape-p1 merged by the demo single writer without owner review` · 271 nodes, 466 edges

Entry slice: 66 of 271 nodes (endpoints and their handlers). The whole graph is in `graph/*.jsonl`; agents read that.

```mermaid
flowchart LR
  n1["Endpoint: GET /balances/ accountId"]
  n2["Endpoint: GET /healthy"]
  n3["Endpoint: GET /ready"]
  n4["Endpoint: GET /version"]
  n5["Endpoint: GET /contacts/ username"]
  n6["Endpoint: GET /ready"]
  n7["Endpoint: GET /version"]
  n8["Endpoint: POST /contacts/ username"]
  n9["Endpoint: GET /"]
  n10["Endpoint: GET /consent"]
  n11["Endpoint: GET /home"]
  n12["Endpoint: GET /login"]
  n13["Endpoint: GET /ready"]
  n14["Endpoint: GET /signup"]
  n15["Endpoint: GET /version"]
  n16["Endpoint: GET /whereami"]
  n17["Endpoint: POST /consent"]
  n18["Endpoint: POST /deposit"]
  n19["Endpoint: POST /login"]
  n20["Endpoint: POST /logout"]
  n21["Endpoint: POST /payment"]
  n22["Endpoint: POST /signup"]
  n23["Endpoint: GET /ready"]
  n24["Endpoint: GET /version"]
  n25["Endpoint: POST /transactions"]
  n26["Endpoint: GET /healthy"]
  n27["Endpoint: GET /ready"]
  n28["Endpoint: GET /transactions/ accountId"]
  n29["Endpoint: GET /version"]
  n30["Endpoint: GET /ready"]
  n31["Endpoint: GET /version"]
  n32["Endpoint: POST /login"]
  n33["Endpoint: POST /users"]
  n34["Function: BalanceReaderController.getBalance(String,Stri…"]
  n35["Function: BalanceReaderController.liveness()"]
  n36["Function: BalanceReaderController.readiness()"]
  n37["Function: BalanceReaderController.version()"]
  n38["Function: contacts.create_app.add_contact"]
  n39["Function: contacts.create_app.get_contacts"]
  n40["Function: contacts.create_app.ready"]
  n41["Function: contacts.create_app.version"]
  n42["Function: frontend.create_app.consent"]
  n43["Function: frontend.create_app.consent_page"]
  n44["Function: frontend.create_app.deposit"]
  n45["Function: frontend.create_app.home"]
  n46["Function: frontend.create_app.login"]
  n47["Function: frontend.create_app.login_page"]
  n48["Function: frontend.create_app.logout"]
  n49["Function: frontend.create_app.payment"]
  n50["Function: frontend.create_app.readiness"]
  n51["Function: frontend.create_app.root"]
  n52["Function: frontend.create_app.signup"]
  n53["Function: frontend.create_app.signup_page"]
  n54["Function: frontend.create_app.version"]
  n55["Function: frontend.create_app.whereami"]
  n56["Function: LedgerWriterController.addTransaction(String,T…"]
  n57["Function: LedgerWriterController.readiness()"]
  n58["Function: LedgerWriterController.version()"]
  n59["Function: TransactionHistoryController.getTransactions(S…"]
  n60["Function: TransactionHistoryController.liveness()"]
  n61["Function: TransactionHistoryController.readiness()"]
  n62["Function: TransactionHistoryController.version()"]
  n63["Function: userservice.create_app.create_user"]
  n64["Function: userservice.create_app.login"]
  n65["Function: userservice.create_app.readiness"]
  n66["Function: userservice.create_app.version"]
  n9 -->|HANDLED_BY| n51
  n1 -->|HANDLED_BY| n34
  n10 -->|HANDLED_BY| n43
  n5 -->|HANDLED_BY| n39
  n2 -->|HANDLED_BY| n35
  n26 -->|HANDLED_BY| n60
  n11 -->|HANDLED_BY| n45
  n12 -->|HANDLED_BY| n47
  n3 -->|HANDLED_BY| n36
  n23 -->|HANDLED_BY| n57
  n27 -->|HANDLED_BY| n61
  n6 -->|HANDLED_BY| n40
  n13 -->|HANDLED_BY| n50
  n30 -->|HANDLED_BY| n65
  n14 -->|HANDLED_BY| n53
  n28 -->|HANDLED_BY| n59
  n4 -->|HANDLED_BY| n37
  n24 -->|HANDLED_BY| n58
  n29 -->|HANDLED_BY| n62
  n7 -->|HANDLED_BY| n41
  n15 -->|HANDLED_BY| n54
  n31 -->|HANDLED_BY| n66
  n16 -->|HANDLED_BY| n55
  n17 -->|HANDLED_BY| n42
  n8 -->|HANDLED_BY| n38
  n18 -->|HANDLED_BY| n44
  n19 -->|HANDLED_BY| n46
  n32 -->|HANDLED_BY| n64
  n20 -->|HANDLED_BY| n48
  n21 -->|HANDLED_BY| n49
  n22 -->|HANDLED_BY| n52
  n25 -->|HANDLED_BY| n56
  n33 -->|HANDLED_BY| n63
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
  class n25 new
  class n26 new
  class n27 new
  class n28 new
  class n29 new
  class n30 new
  class n31 new
  class n32 new
  class n33 new
  class n34 new
  class n35 new
  class n36 new
  class n37 new
  class n38 new
  class n39 new
  class n40 new
  class n41 new
  class n42 new
  class n43 new
  class n44 new
  class n45 new
  class n46 new
  class n47 new
  class n48 new
  class n49 new
  class n50 new
  class n51 new
  class n52 new
  class n53 new
  class n54 new
  class n55 new
  class n56 new
  class n57 new
  class n58 new
  class n59 new
  class n60 new
  class n61 new
  class n62 new
  class n63 new
  class n64 new
  class n65 new
  class n66 new
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:balancereader:GET:/balances/{accountId} | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `n2 | boa:ep:balancereader:GET:/healthy | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:127`
- `n3 | boa:ep:balancereader:GET:/ready | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:116`
- `n4 | boa:ep:balancereader:GET:/version | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:106`
- `n5 | boa:ep:contacts:GET:/contacts/{username} | Endpoint | extracted | src/accounts/contacts/contacts.py:64`
- `n6 | boa:ep:contacts:GET:/ready | Endpoint | extracted | src/accounts/contacts/contacts.py:59`
- `n7 | boa:ep:contacts:GET:/version | Endpoint | extracted | src/accounts/contacts/contacts.py:52`
- `n8 | boa:ep:contacts:POST:/contacts/{username} | Endpoint | extracted | src/accounts/contacts/contacts.py:93`
- `n9 | boa:ep:frontend:GET:/ | Endpoint | extracted | src/frontend/frontend.py:89`
- `n10 | boa:ep:frontend:GET:/consent | Endpoint | extracted | src/frontend/frontend.py:518`
- `n11 | boa:ep:frontend:GET:/home | Endpoint | extracted | src/frontend/frontend.py:99`
- `n12 | boa:ep:frontend:GET:/login | Endpoint | extracted | src/frontend/frontend.py:394`
- `n13 | boa:ep:frontend:GET:/ready | Endpoint | extracted | src/frontend/frontend.py:74`
- `n14 | boa:ep:frontend:GET:/signup | Endpoint | extracted | src/frontend/frontend.py:651`
- `n15 | boa:ep:frontend:GET:/version | Endpoint | extracted | src/frontend/frontend.py:67`
- `n16 | boa:ep:frontend:GET:/whereami | Endpoint | extracted | src/frontend/frontend.py:81`
- `n17 | boa:ep:frontend:POST:/consent | Endpoint | extracted | src/frontend/frontend.py:563`
- `n18 | boa:ep:frontend:POST:/deposit | Endpoint | extracted | src/frontend/frontend.py:280`
- `n19 | boa:ep:frontend:POST:/login | Endpoint | extracted | src/frontend/frontend.py:452`
- `n20 | boa:ep:frontend:POST:/logout | Endpoint | extracted | src/frontend/frontend.py:702`
- `n21 | boa:ep:frontend:POST:/payment | Endpoint | extracted | src/frontend/frontend.py:212`
- `n22 | boa:ep:frontend:POST:/signup | Endpoint | extracted | src/frontend/frontend.py:672`
- `n23 | boa:ep:ledgerwriter:GET:/ready | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:119`
- `n24 | boa:ep:ledgerwriter:GET:/version | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:109`
- `n25 | boa:ep:ledgerwriter:POST:/transactions | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n26 | boa:ep:transactionhistory:GET:/healthy | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:147`
- `n27 | boa:ep:transactionhistory:GET:/ready | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:136`
- `n28 | boa:ep:transactionhistory:GET:/transactions/{accountId} | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n29 | boa:ep:transactionhistory:GET:/version | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:126`
- `n30 | boa:ep:userservice:GET:/ready | Endpoint | extracted | src/accounts/userservice/userservice.py:121`
- `n31 | boa:ep:userservice:GET:/version | Endpoint | extracted | src/accounts/userservice/userservice.py:114`
- `n32 | boa:ep:userservice:POST:/login | Endpoint | extracted | src/accounts/userservice/userservice.py:230`
- `n33 | boa:ep:userservice:POST:/users | Endpoint | extracted | src/accounts/userservice/userservice.py:128`
- `n34 | boa:fn:balancereader:BalanceReaderController.getBalance(String,String) | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `n35 | boa:fn:balancereader:BalanceReaderController.liveness() | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:127`
- `n36 | boa:fn:balancereader:BalanceReaderController.readiness() | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:116`
- `n37 | boa:fn:balancereader:BalanceReaderController.version() | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:106`
- `n38 | boa:fn:contacts:contacts.create_app.add_contact | Function | extracted | src/accounts/contacts/contacts.py:94`
- `n39 | boa:fn:contacts:contacts.create_app.get_contacts | Function | extracted | src/accounts/contacts/contacts.py:65`
- `n40 | boa:fn:contacts:contacts.create_app.ready | Function | extracted | src/accounts/contacts/contacts.py:60`
- `n41 | boa:fn:contacts:contacts.create_app.version | Function | extracted | src/accounts/contacts/contacts.py:53`
- `n42 | boa:fn:frontend:frontend.create_app.consent | Function | extracted | src/frontend/frontend.py:564`
- `n43 | boa:fn:frontend:frontend.create_app.consent_page | Function | extracted | src/frontend/frontend.py:519`
- `n44 | boa:fn:frontend:frontend.create_app.deposit | Function | extracted | src/frontend/frontend.py:281`
- `n45 | boa:fn:frontend:frontend.create_app.home | Function | extracted | src/frontend/frontend.py:100`
- `n46 | boa:fn:frontend:frontend.create_app.login | Function | extracted | src/frontend/frontend.py:453`
- `n47 | boa:fn:frontend:frontend.create_app.login_page | Function | extracted | src/frontend/frontend.py:395`
- `n48 | boa:fn:frontend:frontend.create_app.logout | Function | extracted | src/frontend/frontend.py:703`
- `n49 | boa:fn:frontend:frontend.create_app.payment | Function | extracted | src/frontend/frontend.py:213`
- `n50 | boa:fn:frontend:frontend.create_app.readiness | Function | extracted | src/frontend/frontend.py:75`
- `n51 | boa:fn:frontend:frontend.create_app.root | Function | extracted | src/frontend/frontend.py:90`
- `n52 | boa:fn:frontend:frontend.create_app.signup | Function | extracted | src/frontend/frontend.py:673`
- `n53 | boa:fn:frontend:frontend.create_app.signup_page | Function | extracted | src/frontend/frontend.py:652`
- `n54 | boa:fn:frontend:frontend.create_app.version | Function | extracted | src/frontend/frontend.py:68`
- `n55 | boa:fn:frontend:frontend.create_app.whereami | Function | extracted | src/frontend/frontend.py:82`
- `n56 | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n57 | boa:fn:ledgerwriter:LedgerWriterController.readiness() | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:119`
- `n58 | boa:fn:ledgerwriter:LedgerWriterController.version() | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:109`
- `n59 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n60 | boa:fn:transactionhistory:TransactionHistoryController.liveness() | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:147`
- `n61 | boa:fn:transactionhistory:TransactionHistoryController.readiness() | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:136`
- `n62 | boa:fn:transactionhistory:TransactionHistoryController.version() | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:126`
- `n63 | boa:fn:userservice:userservice.create_app.create_user | Function | extracted | src/accounts/userservice/userservice.py:129`
- `n64 | boa:fn:userservice:userservice.create_app.login | Function | extracted | src/accounts/userservice/userservice.py:231`
- `n65 | boa:fn:userservice:userservice.create_app.readiness | Function | extracted | src/accounts/userservice/userservice.py:122`
- `n66 | boa:fn:userservice:userservice.create_app.version | Function | extracted | src/accounts/userservice/userservice.py:115`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:handled_by:GET-/--frontend.create_app.root | boa:ep:frontend:GET:/ | HANDLED_BY | boa:fn:frontend:frontend.create_app.root | extracted | src/frontend/frontend.py:89`
- `boa:e:handled_by:GET-/balances/{accountId}--BalanceReaderController.getBalance(String,String) | boa:ep:balancereader:GET:/balances/{accountId} | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.getBalance(String,String) | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `boa:e:handled_by:GET-/consent--frontend.create_app.consent_page | boa:ep:frontend:GET:/consent | HANDLED_BY | boa:fn:frontend:frontend.create_app.consent_page | extracted | src/frontend/frontend.py:518`
- `boa:e:handled_by:GET-/contacts/{username}--contacts.create_app.get_contacts | boa:ep:contacts:GET:/contacts/{username} | HANDLED_BY | boa:fn:contacts:contacts.create_app.get_contacts | extracted | src/accounts/contacts/contacts.py:64`
- `boa:e:handled_by:GET-/healthy--BalanceReaderController.liveness() | boa:ep:balancereader:GET:/healthy | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.liveness() | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:127`
- `boa:e:handled_by:GET-/healthy--TransactionHistoryController.liveness() | boa:ep:transactionhistory:GET:/healthy | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.liveness() | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:147`
- `boa:e:handled_by:GET-/home--frontend.create_app.home | boa:ep:frontend:GET:/home | HANDLED_BY | boa:fn:frontend:frontend.create_app.home | extracted | src/frontend/frontend.py:99`
- `boa:e:handled_by:GET-/login--frontend.create_app.login_page | boa:ep:frontend:GET:/login | HANDLED_BY | boa:fn:frontend:frontend.create_app.login_page | extracted | src/frontend/frontend.py:394`
- `boa:e:handled_by:GET-/ready--BalanceReaderController.readiness() | boa:ep:balancereader:GET:/ready | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.readiness() | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:116`
- `boa:e:handled_by:GET-/ready--LedgerWriterController.readiness() | boa:ep:ledgerwriter:GET:/ready | HANDLED_BY | boa:fn:ledgerwriter:LedgerWriterController.readiness() | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:119`
- `boa:e:handled_by:GET-/ready--TransactionHistoryController.readiness() | boa:ep:transactionhistory:GET:/ready | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.readiness() | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:136`
- `boa:e:handled_by:GET-/ready--contacts.create_app.ready | boa:ep:contacts:GET:/ready | HANDLED_BY | boa:fn:contacts:contacts.create_app.ready | extracted | src/accounts/contacts/contacts.py:59`
- `boa:e:handled_by:GET-/ready--frontend.create_app.readiness | boa:ep:frontend:GET:/ready | HANDLED_BY | boa:fn:frontend:frontend.create_app.readiness | extracted | src/frontend/frontend.py:74`
- `boa:e:handled_by:GET-/ready--userservice.create_app.readiness | boa:ep:userservice:GET:/ready | HANDLED_BY | boa:fn:userservice:userservice.create_app.readiness | extracted | src/accounts/userservice/userservice.py:121`
- `boa:e:handled_by:GET-/signup--frontend.create_app.signup_page | boa:ep:frontend:GET:/signup | HANDLED_BY | boa:fn:frontend:frontend.create_app.signup_page | extracted | src/frontend/frontend.py:651`
- `boa:e:handled_by:GET-/transactions/{accountId}--TransactionHistoryController.getTransactions(String,String) | boa:ep:transactionhistory:GET:/transactions/{accountId} | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `boa:e:handled_by:GET-/version--BalanceReaderController.version() | boa:ep:balancereader:GET:/version | HANDLED_BY | boa:fn:balancereader:BalanceReaderController.version() | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:106`
- `boa:e:handled_by:GET-/version--LedgerWriterController.version() | boa:ep:ledgerwriter:GET:/version | HANDLED_BY | boa:fn:ledgerwriter:LedgerWriterController.version() | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:109`
- `boa:e:handled_by:GET-/version--TransactionHistoryController.version() | boa:ep:transactionhistory:GET:/version | HANDLED_BY | boa:fn:transactionhistory:TransactionHistoryController.version() | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:126`
- `boa:e:handled_by:GET-/version--contacts.create_app.version | boa:ep:contacts:GET:/version | HANDLED_BY | boa:fn:contacts:contacts.create_app.version | extracted | src/accounts/contacts/contacts.py:52`
- `boa:e:handled_by:GET-/version--frontend.create_app.version | boa:ep:frontend:GET:/version | HANDLED_BY | boa:fn:frontend:frontend.create_app.version | extracted | src/frontend/frontend.py:67`
- `boa:e:handled_by:GET-/version--userservice.create_app.version | boa:ep:userservice:GET:/version | HANDLED_BY | boa:fn:userservice:userservice.create_app.version | extracted | src/accounts/userservice/userservice.py:114`
- `boa:e:handled_by:GET-/whereami--frontend.create_app.whereami | boa:ep:frontend:GET:/whereami | HANDLED_BY | boa:fn:frontend:frontend.create_app.whereami | extracted | src/frontend/frontend.py:81`
- `boa:e:handled_by:POST-/consent--frontend.create_app.consent | boa:ep:frontend:POST:/consent | HANDLED_BY | boa:fn:frontend:frontend.create_app.consent | extracted | src/frontend/frontend.py:563`
- `boa:e:handled_by:POST-/contacts/{username}--contacts.create_app.add_contact | boa:ep:contacts:POST:/contacts/{username} | HANDLED_BY | boa:fn:contacts:contacts.create_app.add_contact | extracted | src/accounts/contacts/contacts.py:93`
- `boa:e:handled_by:POST-/deposit--frontend.create_app.deposit | boa:ep:frontend:POST:/deposit | HANDLED_BY | boa:fn:frontend:frontend.create_app.deposit | extracted | src/frontend/frontend.py:280`
- `boa:e:handled_by:POST-/login--frontend.create_app.login | boa:ep:frontend:POST:/login | HANDLED_BY | boa:fn:frontend:frontend.create_app.login | extracted | src/frontend/frontend.py:452`
- `boa:e:handled_by:POST-/login--userservice.create_app.login | boa:ep:userservice:POST:/login | HANDLED_BY | boa:fn:userservice:userservice.create_app.login | extracted | src/accounts/userservice/userservice.py:230`
- `boa:e:handled_by:POST-/logout--frontend.create_app.logout | boa:ep:frontend:POST:/logout | HANDLED_BY | boa:fn:frontend:frontend.create_app.logout | extracted | src/frontend/frontend.py:702`
- `boa:e:handled_by:POST-/payment--frontend.create_app.payment | boa:ep:frontend:POST:/payment | HANDLED_BY | boa:fn:frontend:frontend.create_app.payment | extracted | src/frontend/frontend.py:212`
- `boa:e:handled_by:POST-/signup--frontend.create_app.signup | boa:ep:frontend:POST:/signup | HANDLED_BY | boa:fn:frontend:frontend.create_app.signup | extracted | src/frontend/frontend.py:672`
- `boa:e:handled_by:POST-/transactions--LedgerWriterController.addTransaction(String,Transaction) | boa:ep:ledgerwriter:POST:/transactions | HANDLED_BY | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `boa:e:handled_by:POST-/users--userservice.create_app.create_user | boa:ep:userservice:POST:/users | HANDLED_BY | boa:fn:userservice:userservice.create_app.create_user | extracted | src/accounts/userservice/userservice.py:128`

Coverage: code structure only: Java controller routes (literal path and verb), top-level functions, simple calls; Python functions and calls. Flask @app.route routes and functions nested in create_app. Not covered: library calls such as JWT verification, configuration, controls, threats. Services: balancereader, contacts, frontend, ledgerwriter, transactionhistory, userservice. Test files excluded. Security layer: All 33 routes considered; 19 non-probe routes assessed. Probes judged low risk and not assessed further: GET /ready and /version on frontend, userservice, contacts, ledgerwriter, balancereader, transactionhistory; GET /healthy on balancereader and transactionhistory (14 routes; /version discloses the version string). Not read: balancereader and transactionhistory JWTVerifierGenerator (assumed same as ledgerwriter), transactionhistory LedgerReader and TransactionCache, iac, Istio, Dockerfiles, static scripts, database seed contents, dependency vulnerabilities. Nothing was executed. Control node

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
