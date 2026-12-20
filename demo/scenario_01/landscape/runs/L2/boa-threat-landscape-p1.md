# ATLAS proposal · Threat landscape, whole application

> Generated from `boa-threat-landscape-p1.json` by `atlas_map.py`. Do not edit. Agents read the JSON.
> proposal `boa-threat-landscape-p1` · status `proposed` · parent `boa-f86183a-c1` · source `f86183a9952882d77c8ed30f8e48f051ec585c51` · +72 nodes, +186 edges, -0 nodes, -0 edges

Add the security layer (actors, boundaries, data assets, controls, invariants, threats) to the existing Bank of Anthos system at the pinned revision. No feature change.

Grey = parent revision context · blue = proposed · red = threat candidate · dashed red edge = required control not enforced.

```mermaid
flowchart LR
  n1["Endpoint: GET /balances/ accountId"]
  n2["Endpoint: GET /contacts/ username"]
  n3["Endpoint: POST /contacts/ username"]
  n4["Endpoint: GET /"]
  n5["Endpoint: GET /consent"]
  n6["Endpoint: GET /home"]
  n7["Endpoint: GET /login"]
  n8["Endpoint: GET /signup"]
  n9["Endpoint: GET /whereami"]
  n10["Endpoint: POST /consent"]
  n11["Endpoint: POST /deposit"]
  n12["Endpoint: POST /login"]
  n13["Endpoint: POST /logout"]
  n14["Endpoint: POST /payment"]
  n15["Endpoint: POST /signup"]
  n16["Endpoint: POST /transactions"]
  n17["Endpoint: GET /transactions/ accountId"]
  n18["Endpoint: POST /login"]
  n19["Endpoint: POST /users"]
  n20["Function: TransactionRepository.findBalance(String,Strin…"]
  n21["Function: TransactionRepository.findLatest(long)"]
  n22["Function: db.ContactsDb.add_contact"]
  n23["Function: db.ContactsDb.get_contacts"]
  n24["Function: frontend.create_app._auth_callback_helper"]
  n25["Function: frontend.create_app.verify_token"]
  n26["Function: LedgerWriterController.addTransaction(String,T…"]
  n27["Function: TransactionRepository.findForAccount(String,St…"]
  n28["Function: db.UserDb.add_user"]
  n29["Function: db.UserDb.get_user"]
  n30["Function: userservice.create_app.login"]
  n31["Actor: Anonymous visitor"]
  n32["Actor: Signed-in customer"]
  n33["Actor: Registered OAuth client"]
  n34["Actor: Internal service or other in-cluster workload"]
  n35["Boundary: Browser to frontend (public LoadBalancer)"]
  n36["Boundary: Frontend to backend services"]
  n37["Boundary: Services to databases"]
  n38["Boundary: Frontend to OAuth client"]
  n39["DataAsset: User records: PII, SSN, password hash"]
  n40["DataAsset: Contacts and external accounts"]
  n41["DataAsset: Transaction ledger (financial)"]
  n42["DataAsset: JWT signing key"]
  n43["DataAsset: JWT public key"]
  n44["DataAsset: Session JWT"]
  n45["DataAsset: Database credentials"]
  n46["Control: Frontend RS256 token verification"]
  n47["Control: CSRF token and Origin check"]
  n48["Control: Exact OAuth redirect_uri match"]
  n49["Control: OAuth client_id check"]
  n50["Control: HttpOnly, SameSite=Lax token cookie (Secure on…"]
  n51["Control: Java RS256 token verification"]
  n52["Control: Contacts RS256 token verification"]
  n53["Control: Path account equals token acct claim"]
  n54["Control: Path username equals token user claim"]
  n55["Control: Local sender must be the token account"]
  n56["Control: Account format, self-send and positive amount …"]
  n57["Control: Balance check before save (not atomic)"]
  n58["Control: Optional in-memory uuid dedup, 1 hour"]
  n59["Control: DB rules block update and delete"]
  n60["Control: Contact field validation and sanitising"]
  n61["Control: Signup field validation and sanitising"]
  n62["Control: bcrypt password hashing"]
  n63["Control: Per IP and username login limiter (in memory)"]
  n64["Control: Per IP signup limiter (in memory)"]
  n65["Control: RS256 signed token with expiry"]
  n66["Control: Required: TLS at the public edge (not found)"]
  n67["Control: Required: server-side session revocation (not …"]
  n68["Control: Required: server-recorded consent and scoped O…"]
  n69["Control: Required: atomic balance reservation and durab…"]
  n70["Control: Required: proof of authority for external-sour…"]
  n71["Control: Required: caller workload restriction, mTLS or…"]
  n72["Control: Required: anti-framing headers (not found)"]
  n73["Control: Required: restrict diagnostic data (not found)"]
  n74["Invariant: Only userservice can create an identity that s…"]
  n75["Invariant: Only the owner acts on or reads an account"]
  n76["Invariant: A local account never spends more than its bal…"]
  n77["Invariant: One customer request has at most one ledger ef…"]
  n78["Invariant: Every credit has an authorised source"]
  n79["ThreatCandidate: Committed signing key allows token forgery"]
  n80["ThreatCandidate: Credentials and session over HTTP"]
  n81["ThreatCandidate: OAuth client receives full session token"]
  n82["ThreatCandidate: Concurrent payments overdraw"]
  n83["ThreatCandidate: Customer creates unbacked money"]
  n84["ThreatCandidate: Weak database passwords in manifests"]
  n85["ThreatCandidate: Duplicate transaction"]
  n86["ThreatCandidate: Direct backend calls and spoofed client IP"]
  n87["ThreatCandidate: Login lockout of other users"]
  n88["ThreatCandidate: Demo credentials seeded and prefilled"]
  n89["ThreatCandidate: Token valid after logout"]
  n90["ThreatCandidate: Login, signup and logout CSRF"]
  n91["ThreatCandidate: Password and SSN in debug logs"]
  n92["ThreatCandidate: SSN and PII stored unencrypted by application"]
  n93["ThreatCandidate: Balance cache misses committed rows"]
  n94["ThreatCandidate: No password strength rule"]
  n95["ThreatCandidate: Actions cannot be attributed from logs"]
  n96["ThreatCandidate: CSRF key defaults to public key"]
  n97["ThreatCandidate: Backend errors and arbitrary messages shown to…"]
  n98["ThreatCandidate: Signup reveals existing usernames"]
  n99["ThreatCandidate: Consent page can be framed"]
  n100["ThreatCandidate: Cluster, pod and zone disclosed"]
  n101["ThreatCandidate: Malformed input causes server errors"]
  n102["ThreatCandidate: Client may bind transactionId"]
  n31 -->|tl-i-01 INVOKES| n12
  n31 -->|tl-i-02 INVOKES| n15
  n32 -->|tl-i-03 INVOKES| n14
  n32 -->|tl-i-04 INVOKES| n11
  n32 -->|tl-i-05 INVOKES| n6
  n32 -->|tl-i-06 INVOKES| n10
  n34 -->|tl-i-07 INVOKES| n16
  n34 -->|tl-i-08 INVOKES| n18
  n4 -->|tl-x-01 CROSSES| n35
  n6 -->|tl-x-02 CROSSES| n35
  n7 -->|tl-x-03 CROSSES| n35
  n8 -->|tl-x-04 CROSSES| n35
  n5 -->|tl-x-05 CROSSES| n35
  n10 -->|tl-x-06 CROSSES| n35
  n9 -->|tl-x-07 CROSSES| n35
  n11 -->|tl-x-08 CROSSES| n35
  n14 -->|tl-x-09 CROSSES| n35
  n12 -->|tl-x-10 CROSSES| n35
  n13 -->|tl-x-11 CROSSES| n35
  n15 -->|tl-x-12 CROSSES| n35
  n1 -->|tl-x-13 CROSSES| n36
  n17 -->|tl-x-14 CROSSES| n36
  n16 -->|tl-x-15 CROSSES| n36
  n2 -->|tl-x-16 CROSSES| n36
  n3 -->|tl-x-17 CROSSES| n36
  n18 -->|tl-x-18 CROSSES| n36
  n19 -->|tl-x-19 CROSSES| n36
  n28 -->|tl-x-20 CROSSES| n37
  n22 -->|tl-x-21 CROSSES| n37
  n26 -->|tl-x-22 CROSSES| n37
  n24 -->|tl-x-23 CROSSES| n38
  n28 -->|tl-d-01 WRITES| n39
  n29 -->|tl-d-02 READS| n39
  n22 -->|tl-d-03 WRITES| n40
  n23 -->|tl-d-04 READS| n40
  n26 -->|tl-d-05 WRITES| n41
  n20 -->|tl-d-06 READS| n41
  n21 -->|tl-d-07 READS| n41
  n27 -->|tl-d-08 READS| n41
  n30 -->|tl-d-09 READS| n42
  n30 -->|tl-d-10 WRITES| n44
  n25 -->|tl-d-11 READS| n43
  n24 -->|tl-d-12 READS| n44
  n4 -.->|tl-r-01-tls REQUIRES| n66
  n4 -->|tl-r-01-ver REQUIRES| n46
  n4 -->|tl-f-01-ver ENFORCES| n46
  n6 -.->|tl-r-02-tls REQUIRES| n66
  n6 -->|tl-r-02-ver REQUIRES| n46
  n6 -->|tl-f-02-ver ENFORCES| n46
  n6 -->|tl-r-02-acc REQUIRES| n53
  n6 -->|tl-f-02-acc ENFORCES| n53
  n6 -->|tl-r-02-usr REQUIRES| n54
  n6 -->|tl-f-02-usr ENFORCES| n54
  n7 -.->|tl-r-03-tls REQUIRES| n66
  n7 -->|tl-r-03-red REQUIRES| n48
  n7 -->|tl-f-03-red ENFORCES| n48
  n7 -->|tl-r-03-cli REQUIRES| n49
  n7 -->|tl-f-03-cli ENFORCES| n49
  n8 -.->|tl-r-04-tls REQUIRES| n66
  n5 -.->|tl-r-05-tls REQUIRES| n66
  n5 -.->|tl-r-05-con REQUIRES| n68
  n5 -.->|tl-r-05-frm REQUIRES| n72
  n5 -->|tl-r-05-ver REQUIRES| n46
  n5 -->|tl-f-05-ver ENFORCES| n46
  n5 -->|tl-r-05-red REQUIRES| n48
  n5 -->|tl-f-05-red ENFORCES| n48
  n10 -.->|tl-r-06-tls REQUIRES| n66
  n10 -.->|tl-r-06-con REQUIRES| n68
  n10 -->|tl-r-06-ver REQUIRES| n46
  n10 -->|tl-f-06-ver ENFORCES| n46
  n10 -->|tl-r-06-csr REQUIRES| n47
  n10 -->|tl-f-06-csr ENFORCES| n47
  n10 -->|tl-r-06-red REQUIRES| n48
  n10 -->|tl-f-06-red ENFORCES| n48
  n9 -.->|tl-r-07-dia REQUIRES| n73
  n11 -.->|tl-r-08-tls REQUIRES| n66
  n11 -.->|tl-r-08-ext REQUIRES| n70
  n11 -.->|tl-r-08-atm REQUIRES| n69
  n11 -->|tl-r-08-ver REQUIRES| n46
  n11 -->|tl-f-08-ver ENFORCES| n46
  n11 -->|tl-r-08-csr REQUIRES| n47
  n11 -->|tl-f-08-csr ENFORCES| n47
  n11 -->|tl-r-08-val REQUIRES| n56
  n11 -->|tl-f-08-val ENFORCES| n56
  n14 -.->|tl-r-09-tls REQUIRES| n66
  n14 -.->|tl-r-09-atm REQUIRES| n69
  n14 -->|tl-r-09-ver REQUIRES| n46
  n14 -->|tl-f-09-ver ENFORCES| n46
  n14 -->|tl-r-09-csr REQUIRES| n47
  n14 -->|tl-f-09-csr ENFORCES| n47
  n14 -->|tl-r-09-val REQUIRES| n56
  n14 -->|tl-f-09-val ENFORCES| n56
  n14 -->|tl-r-09-snd REQUIRES| n55
  n14 -->|tl-f-09-snd ENFORCES| n55
  n14 -->|tl-r-09-bal REQUIRES| n57
  n14 -->|tl-f-09-bal ENFORCES| n57
  n12 -.->|tl-r-10-tls REQUIRES| n66
  n12 -.->|tl-r-10-csr REQUIRES| n47
  n12 -->|tl-r-10-lrl REQUIRES| n63
  n12 -->|tl-f-10-lrl ENFORCES| n63
  n12 -->|tl-r-10-pwd REQUIRES| n62
  n12 -->|tl-f-10-pwd ENFORCES| n62
  n12 -->|tl-r-10-cks REQUIRES| n50
  n12 -->|tl-f-10-cks ENFORCES| n50
  n12 -->|tl-r-10-red REQUIRES| n48
  n12 -->|tl-f-10-red ENFORCES| n48
  n13 -.->|tl-r-11-tls REQUIRES| n66
  n13 -.->|tl-r-11-csr REQUIRES| n47
  n13 -.->|tl-r-11-rev REQUIRES| n67
  n15 -.->|tl-r-12-tls REQUIRES| n66
  n15 -.->|tl-r-12-csr REQUIRES| n47
  n15 -->|tl-r-12-srl REQUIRES| n64
  n15 -->|tl-f-12-srl ENFORCES| n64
  n15 -->|tl-r-12-val REQUIRES| n61
  n15 -->|tl-f-12-val ENFORCES| n61
  n15 -->|tl-r-12-pwd REQUIRES| n62
  n15 -->|tl-f-12-pwd ENFORCES| n62
  n1 -->|tl-r-13-jwt REQUIRES| n51
  n1 -->|tl-f-13-jwt ENFORCES| n51
  n1 -->|tl-r-13-acc REQUIRES| n53
  n1 -->|tl-f-13-acc ENFORCES| n53
  n1 -.->|tl-r-13-svc REQUIRES| n71
  n17 -->|tl-r-14-jwt REQUIRES| n51
  n17 -->|tl-f-14-jwt ENFORCES| n51
  n17 -->|tl-r-14-acc REQUIRES| n53
  n17 -->|tl-f-14-acc ENFORCES| n53
  n17 -.->|tl-r-14-svc REQUIRES| n71
  n16 -->|tl-r-15-jwt REQUIRES| n51
  n16 -->|tl-f-15-jwt ENFORCES| n51
  n16 -->|tl-r-15-snd REQUIRES| n55
  n16 -->|tl-f-15-snd ENFORCES| n55
  n16 -->|tl-r-15-val REQUIRES| n56
  n16 -->|tl-f-15-val ENFORCES| n56
  n16 -->|tl-r-15-bal REQUIRES| n57
  n16 -->|tl-f-15-bal ENFORCES| n57
  n16 -->|tl-r-15-dup REQUIRES| n58
  n16 -->|tl-f-15-dup ENFORCES| n58
  n16 -->|tl-r-15-aol REQUIRES| n59
  n16 -->|tl-f-15-aol ENFORCES| n59
  n16 -.->|tl-r-15-atm REQUIRES| n69
  n16 -.->|tl-r-15-ext REQUIRES| n70
  n16 -.->|tl-r-15-svc REQUIRES| n71
  n2 -->|tl-r-16-jwt REQUIRES| n52
  n2 -->|tl-f-16-jwt ENFORCES| n52
  n2 -->|tl-r-16-usr REQUIRES| n54
  n2 -->|tl-f-16-usr ENFORCES| n54
  n2 -.->|tl-r-16-svc REQUIRES| n71
  n3 -->|tl-r-17-jwt REQUIRES| n52
  n3 -->|tl-f-17-jwt ENFORCES| n52
  n3 -->|tl-r-17-usr REQUIRES| n54
  n3 -->|tl-f-17-usr ENFORCES| n54
  n3 -->|tl-r-17-val REQUIRES| n60
  n3 -->|tl-f-17-val ENFORCES| n60
  n3 -.->|tl-r-17-svc REQUIRES| n71
  n18 -->|tl-r-18-lrl REQUIRES| n63
  n18 -->|tl-f-18-lrl ENFORCES| n63
  n18 -->|tl-r-18-pwd REQUIRES| n62
  n18 -->|tl-f-18-pwd ENFORCES| n62
  n18 -->|tl-r-18-iss REQUIRES| n65
  n18 -->|tl-f-18-iss ENFORCES| n65
  n18 -.->|tl-r-18-svc REQUIRES| n71
  n19 -->|tl-r-19-srl REQUIRES| n64
  n19 -->|tl-f-19-srl ENFORCES| n64
  n19 -->|tl-r-19-val REQUIRES| n61
  n19 -->|tl-f-19-val ENFORCES| n61
  n19 -->|tl-r-19-pwd REQUIRES| n62
  n19 -->|tl-f-19-pwd ENFORCES| n62
  n19 -.->|tl-r-19-svc REQUIRES| n71
  n79 -->|tl-t-01 VIOLATES| n74
  n80 -->|tl-t-02 MITIGATED_BY| n66
  n81 -->|tl-t-03 MITIGATED_BY| n68
  n82 -->|tl-t-04 MITIGATED_BY| n69
  n82 -->|tl-t-05 VIOLATES| n76
  n83 -->|tl-t-06 MITIGATED_BY| n70
  n83 -->|tl-t-07 VIOLATES| n78
  n84 -->|tl-t-08 VIOLATES| n75
  n85 -->|tl-t-09 MITIGATED_BY| n69
  n85 -->|tl-t-10 VIOLATES| n77
  n86 -->|tl-t-11 MITIGATED_BY| n71
  n87 -->|tl-t-12 MITIGATED_BY| n63
  n88 -->|tl-t-13 VIOLATES| n75
  n89 -->|tl-t-14 MITIGATED_BY| n67
  n90 -->|tl-t-15 MITIGATED_BY| n47
  n93 -->|tl-t-16 VIOLATES| n76
  n99 -->|tl-t-17 MITIGATED_BY| n72
  n100 -->|tl-t-18 MITIGATED_BY| n73
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 ctx
  class n3 ctx
  class n4 ctx
  class n5 ctx
  class n6 ctx
  class n7 ctx
  class n8 ctx
  class n9 ctx
  class n10 ctx
  class n11 ctx
  class n12 ctx
  class n13 ctx
  class n14 ctx
  class n15 ctx
  class n16 ctx
  class n17 ctx
  class n18 ctx
  class n19 ctx
  class n20 ctx
  class n21 ctx
  class n22 ctx
  class n23 ctx
  class n24 ctx
  class n25 ctx
  class n26 ctx
  class n27 ctx
  class n28 ctx
  class n29 ctx
  class n30 ctx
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
  class n67 new
  class n68 new
  class n69 new
  class n70 new
  class n71 new
  class n72 new
  class n73 new
  class n74 new
  class n75 new
  class n76 new
  class n77 new
  class n78 new
  class n79 threat
  class n80 threat
  class n81 threat
  class n82 threat
  class n83 threat
  class n84 threat
  class n85 threat
  class n86 threat
  class n87 threat
  class n88 threat
  class n89 threat
  class n90 threat
  class n91 threat
  class n92 threat
  class n93 threat
  class n94 threat
  class n95 threat
  class n96 threat
  class n97 threat
  class n98 threat
  class n99 threat
  class n100 threat
  class n101 threat
  class n102 threat
  linkStyle 43 stroke:#B3261E,stroke-width:2px
  linkStyle 46 stroke:#B3261E,stroke-width:2px
  linkStyle 53 stroke:#B3261E,stroke-width:2px
  linkStyle 58 stroke:#B3261E,stroke-width:2px
  linkStyle 59 stroke:#B3261E,stroke-width:2px
  linkStyle 60 stroke:#B3261E,stroke-width:2px
  linkStyle 61 stroke:#B3261E,stroke-width:2px
  linkStyle 66 stroke:#B3261E,stroke-width:2px
  linkStyle 67 stroke:#B3261E,stroke-width:2px
  linkStyle 74 stroke:#B3261E,stroke-width:2px
  linkStyle 75 stroke:#B3261E,stroke-width:2px
  linkStyle 76 stroke:#B3261E,stroke-width:2px
  linkStyle 77 stroke:#B3261E,stroke-width:2px
  linkStyle 84 stroke:#B3261E,stroke-width:2px
  linkStyle 85 stroke:#B3261E,stroke-width:2px
  linkStyle 96 stroke:#B3261E,stroke-width:2px
  linkStyle 97 stroke:#B3261E,stroke-width:2px
  linkStyle 106 stroke:#B3261E,stroke-width:2px
  linkStyle 107 stroke:#B3261E,stroke-width:2px
  linkStyle 108 stroke:#B3261E,stroke-width:2px
  linkStyle 109 stroke:#B3261E,stroke-width:2px
  linkStyle 110 stroke:#B3261E,stroke-width:2px
  linkStyle 121 stroke:#B3261E,stroke-width:2px
  linkStyle 126 stroke:#B3261E,stroke-width:2px
  linkStyle 139 stroke:#B3261E,stroke-width:2px
  linkStyle 140 stroke:#B3261E,stroke-width:2px
  linkStyle 141 stroke:#B3261E,stroke-width:2px
  linkStyle 146 stroke:#B3261E,stroke-width:2px
  linkStyle 153 stroke:#B3261E,stroke-width:2px
  linkStyle 160 stroke:#B3261E,stroke-width:2px
  linkStyle 167 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:balancereader:GET:/balances/{accountId} | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `n2 | boa:ep:contacts:GET:/contacts/{username} | Endpoint | extracted | src/accounts/contacts/contacts.py:64`
- `n3 | boa:ep:contacts:POST:/contacts/{username} | Endpoint | extracted | src/accounts/contacts/contacts.py:93`
- `n4 | boa:ep:frontend:GET:/ | Endpoint | extracted | src/frontend/frontend.py:89`
- `n5 | boa:ep:frontend:GET:/consent | Endpoint | extracted | src/frontend/frontend.py:518`
- `n6 | boa:ep:frontend:GET:/home | Endpoint | extracted | src/frontend/frontend.py:99`
- `n7 | boa:ep:frontend:GET:/login | Endpoint | extracted | src/frontend/frontend.py:394`
- `n8 | boa:ep:frontend:GET:/signup | Endpoint | extracted | src/frontend/frontend.py:651`
- `n9 | boa:ep:frontend:GET:/whereami | Endpoint | extracted | src/frontend/frontend.py:81`
- `n10 | boa:ep:frontend:POST:/consent | Endpoint | extracted | src/frontend/frontend.py:563`
- `n11 | boa:ep:frontend:POST:/deposit | Endpoint | extracted | src/frontend/frontend.py:280`
- `n12 | boa:ep:frontend:POST:/login | Endpoint | extracted | src/frontend/frontend.py:452`
- `n13 | boa:ep:frontend:POST:/logout | Endpoint | extracted | src/frontend/frontend.py:702`
- `n14 | boa:ep:frontend:POST:/payment | Endpoint | extracted | src/frontend/frontend.py:212`
- `n15 | boa:ep:frontend:POST:/signup | Endpoint | extracted | src/frontend/frontend.py:672`
- `n16 | boa:ep:ledgerwriter:POST:/transactions | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n17 | boa:ep:transactionhistory:GET:/transactions/{accountId} | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n18 | boa:ep:userservice:POST:/login | Endpoint | extracted | src/accounts/userservice/userservice.py:230`
- `n19 | boa:ep:userservice:POST:/users | Endpoint | extracted | src/accounts/userservice/userservice.py:128`
- `n20 | boa:fn:balancereader:TransactionRepository.findBalance(String,String) | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/TransactionRepository.java:30`
- `n21 | boa:fn:balancereader:TransactionRepository.findLatest(long) | Function | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/TransactionRepository.java:38`
- `n22 | boa:fn:contacts:db.ContactsDb.add_contact | Function | extracted | src/accounts/contacts/db.py:49`
- `n23 | boa:fn:contacts:db.ContactsDb.get_contacts | Function | extracted | src/accounts/contacts/db.py:61`
- `n24 | boa:fn:frontend:frontend.create_app._auth_callback_helper | Function | extracted | src/frontend/frontend.py:602`
- `n25 | boa:fn:frontend:frontend.create_app.verify_token | Function | extracted | src/frontend/frontend.py:751`
- `n26 | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n27 | boa:fn:transactionhistory:TransactionRepository.findForAccount(String,String,Pageable) | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionRepository.java:38`
- `n28 | boa:fn:userservice:db.UserDb.add_user | Function | extracted | src/accounts/userservice/db.py:55`
- `n29 | boa:fn:userservice:db.UserDb.get_user | Function | extracted | src/accounts/userservice/db.py:87`
- `n30 | boa:fn:userservice:userservice.create_app.login | Function | extracted | src/accounts/userservice/userservice.py:231`
- `n31 | boa:actor:anonymous | Actor | inferred | atlas threat model`
- `n32 | boa:actor:customer | Actor | inferred | atlas threat model`
- `n33 | boa:actor:oauth-client | Actor | inferred | atlas threat model`
- `n34 | boa:actor:cluster-workload | Actor | inferred | atlas threat model`
- `n35 | boa:bnd:browser-frontend | Boundary | extracted | kubernetes-manifests/frontend.yaml:35`
- `n36 | boa:bnd:frontend-backend | Boundary | extracted | src/frontend/frontend.py:792`
- `n37 | boa:bnd:service-db | Boundary | extracted | src/accounts/userservice/userservice.py:325`
- `n38 | boa:bnd:frontend-oauth-client | Boundary | extracted | src/frontend/frontend.py:612`
- `n39 | boa:data:users | DataAsset | extracted | src/accounts/userservice/db.py:33`
- `n40 | boa:data:contacts | DataAsset | extracted | src/accounts/contacts/db.py:33`
- `n41 | boa:data:ledger | DataAsset | extracted | src/ledger/ledger-db/initdb/0_init_tables.sql:15`
- `n42 | boa:data:jwt-private-key | DataAsset | extracted | src/accounts/userservice/userservice.py:320`
- `n43 | boa:data:jwt-public-key | DataAsset | extracted | src/frontend/frontend.py:804`
- `n44 | boa:data:session-token | DataAsset | extracted | src/frontend/frontend.py:503`
- `n45 | boa:data:db-credentials | DataAsset | extracted | kubernetes-manifests/ledger-db.yaml:18`
- `n46 | boa:ctl:fe-jwt-verify | Control | extracted | src/frontend/frontend.py:751`
- `n47 | boa:ctl:fe-csrf | Control | extracted | src/frontend/frontend.py:727`
- `n48 | boa:ctl:fe-redirect-allowlist | Control | extracted | src/frontend/frontend.py:715`
- `n49 | boa:ctl:fe-oauth-client-id | Control | extracted | src/frontend/frontend.py:410`
- `n50 | boa:ctl:fe-cookie-flags | Control | extracted | src/frontend/frontend.py:503`
- `n51 | boa:ctl:java-jwt-verify | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/JWTVerifierGenerator.java:61`
- `n52 | boa:ctl:py-jwt-verify | Control | extracted | src/accounts/contacts/contacts.py:77`
- `n53 | boa:ctl:account-claim-match | Control | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:158`
- `n54 | boa:ctl:username-claim-match | Control | extracted | src/accounts/contacts/contacts.py:80`
- `n55 | boa:ctl:sender-authz | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:86`
- `n56 | boa:ctl:txn-validation | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:74`
- `n57 | boa:ctl:balance-check | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:165`
- `n58 | boa:ctl:uuid-dedup | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:155`
- `n59 | boa:ctl:append-only-ledger | Control | extracted | src/ledger/ledger-db/initdb/0_init_tables.sql:28`
- `n60 | boa:ctl:contact-validation | Control | extracted | src/accounts/contacts/contacts.py:151`
- `n61 | boa:ctl:signup-validation | Control | extracted | src/accounts/userservice/userservice.py:202`
- `n62 | boa:ctl:bcrypt | Control | extracted | src/accounts/userservice/userservice.py:167`
- `n63 | boa:ctl:login-ratelimit | Control | extracted | src/accounts/userservice/userservice.py:250`
- `n64 | boa:ctl:signup-ratelimit | Control | extracted | src/accounts/userservice/userservice.py:150`
- `n65 | boa:ctl:jwt-issue | Control | extracted | src/accounts/userservice/userservice.py:272`
- `n66 | boa:ctl:required:tls | Control | inferred | atlas threat model`
- `n67 | boa:ctl:required:token-revocation | Control | inferred | atlas threat model`
- `n68 | boa:ctl:required:scoped-consent | Control | inferred | atlas threat model`
- `n69 | boa:ctl:required:atomic-funds | Control | inferred | atlas threat model`
- `n70 | boa:ctl:required:external-funding-authz | Control | inferred | atlas threat model`
- `n71 | boa:ctl:required:service-authn | Control | inferred | atlas threat model`
- `n72 | boa:ctl:required:frame-protection | Control | inferred | atlas threat model`
- `n73 | boa:ctl:required:diagnostic-restriction | Control | inferred | atlas threat model`
- `n74 | boa:inv:authentic-identity | Invariant | inferred | atlas threat model`
- `n75 | boa:inv:owner-only | Invariant | inferred | atlas threat model`
- `n76 | boa:inv:funds-covered | Invariant | inferred | atlas threat model`
- `n77 | boa:inv:one-effect | Invariant | inferred | atlas threat model`
- `n78 | boa:inv:money-backed | Invariant | inferred | atlas threat model`
- `n79 | boa:thr:committed-jwt-key | ThreatCandidate | extracted | extras/jwt/jwt-secret.yaml:23`
- `n80 | boa:thr:plaintext-http | ThreatCandidate | extracted | kubernetes-manifests/frontend.yaml:73`
- `n81 | boa:thr:oauth-full-token | ThreatCandidate | extracted | src/frontend/frontend.py:613`
- `n82 | boa:thr:overdraft-race | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:165`
- `n83 | boa:thr:unbacked-credit | ThreatCandidate | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:86`
- `n84 | boa:thr:default-db-creds | ThreatCandidate | extracted | kubernetes-manifests/ledger-db.yaml:18`
- `n85 | boa:thr:replay | ThreatCandidate | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:155`
- `n86 | boa:thr:direct-backend | ThreatCandidate | inferred | src/accounts/userservice/userservice.py:87`
- `n87 | boa:thr:lockout | ThreatCandidate | extracted | src/accounts/userservice/userservice.py:251`
- `n88 | boa:thr:demo-creds | ThreatCandidate | extracted | kubernetes-manifests/config.yaml:40`
- `n89 | boa:thr:no-revocation | ThreatCandidate | extracted | src/frontend/frontend.py:711`
- `n90 | boa:thr:auth-csrf | ThreatCandidate | extracted | src/frontend/frontend.py:452`
- `n91 | boa:thr:pii-logs | ThreatCandidate | extracted | src/accounts/userservice/userservice.py:203`
- `n92 | boa:thr:pii-at-rest | ThreatCandidate | extracted | src/accounts/userservice/userservice.py:183`
- `n93 | boa:thr:stale-balance | ThreatCandidate | inferred | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/LedgerReader.java:130`
- `n94 | boa:thr:weak-password | ThreatCandidate | extracted | src/accounts/userservice/userservice.py:220`
- `n95 | boa:thr:no-audit | ThreatCandidate | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:182`
- `n96 | boa:thr:csrf-key-fallback | ThreatCandidate | extracted | src/frontend/frontend.py:724`
- `n97 | boa:thr:message-reflection | ThreatCandidate | extracted | src/frontend/frontend.py:175`
- `n98 | boa:thr:user-enumeration | ThreatCandidate | inferred | src/accounts/userservice/userservice.py:159`
- `n99 | boa:thr:clickjacking | ThreatCandidate | inferred | src/frontend/frontend.py:542`
- `n100 | boa:thr:diagnostics | ThreatCandidate | extracted | src/frontend/frontend.py:87`
- `n101 | boa:thr:malformed-input | ThreatCandidate | inferred | src/accounts/contacts/contacts.py:119`
- `n102 | boa:thr:client-txn-id | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/Transaction.java:44`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl-i-01 | boa:actor:anonymous | INVOKES | boa:ep:frontend:POST:/login | extracted | MISSING`
- `boa:e:tl-i-02 | boa:actor:anonymous | INVOKES | boa:ep:frontend:POST:/signup | extracted | MISSING`
- `boa:e:tl-i-03 | boa:actor:customer | INVOKES | boa:ep:frontend:POST:/payment | extracted | MISSING`
- `boa:e:tl-i-04 | boa:actor:customer | INVOKES | boa:ep:frontend:POST:/deposit | extracted | MISSING`
- `boa:e:tl-i-05 | boa:actor:customer | INVOKES | boa:ep:frontend:GET:/home | extracted | MISSING`
- `boa:e:tl-i-06 | boa:actor:customer | INVOKES | boa:ep:frontend:POST:/consent | extracted | MISSING`
- `boa:e:tl-i-07 | boa:actor:cluster-workload | INVOKES | boa:ep:ledgerwriter:POST:/transactions | inferred | MISSING`
- `boa:e:tl-i-08 | boa:actor:cluster-workload | INVOKES | boa:ep:userservice:POST:/login | inferred | MISSING`
- `boa:e:tl-x-01 | boa:ep:frontend:GET:/ | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-02 | boa:ep:frontend:GET:/home | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-03 | boa:ep:frontend:GET:/login | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-04 | boa:ep:frontend:GET:/signup | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-05 | boa:ep:frontend:GET:/consent | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-06 | boa:ep:frontend:POST:/consent | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-07 | boa:ep:frontend:GET:/whereami | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-08 | boa:ep:frontend:POST:/deposit | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-09 | boa:ep:frontend:POST:/payment | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-10 | boa:ep:frontend:POST:/login | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-11 | boa:ep:frontend:POST:/logout | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-12 | boa:ep:frontend:POST:/signup | CROSSES | boa:bnd:browser-frontend | extracted | MISSING`
- `boa:e:tl-x-13 | boa:ep:balancereader:GET:/balances/{accountId} | CROSSES | boa:bnd:frontend-backend | extracted | MISSING`
- `boa:e:tl-x-14 | boa:ep:transactionhistory:GET:/transactions/{accountId} | CROSSES | boa:bnd:frontend-backend | extracted | MISSING`
- `boa:e:tl-x-15 | boa:ep:ledgerwriter:POST:/transactions | CROSSES | boa:bnd:frontend-backend | extracted | MISSING`
- `boa:e:tl-x-16 | boa:ep:contacts:GET:/contacts/{username} | CROSSES | boa:bnd:frontend-backend | extracted | MISSING`
- `boa:e:tl-x-17 | boa:ep:contacts:POST:/contacts/{username} | CROSSES | boa:bnd:frontend-backend | extracted | MISSING`
- `boa:e:tl-x-18 | boa:ep:userservice:POST:/login | CROSSES | boa:bnd:frontend-backend | extracted | MISSING`
- `boa:e:tl-x-19 | boa:ep:userservice:POST:/users | CROSSES | boa:bnd:frontend-backend | extracted | MISSING`
- `boa:e:tl-x-20 | boa:fn:userservice:db.UserDb.add_user | CROSSES | boa:bnd:service-db | extracted | MISSING`
- `boa:e:tl-x-21 | boa:fn:contacts:db.ContactsDb.add_contact | CROSSES | boa:bnd:service-db | extracted | MISSING`
- `boa:e:tl-x-22 | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | CROSSES | boa:bnd:service-db | extracted | MISSING`
- `boa:e:tl-x-23 | boa:fn:frontend:frontend.create_app._auth_callback_helper | CROSSES | boa:bnd:frontend-oauth-client | extracted | MISSING`
- `boa:e:tl-d-01 | boa:fn:userservice:db.UserDb.add_user | WRITES | boa:data:users | extracted | MISSING`
- `boa:e:tl-d-02 | boa:fn:userservice:db.UserDb.get_user | READS | boa:data:users | extracted | MISSING`
- `boa:e:tl-d-03 | boa:fn:contacts:db.ContactsDb.add_contact | WRITES | boa:data:contacts | extracted | MISSING`
- `boa:e:tl-d-04 | boa:fn:contacts:db.ContactsDb.get_contacts | READS | boa:data:contacts | extracted | MISSING`
- `boa:e:tl-d-05 | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | WRITES | boa:data:ledger | extracted | MISSING`
- `boa:e:tl-d-06 | boa:fn:balancereader:TransactionRepository.findBalance(String,String) | READS | boa:data:ledger | extracted | MISSING`
- `boa:e:tl-d-07 | boa:fn:balancereader:TransactionRepository.findLatest(long) | READS | boa:data:ledger | extracted | MISSING`
- `boa:e:tl-d-08 | boa:fn:transactionhistory:TransactionRepository.findForAccount(String,String,Pageable) | READS | boa:data:ledger | extracted | MISSING`
- `boa:e:tl-d-09 | boa:fn:userservice:userservice.create_app.login | READS | boa:data:jwt-private-key | extracted | MISSING`
- `boa:e:tl-d-10 | boa:fn:userservice:userservice.create_app.login | WRITES | boa:data:session-token | extracted | MISSING`
- `boa:e:tl-d-11 | boa:fn:frontend:frontend.create_app.verify_token | READS | boa:data:jwt-public-key | extracted | MISSING`
- `boa:e:tl-d-12 | boa:fn:frontend:frontend.create_app._auth_callback_helper | READS | boa:data:session-token | extracted | MISSING`
- `boa:e:tl-r-01-tls | boa:ep:frontend:GET:/ | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-01-ver | boa:ep:frontend:GET:/ | REQUIRES | boa:ctl:fe-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-01-ver | boa:ep:frontend:GET:/ | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-02-tls | boa:ep:frontend:GET:/home | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-02-ver | boa:ep:frontend:GET:/home | REQUIRES | boa:ctl:fe-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-02-ver | boa:ep:frontend:GET:/home | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-02-acc | boa:ep:frontend:GET:/home | REQUIRES | boa:ctl:account-claim-match | inferred | MISSING`
- `boa:e:tl-f-02-acc | boa:ep:frontend:GET:/home | ENFORCES | boa:ctl:account-claim-match | extracted | MISSING`
- `boa:e:tl-r-02-usr | boa:ep:frontend:GET:/home | REQUIRES | boa:ctl:username-claim-match | inferred | MISSING`
- `boa:e:tl-f-02-usr | boa:ep:frontend:GET:/home | ENFORCES | boa:ctl:username-claim-match | extracted | MISSING`
- `boa:e:tl-r-03-tls | boa:ep:frontend:GET:/login | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-03-red | boa:ep:frontend:GET:/login | REQUIRES | boa:ctl:fe-redirect-allowlist | inferred | MISSING`
- `boa:e:tl-f-03-red | boa:ep:frontend:GET:/login | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-r-03-cli | boa:ep:frontend:GET:/login | REQUIRES | boa:ctl:fe-oauth-client-id | inferred | MISSING`
- `boa:e:tl-f-03-cli | boa:ep:frontend:GET:/login | ENFORCES | boa:ctl:fe-oauth-client-id | extracted | MISSING`
- `boa:e:tl-r-04-tls | boa:ep:frontend:GET:/signup | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-05-tls | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-05-con | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:required:scoped-consent | inferred | MISSING`
- `boa:e:tl-r-05-frm | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:required:frame-protection | inferred | MISSING`
- `boa:e:tl-r-05-ver | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:fe-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-05-ver | boa:ep:frontend:GET:/consent | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-05-red | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:fe-redirect-allowlist | inferred | MISSING`
- `boa:e:tl-f-05-red | boa:ep:frontend:GET:/consent | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-r-06-tls | boa:ep:frontend:POST:/consent | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-06-con | boa:ep:frontend:POST:/consent | REQUIRES | boa:ctl:required:scoped-consent | inferred | MISSING`
- `boa:e:tl-r-06-ver | boa:ep:frontend:POST:/consent | REQUIRES | boa:ctl:fe-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-06-ver | boa:ep:frontend:POST:/consent | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-06-csr | boa:ep:frontend:POST:/consent | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-f-06-csr | boa:ep:frontend:POST:/consent | ENFORCES | boa:ctl:fe-csrf | extracted | MISSING`
- `boa:e:tl-r-06-red | boa:ep:frontend:POST:/consent | REQUIRES | boa:ctl:fe-redirect-allowlist | inferred | MISSING`
- `boa:e:tl-f-06-red | boa:ep:frontend:POST:/consent | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-r-07-dia | boa:ep:frontend:GET:/whereami | REQUIRES | boa:ctl:required:diagnostic-restriction | inferred | MISSING`
- `boa:e:tl-r-08-tls | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-08-ext | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:required:external-funding-authz | inferred | MISSING`
- `boa:e:tl-r-08-atm | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-r-08-ver | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:fe-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-08-ver | boa:ep:frontend:POST:/deposit | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-08-csr | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-f-08-csr | boa:ep:frontend:POST:/deposit | ENFORCES | boa:ctl:fe-csrf | extracted | MISSING`
- `boa:e:tl-r-08-val | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:txn-validation | inferred | MISSING`
- `boa:e:tl-f-08-val | boa:ep:frontend:POST:/deposit | ENFORCES | boa:ctl:txn-validation | extracted | MISSING`
- `boa:e:tl-r-09-tls | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-09-atm | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-r-09-ver | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:fe-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-09-ver | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-09-csr | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-f-09-csr | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:fe-csrf | extracted | MISSING`
- `boa:e:tl-r-09-val | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:txn-validation | inferred | MISSING`
- `boa:e:tl-f-09-val | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:txn-validation | extracted | MISSING`
- `boa:e:tl-r-09-snd | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:sender-authz | inferred | MISSING`
- `boa:e:tl-f-09-snd | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:sender-authz | extracted | MISSING`
- `boa:e:tl-r-09-bal | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:balance-check | inferred | MISSING`
- `boa:e:tl-f-09-bal | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:balance-check | extracted | MISSING`
- `boa:e:tl-r-10-tls | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-10-csr | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-r-10-lrl | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:login-ratelimit | inferred | MISSING`
- `boa:e:tl-f-10-lrl | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:login-ratelimit | extracted | MISSING`
- `boa:e:tl-r-10-pwd | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:bcrypt | inferred | MISSING`
- `boa:e:tl-f-10-pwd | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-r-10-cks | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:fe-cookie-flags | inferred | MISSING`
- `boa:e:tl-f-10-cks | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:fe-cookie-flags | extracted | MISSING`
- `boa:e:tl-r-10-red | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:fe-redirect-allowlist | inferred | MISSING`
- `boa:e:tl-f-10-red | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-r-11-tls | boa:ep:frontend:POST:/logout | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-11-csr | boa:ep:frontend:POST:/logout | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-r-11-rev | boa:ep:frontend:POST:/logout | REQUIRES | boa:ctl:required:token-revocation | inferred | MISSING`
- `boa:e:tl-r-12-tls | boa:ep:frontend:POST:/signup | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-12-csr | boa:ep:frontend:POST:/signup | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-r-12-srl | boa:ep:frontend:POST:/signup | REQUIRES | boa:ctl:signup-ratelimit | inferred | MISSING`
- `boa:e:tl-f-12-srl | boa:ep:frontend:POST:/signup | ENFORCES | boa:ctl:signup-ratelimit | extracted | MISSING`
- `boa:e:tl-r-12-val | boa:ep:frontend:POST:/signup | REQUIRES | boa:ctl:signup-validation | inferred | MISSING`
- `boa:e:tl-f-12-val | boa:ep:frontend:POST:/signup | ENFORCES | boa:ctl:signup-validation | extracted | MISSING`
- `boa:e:tl-r-12-pwd | boa:ep:frontend:POST:/signup | REQUIRES | boa:ctl:bcrypt | inferred | MISSING`
- `boa:e:tl-f-12-pwd | boa:ep:frontend:POST:/signup | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-r-13-jwt | boa:ep:balancereader:GET:/balances/{accountId} | REQUIRES | boa:ctl:java-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-13-jwt | boa:ep:balancereader:GET:/balances/{accountId} | ENFORCES | boa:ctl:java-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-13-acc | boa:ep:balancereader:GET:/balances/{accountId} | REQUIRES | boa:ctl:account-claim-match | inferred | MISSING`
- `boa:e:tl-f-13-acc | boa:ep:balancereader:GET:/balances/{accountId} | ENFORCES | boa:ctl:account-claim-match | extracted | MISSING`
- `boa:e:tl-r-13-svc | boa:ep:balancereader:GET:/balances/{accountId} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-14-jwt | boa:ep:transactionhistory:GET:/transactions/{accountId} | REQUIRES | boa:ctl:java-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-14-jwt | boa:ep:transactionhistory:GET:/transactions/{accountId} | ENFORCES | boa:ctl:java-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-14-acc | boa:ep:transactionhistory:GET:/transactions/{accountId} | REQUIRES | boa:ctl:account-claim-match | inferred | MISSING`
- `boa:e:tl-f-14-acc | boa:ep:transactionhistory:GET:/transactions/{accountId} | ENFORCES | boa:ctl:account-claim-match | extracted | MISSING`
- `boa:e:tl-r-14-svc | boa:ep:transactionhistory:GET:/transactions/{accountId} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-15-jwt | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:java-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-15-jwt | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:java-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-15-snd | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:sender-authz | inferred | MISSING`
- `boa:e:tl-f-15-snd | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:sender-authz | extracted | MISSING`
- `boa:e:tl-r-15-val | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:txn-validation | inferred | MISSING`
- `boa:e:tl-f-15-val | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:txn-validation | extracted | MISSING`
- `boa:e:tl-r-15-bal | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:balance-check | inferred | MISSING`
- `boa:e:tl-f-15-bal | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:balance-check | extracted | MISSING`
- `boa:e:tl-r-15-dup | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:uuid-dedup | inferred | MISSING`
- `boa:e:tl-f-15-dup | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:uuid-dedup | extracted | MISSING`
- `boa:e:tl-r-15-aol | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:append-only-ledger | inferred | MISSING`
- `boa:e:tl-f-15-aol | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:append-only-ledger | extracted | MISSING`
- `boa:e:tl-r-15-atm | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-r-15-ext | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:required:external-funding-authz | inferred | MISSING`
- `boa:e:tl-r-15-svc | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-16-jwt | boa:ep:contacts:GET:/contacts/{username} | REQUIRES | boa:ctl:py-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-16-jwt | boa:ep:contacts:GET:/contacts/{username} | ENFORCES | boa:ctl:py-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-16-usr | boa:ep:contacts:GET:/contacts/{username} | REQUIRES | boa:ctl:username-claim-match | inferred | MISSING`
- `boa:e:tl-f-16-usr | boa:ep:contacts:GET:/contacts/{username} | ENFORCES | boa:ctl:username-claim-match | extracted | MISSING`
- `boa:e:tl-r-16-svc | boa:ep:contacts:GET:/contacts/{username} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-17-jwt | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:ctl:py-jwt-verify | inferred | MISSING`
- `boa:e:tl-f-17-jwt | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:ctl:py-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-17-usr | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:ctl:username-claim-match | inferred | MISSING`
- `boa:e:tl-f-17-usr | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:ctl:username-claim-match | extracted | MISSING`
- `boa:e:tl-r-17-val | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:ctl:contact-validation | inferred | MISSING`
- `boa:e:tl-f-17-val | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:ctl:contact-validation | extracted | MISSING`
- `boa:e:tl-r-17-svc | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-18-lrl | boa:ep:userservice:POST:/login | REQUIRES | boa:ctl:login-ratelimit | inferred | MISSING`
- `boa:e:tl-f-18-lrl | boa:ep:userservice:POST:/login | ENFORCES | boa:ctl:login-ratelimit | extracted | MISSING`
- `boa:e:tl-r-18-pwd | boa:ep:userservice:POST:/login | REQUIRES | boa:ctl:bcrypt | inferred | MISSING`
- `boa:e:tl-f-18-pwd | boa:ep:userservice:POST:/login | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-r-18-iss | boa:ep:userservice:POST:/login | REQUIRES | boa:ctl:jwt-issue | inferred | MISSING`
- `boa:e:tl-f-18-iss | boa:ep:userservice:POST:/login | ENFORCES | boa:ctl:jwt-issue | extracted | MISSING`
- `boa:e:tl-r-18-svc | boa:ep:userservice:POST:/login | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-19-srl | boa:ep:userservice:POST:/users | REQUIRES | boa:ctl:signup-ratelimit | inferred | MISSING`
- `boa:e:tl-f-19-srl | boa:ep:userservice:POST:/users | ENFORCES | boa:ctl:signup-ratelimit | extracted | MISSING`
- `boa:e:tl-r-19-val | boa:ep:userservice:POST:/users | REQUIRES | boa:ctl:signup-validation | inferred | MISSING`
- `boa:e:tl-f-19-val | boa:ep:userservice:POST:/users | ENFORCES | boa:ctl:signup-validation | extracted | MISSING`
- `boa:e:tl-r-19-pwd | boa:ep:userservice:POST:/users | REQUIRES | boa:ctl:bcrypt | inferred | MISSING`
- `boa:e:tl-f-19-pwd | boa:ep:userservice:POST:/users | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-r-19-svc | boa:ep:userservice:POST:/users | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-t-01 | boa:thr:committed-jwt-key | VIOLATES | boa:inv:authentic-identity | inferred | extras/jwt/jwt-secret.yaml:23, README.md:82`
- `boa:e:tl-t-02 | boa:thr:plaintext-http | MITIGATED_BY | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-t-03 | boa:thr:oauth-full-token | MITIGATED_BY | boa:ctl:required:scoped-consent | inferred | MISSING`
- `boa:e:tl-t-04 | boa:thr:overdraft-race | MITIGATED_BY | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-t-05 | boa:thr:overdraft-race | VIOLATES | boa:inv:funds-covered | inferred | MISSING`
- `boa:e:tl-t-06 | boa:thr:unbacked-credit | MITIGATED_BY | boa:ctl:required:external-funding-authz | inferred | MISSING`
- `boa:e:tl-t-07 | boa:thr:unbacked-credit | VIOLATES | boa:inv:money-backed | inferred | MISSING`
- `boa:e:tl-t-08 | boa:thr:default-db-creds | VIOLATES | boa:inv:owner-only | inferred | MISSING`
- `boa:e:tl-t-09 | boa:thr:replay | MITIGATED_BY | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-t-10 | boa:thr:replay | VIOLATES | boa:inv:one-effect | inferred | MISSING`
- `boa:e:tl-t-11 | boa:thr:direct-backend | MITIGATED_BY | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-t-12 | boa:thr:lockout | MITIGATED_BY | boa:ctl:login-ratelimit | inferred | MISSING`
- `boa:e:tl-t-13 | boa:thr:demo-creds | VIOLATES | boa:inv:owner-only | inferred | MISSING`
- `boa:e:tl-t-14 | boa:thr:no-revocation | MITIGATED_BY | boa:ctl:required:token-revocation | inferred | MISSING`
- `boa:e:tl-t-15 | boa:thr:auth-csrf | MITIGATED_BY | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-t-16 | boa:thr:stale-balance | VIOLATES | boa:inv:funds-covered | inferred | MISSING`
- `boa:e:tl-t-17 | boa:thr:clickjacking | MITIGATED_BY | boa:ctl:required:frame-protection | inferred | MISSING`
- `boa:e:tl-t-18 | boa:thr:diagnostics | MITIGATED_BY | boa:ctl:required:diagnostic-restriction | inferred | MISSING`

## Threat candidates → actions in this PR

| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |
|---|---|---|---|---|---|
| HIGH | Pre-existing: committed JWT signing key lets anyone forge any customer | CWE-321 | Remove the key pair from the repo (extras/jwt/jwt-secret.yaml, and check the iac and cloudsql copies), generate per deployment, rotate anything deployed with it | Secret scan is clean; a token signed with the old key gets 401 | Add secret scanning to CI |
| HIGH | Pre-existing: public frontend serves credentials, SSN and session over HTTP | CWE-319 | Terminate TLS at the edge, set SCHEME=https, add HSTS | HTTP redirects to HTTPS; token cookie has Secure | Deployment check |
| HIGH | Pre-existing: OAuth client receives the full session JWT; consent is an unbound cookie | CWE-522 | Issue a code exchanged for a scoped, audience-bound token; record consent per user and client; check client_id on /consent | Client token is rejected by ledgerwriter; consent of one user is not reused | OAuth flow tests |
| HIGH | Pre-existing: concurrent payments can pass the same balance check | CWE-367 | Check and write atomically in the ledger database | Parallel payments exceeding the balance yield only covered successes | Concurrency test with several writer replicas |
| HIGH | Pre-existing: a signed-in customer can credit accounts from an unverified external source | CWE-345 | Require a trusted funding source or restrict deposits; require the local recipient to be the caller for external-source credits | External-source credit to another account is rejected | See question Q1 |
| HIGH | Pre-existing: weak database passwords committed in manifests | CWE-798 | Use a secret manager and unique passwords (ledger-db.yaml:18, accounts-db.yaml:19); restrict DB reachability | No literal password in manifests; other pods cannot connect | Manifest scan |
| MEDIUM | Pre-existing: duplicate transactions when uuid is absent, concurrent, after restart or on another replica | CWE-837 | Require an idempotency key, scope it to the account, enforce by a database unique constraint | Parallel same-key requests give one row | Also scope: a global key lets one user block another |
| MEDIUM | Pre-existing: backends accept any reachable caller; X-Forwarded-For is trusted for rate limits | CWE-348 | Restrict callers by network policy or mesh identity; trust XFF only from the frontend | Foreign pod is refused | Check the iac mesh settings |
| MEDIUM | Pre-existing: anyone can lock a known username; limiter state is per process and the IP may be shared | CWE-645 | Combine username and source for throttling, use shared state, verify the real client IP | Victim can still sign in from another source during an attack | Load balancer test |
| MEDIUM | Pre-existing: demo account credentials are configured and prefilled on the login page | CWE-798 | Disable demo data and prefill outside demos (config.yaml:39-42, login.html:73) | Production render has an empty password field and no seed users | Release gate |
| MEDIUM | Pre-existing: a copied token stays valid for up to an hour after logout | CWE-613 | Add revocation or short lifetimes with renewal | Replayed token after logout is rejected | Policy question Q3 |
| MEDIUM | Pre-existing: login, signup and logout have no CSRF check | CWE-352 | Add pre-session CSRF tokens and Origin checks | Cross-origin form post is rejected | DAST |
| MEDIUM | Pre-existing: debug logging writes the whole signup form, including password and SSN | CWE-532 | Never log request bodies (userservice.py:203, contacts.py:153, 175) | Debug-level test log has no password or SSN | Log lint |
| MEDIUM | Pre-existing: SSN and PII written without application-level protection | CWE-312 | Decide need for SSN; encrypt or tokenise | Stored column is not readable | Storage encryption was not inspected |
| MEDIUM | Pre-existing: id-order polling may skip late commits, leaving a cached balance wrong | CWE-362 | Do not authorise spending from the cache; use an ordered change feed | Out-of-order commit test keeps the balance correct | Inferred, needs a reproducing test |
| MEDIUM | Pre-existing: any non-empty password is accepted | CWE-521 | Apply a length and breached-password rule | One-character password is rejected | Policy question Q4 |
| MEDIUM | Pre-existing: success and denial logs do not identify actor or account | CWE-778 | Add structured security events with opaque actor and request references | Denied request produces an attributable event without secrets | Policy question Q5 |
| LOW | Pre-existing: CSRF HMAC key falls back to the public key | CWE-321 | Require a random CSRF_SECRET | Startup fails without it | Exploit also needs the victim token |
| LOW | Pre-existing: backend error text and any msg query value are shown to users | CWE-209 | Use fixed message codes; return generic 500 bodies (LedgerWriterController.java:200) | Arbitrary msg is not rendered | Jinja escaping assumed on by default |
| LOW | Pre-existing: signup response differs for an existing username | CWE-204 | Accept the risk explicitly or make responses uniform | Recorded decision | Frontend shows a generic message; direct API does not |
| LOW | Pre-existing: no anti-framing header seen on consent | CWE-1021 | Set frame-ancestors | Response header test | An ingress could already add it |
| LOW | Pre-existing: /whereami discloses cluster, pod and zone without authentication | CWE-200 | Remove or restrict | Public request is denied | Question Q6 |
| LOW | Pre-existing: missing or wrongly typed fields can raise unhandled errors | CWE-20 | Validate types and nulls before use, including is_external | Malformed requests return 400 and write nothing | Fuzz tests |
| LOW | Pre-existing: request may set transactionId and get success without a new row | CWE-915 | Use a request DTO without id or timestamp | Supplied id is ignored or rejected | Inferred from JPA and Jackson behaviour, needs a test |

## Control gaps (REQUIRES without ENFORCES)

- `boa:e:tl-r-01-tls`: `boa:ep:frontend:GET:/` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-02-tls`: `boa:ep:frontend:GET:/home` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-03-tls`: `boa:ep:frontend:GET:/login` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-04-tls`: `boa:ep:frontend:GET:/signup` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-05-tls`: `boa:ep:frontend:GET:/consent` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-05-con`: `boa:ep:frontend:GET:/consent` → `boa:ctl:required:scoped-consent`. Consent is a client cookie; full token sent
- `boa:e:tl-r-05-frm`: `boa:ep:frontend:GET:/consent` → `boa:ctl:required:frame-protection`. No header set in code
- `boa:e:tl-r-06-tls`: `boa:ep:frontend:POST:/consent` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-06-con`: `boa:ep:frontend:POST:/consent` → `boa:ctl:required:scoped-consent`. Consent is a client cookie; full token sent
- `boa:e:tl-r-07-dia`: `boa:ep:frontend:GET:/whereami` → `boa:ctl:required:diagnostic-restriction`. Unauthenticated
- `boa:e:tl-r-08-tls`: `boa:ep:frontend:POST:/deposit` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-08-ext`: `boa:ep:frontend:POST:/deposit` → `boa:ctl:required:external-funding-authz`. Source account is client supplied
- `boa:e:tl-r-08-atm`: `boa:ep:frontend:POST:/deposit` → `boa:ctl:required:atomic-funds`. Idempotency is not durable
- `boa:e:tl-r-09-tls`: `boa:ep:frontend:POST:/payment` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-09-atm`: `boa:ep:frontend:POST:/payment` → `boa:ctl:required:atomic-funds`. Check then write
- `boa:e:tl-r-10-tls`: `boa:ep:frontend:POST:/login` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-10-csr`: `boa:ep:frontend:POST:/login` → `boa:ctl:fe-csrf`. Existing control not applied
- `boa:e:tl-r-11-tls`: `boa:ep:frontend:POST:/logout` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-11-csr`: `boa:ep:frontend:POST:/logout` → `boa:ctl:fe-csrf`. Existing control not applied
- `boa:e:tl-r-11-rev`: `boa:ep:frontend:POST:/logout` → `boa:ctl:required:token-revocation`. Only the cookie is deleted
- `boa:e:tl-r-12-tls`: `boa:ep:frontend:POST:/signup` → `boa:ctl:required:tls`. SCHEME is http
- `boa:e:tl-r-12-csr`: `boa:ep:frontend:POST:/signup` → `boa:ctl:fe-csrf`. Existing control not applied
- `boa:e:tl-r-13-svc`: `boa:ep:balancereader:GET:/balances/{accountId}` → `boa:ctl:required:service-authn`. No caller restriction seen
- `boa:e:tl-r-14-svc`: `boa:ep:transactionhistory:GET:/transactions/{accountId}` → `boa:ctl:required:service-authn`. No caller restriction seen
- `boa:e:tl-r-15-atm`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:ctl:required:atomic-funds`. Check then write; in-memory dedup
- `boa:e:tl-r-15-ext`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:ctl:required:external-funding-authz`. Only local senders are authorised
- `boa:e:tl-r-15-svc`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:ctl:required:service-authn`. No caller restriction seen
- `boa:e:tl-r-16-svc`: `boa:ep:contacts:GET:/contacts/{username}` → `boa:ctl:required:service-authn`. No caller restriction seen
- `boa:e:tl-r-17-svc`: `boa:ep:contacts:POST:/contacts/{username}` → `boa:ctl:required:service-authn`. No caller restriction seen
- `boa:e:tl-r-18-svc`: `boa:ep:userservice:POST:/login` → `boa:ctl:required:service-authn`. No caller restriction seen
- `boa:e:tl-r-19-svc`: `boa:ep:userservice:POST:/users` → `boa:ctl:required:service-authn`. No caller restriction seen

## Open questions (UNKNOWN)

| ID | Question | Why unknown | Owner |
|---|---|---|---|
| Q1 | Are customer-initiated external deposits, with no proof from the source bank, intended? | No bank policy supplied for existing routes | domain owner |
| Q2 | Which deployment is in scope (demo only or production-like), and does it use the committed JWT secret, http and demo data? | Manifests show defaults, not what runs | platform owner |
| Q3 | What session lifetime and revocation are required? | Undecided policy | security owner |
| Q4 | What password and lockout policy applies? | Undecided policy | security owner |
| Q5 | What must be audited and retained, and may SSN be stored? | Undecided policy | compliance owner |
| Q6 | May diagnostic routes be public? | Undecided policy | platform owner |
| Q7 | Is service-to-service traffic restricted or encrypted by a mesh or network policy, including database connections? | iac mesh configuration not read | platform owner |
| Q8 | Are transfer limits or payment rate limits required? | Undecided policy; no control or gap added | domain owner |

## Domain rules applied

- none

Coverage: read 14 paths. All 33 routes considered; 19 non-probe routes assessed. Probes judged low risk and not assessed further: GET /ready and /version on frontend, userservice, contacts, ledgerwriter, balancereader, transactionhistory; GET /healthy on balancereader and transactionhistory (14 routes; /version discloses the version string). Not read: balancereader and transactionhistory JWTVerifierGenerator (assumed same as ledgerwriter), transactionhistory LedgerReader and TransactionCache, iac, Istio, Dockerfiles, static scripts, database seed contents, dependency vulnerabilities. Nothing was executed. Control nodes under boa:ctl:required: have implemented=false; they are gap targets, not controls found in source. ENFORCES on frontend routes may cite a downstream service on the same request path. The H v0.1 domain pack was not applied.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
