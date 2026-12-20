# ATLAS proposal · Threat landscape, whole application

> Generated from `boa-threat-landscape-p1.json` by `atlas_map.py`. Do not edit. Agents read the JSON.
> proposal `boa-threat-landscape-p1` · status `proposed` · parent `boa-f86183a-c1` · source `f86183a9952882d77c8ed30f8e48f051ec585c51` · +64 nodes, +185 edges, -0 nodes, -0 edges

Add a security layer to the existing system at the pinned revision: actors, boundaries, data assets, controls read in source, required controls and threat candidates. No application change.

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
  n21["Function: db.ContactsDb.add_contact"]
  n22["Function: db.ContactsDb.get_contacts"]
  n23["Function: frontend.create_app._auth_callback_helper"]
  n24["Function: frontend.create_app._generate_csrf_token"]
  n25["Function: frontend.create_app.verify_token"]
  n26["Function: LedgerWriterController.addTransaction(String,T…"]
  n27["Function: TransactionRepository.findForAccount(String,St…"]
  n28["Function: db.UserDb.add_user"]
  n29["Function: db.UserDb.generate_accountid"]
  n30["Function: db.UserDb.get_user"]
  n31["Function: userservice.create_app"]
  n32["Function: userservice.create_app.login"]
  n33["Actor: Anonymous visitor"]
  n34["Actor: Signed-in customer"]
  n35["Actor: Internal service or in-cluster workload"]
  n36["Actor: External OAuth client (optional config)"]
  n37["Boundary: Browser to frontend"]
  n38["Boundary: Service to backend service"]
  n39["Boundary: Service to database"]
  n40["Boundary: Frontend to external OAuth client"]
  n41["DataAsset: User records: password hash, SSN, birthday, ad…"]
  n42["DataAsset: Contacts: account and routing numbers"]
  n43["DataAsset: Transaction ledger"]
  n44["DataAsset: Session JWT"]
  n45["DataAsset: JWT signing private key"]
  n46["DataAsset: JWT public key"]
  n47["DataAsset: Database credentials"]
  n48["Control: RS256 token signing with expiry"]
  n49["Control: JWT signature verification"]
  n50["Control: Token identity must match requested user or ac…"]
  n51["Control: Local sender must be the token account"]
  n52["Control: Server-side field validation and sanitising"]
  n53["Control: Sender balance check (not atomic)"]
  n54["Control: In-memory optional UUID duplicate check"]
  n55["Control: DB rules ignore ledger update and delete"]
  n56["Control: Origin check and session-bound CSRF token"]
  n57["Control: HttpOnly and SameSite=Lax cookie (Secure only …"]
  n58["Control: Exact redirect URI match and callback origin p…"]
  n59["Control: Registered OAuth client_id check"]
  n60["Control: Sliding window rate limit"]
  n61["Control: bcrypt hashing with dummy-hash timing equaliser"]
  n62["Control: Required: TLS to the browser with Secure cookie"]
  n63["Control: Required: frame-ancestors, CSP, HSTS headers"]
  n64["Control: Required: server-side session revocation"]
  n65["Control: Required: atomic balance check and ledger inse…"]
  n66["Control: Required: proof that an external credit is aut…"]
  n67["Control: Required: mandatory, durable, account-scoped r…"]
  n68["Control: Required: attributable audit events"]
  n69["Control: Required: password strength policy"]
  n70["Control: Required: server-side consent bound to user an…"]
  n71["Invariant: Money enters or leaves an account only when au…"]
  n72["Invariant: One customer request creates at most one ledge…"]
  n73["ThreatCandidate: Pre-existing: JWT signing keypair committed to…"]
  n74["ThreatCandidate: Pre-existing: any customer can create money vi…"]
  n75["ThreatCandidate: Pre-existing: concurrent payments can overdraw"]
  n76["ThreatCandidate: Pre-existing: credentials and session cookie o…"]
  n77["ThreatCandidate: Pre-existing: shared demo password prefilled o…"]
  n78["ThreatCandidate: Pre-existing: default database passwords and n…"]
  n79["ThreatCandidate: Pre-existing: full session token sent to the O…"]
  n80["ThreatCandidate: Pre-existing: unsigned consent cookie releases…"]
  n81["ThreatCandidate: Pre-existing: duplicate check is optional, rac…"]
  n82["ThreatCandidate: Pre-existing: stolen token stays valid after l…"]
  n83["ThreatCandidate: Pre-existing: rate limit is spoofable and allo…"]
  n84["ThreatCandidate: Pre-existing: login, signup and logout lack CS…"]
  n85["ThreatCandidate: Pre-existing: no password strength rule"]
  n86["ThreatCandidate: Pre-existing: SSN stored as plain text and sig…"]
  n87["ThreatCandidate: Pre-existing: service calls carry passwords an…"]
  n88["ThreatCandidate: Pre-existing: money and payee changes are not …"]
  n89["ThreatCandidate: Pre-existing: CSRF key falls back to the publi…"]
  n90["ThreatCandidate: Pre-existing: no browser security headers set …"]
  n91["ThreatCandidate: Pre-existing: unauthenticated cluster, pod and…"]
  n92["ThreatCandidate: Pre-existing: attacker-chosen page messages an…"]
  n93["ThreatCandidate: Pre-existing: malformed input can cause unhand…"]
  n94["ThreatCandidate: Pre-existing: no rate limit on ledger and cont…"]
  n95["ThreatCandidate: Pre-existing: tokens carry no issuer or audien…"]
  n96["ThreatCandidate: Pre-existing: ledger entity bound directly fro…"]
  n33 -->|tl1-001 INVOKES| n4
  n33 -->|tl1-002 INVOKES| n7
  n33 -->|tl1-003 INVOKES| n12
  n33 -->|tl1-004 INVOKES| n8
  n33 -->|tl1-005 INVOKES| n15
  n33 -->|tl1-006 INVOKES| n9
  n34 -->|tl1-007 INVOKES| n6
  n34 -->|tl1-008 INVOKES| n14
  n34 -->|tl1-009 INVOKES| n11
  n34 -->|tl1-010 INVOKES| n13
  n34 -->|tl1-011 INVOKES| n5
  n34 -->|tl1-012 INVOKES| n10
  n35 -->|tl1-013 INVOKES| n19
  n35 -->|tl1-014 INVOKES| n18
  n35 -->|tl1-015 INVOKES| n2
  n35 -->|tl1-016 INVOKES| n3
  n35 -->|tl1-017 INVOKES| n1
  n35 -->|tl1-018 INVOKES| n17
  n35 -->|tl1-019 INVOKES| n16
  n4 -->|tl1-020 CROSSES| n37
  n6 -->|tl1-021 CROSSES| n37
  n7 -->|tl1-022 CROSSES| n37
  n12 -->|tl1-023 CROSSES| n37
  n8 -->|tl1-024 CROSSES| n37
  n15 -->|tl1-025 CROSSES| n37
  n13 -->|tl1-026 CROSSES| n37
  n14 -->|tl1-027 CROSSES| n37
  n11 -->|tl1-028 CROSSES| n37
  n5 -->|tl1-029 CROSSES| n37
  n10 -->|tl1-030 CROSSES| n37
  n9 -->|tl1-031 CROSSES| n37
  n19 -->|tl1-032 CROSSES| n38
  n18 -->|tl1-033 CROSSES| n38
  n2 -->|tl1-034 CROSSES| n38
  n3 -->|tl1-035 CROSSES| n38
  n1 -->|tl1-036 CROSSES| n38
  n17 -->|tl1-037 CROSSES| n38
  n16 -->|tl1-038 CROSSES| n38
  n23 -->|tl1-039 CROSSES| n40
  n30 -->|tl1-040 CROSSES| n39
  n22 -->|tl1-041 CROSSES| n39
  n20 -->|tl1-042 CROSSES| n39
  n28 -->|tl1-043 WRITES| n41
  n30 -->|tl1-044 READS| n41
  n29 -->|tl1-045 READS| n41
  n21 -->|tl1-046 WRITES| n42
  n22 -->|tl1-047 READS| n42
  n26 -->|tl1-048 WRITES| n43
  n20 -->|tl1-049 READS| n43
  n27 -->|tl1-050 READS| n43
  n32 -->|tl1-051 READS| n45
  n32 -->|tl1-052 WRITES| n44
  n25 -->|tl1-053 READS| n46
  n24 -->|tl1-054 READS| n46
  n23 -->|tl1-055 READS| n44
  n31 -->|tl1-056 READS| n47
  n4 -->|tl1-100 REQUIRES| n49
  n4 -->|tl1-101 ENFORCES| n49
  n4 -.->|tl1-102 REQUIRES| n62
  n4 -.->|tl1-103 REQUIRES| n63
  n6 -->|tl1-104 REQUIRES| n49
  n6 -->|tl1-105 ENFORCES| n49
  n6 -.->|tl1-106 REQUIRES| n62
  n6 -.->|tl1-107 REQUIRES| n63
  n7 -->|tl1-108 REQUIRES| n58
  n7 -->|tl1-109 ENFORCES| n58
  n7 -->|tl1-110 REQUIRES| n59
  n7 -->|tl1-111 ENFORCES| n59
  n7 -.->|tl1-112 REQUIRES| n63
  n12 -->|tl1-113 REQUIRES| n60
  n12 -->|tl1-114 ENFORCES| n60
  n12 -->|tl1-115 REQUIRES| n57
  n12 -->|tl1-116 ENFORCES| n57
  n12 -->|tl1-117 REQUIRES| n58
  n12 -->|tl1-118 ENFORCES| n58
  n12 -.->|tl1-119 REQUIRES| n56
  n12 -.->|tl1-120 REQUIRES| n62
  n8 -.->|tl1-121 REQUIRES| n63
  n15 -->|tl1-122 REQUIRES| n60
  n15 -->|tl1-123 ENFORCES| n60
  n15 -->|tl1-124 REQUIRES| n52
  n15 -->|tl1-125 ENFORCES| n52
  n15 -.->|tl1-126 REQUIRES| n69
  n15 -.->|tl1-127 REQUIRES| n56
  n15 -.->|tl1-128 REQUIRES| n62
  n13 -.->|tl1-129 REQUIRES| n56
  n13 -.->|tl1-130 REQUIRES| n64
  n14 -->|tl1-131 REQUIRES| n49
  n14 -->|tl1-132 ENFORCES| n49
  n14 -->|tl1-133 REQUIRES| n56
  n14 -->|tl1-134 ENFORCES| n56
  n14 -.->|tl1-135 REQUIRES| n65
  n14 -.->|tl1-136 REQUIRES| n67
  n14 -.->|tl1-137 REQUIRES| n62
  n11 -->|tl1-138 REQUIRES| n49
  n11 -->|tl1-139 ENFORCES| n49
  n11 -->|tl1-140 REQUIRES| n56
  n11 -->|tl1-141 ENFORCES| n56
  n11 -.->|tl1-142 REQUIRES| n66
  n11 -.->|tl1-143 REQUIRES| n67
  n11 -.->|tl1-144 REQUIRES| n62
  n5 -->|tl1-145 REQUIRES| n49
  n5 -->|tl1-146 ENFORCES| n49
  n5 -->|tl1-147 REQUIRES| n58
  n5 -->|tl1-148 ENFORCES| n58
  n5 -.->|tl1-149 REQUIRES| n70
  n5 -.->|tl1-150 REQUIRES| n62
  n5 -.->|tl1-151 REQUIRES| n63
  n10 -->|tl1-152 REQUIRES| n49
  n10 -->|tl1-153 ENFORCES| n49
  n10 -->|tl1-154 REQUIRES| n56
  n10 -->|tl1-155 ENFORCES| n56
  n10 -->|tl1-156 REQUIRES| n58
  n10 -->|tl1-157 ENFORCES| n58
  n10 -.->|tl1-158 REQUIRES| n62
  n9 -.->|tl1-159 REQUIRES| n49
  n19 -->|tl1-160 REQUIRES| n60
  n19 -->|tl1-161 ENFORCES| n60
  n19 -->|tl1-162 REQUIRES| n52
  n19 -->|tl1-163 ENFORCES| n52
  n19 -->|tl1-164 REQUIRES| n61
  n19 -->|tl1-165 ENFORCES| n61
  n19 -.->|tl1-166 REQUIRES| n69
  n18 -->|tl1-167 REQUIRES| n60
  n18 -->|tl1-168 ENFORCES| n60
  n18 -->|tl1-169 REQUIRES| n61
  n18 -->|tl1-170 ENFORCES| n61
  n18 -->|tl1-171 REQUIRES| n48
  n18 -->|tl1-172 ENFORCES| n48
  n2 -->|tl1-173 REQUIRES| n49
  n2 -->|tl1-174 ENFORCES| n49
  n2 -->|tl1-175 REQUIRES| n50
  n2 -->|tl1-176 ENFORCES| n50
  n3 -->|tl1-177 REQUIRES| n49
  n3 -->|tl1-178 ENFORCES| n49
  n3 -->|tl1-179 REQUIRES| n50
  n3 -->|tl1-180 ENFORCES| n50
  n3 -->|tl1-181 REQUIRES| n52
  n3 -->|tl1-182 ENFORCES| n52
  n3 -.->|tl1-183 REQUIRES| n60
  n3 -.->|tl1-184 REQUIRES| n68
  n1 -->|tl1-185 REQUIRES| n49
  n1 -->|tl1-186 ENFORCES| n49
  n1 -->|tl1-187 REQUIRES| n50
  n1 -->|tl1-188 ENFORCES| n50
  n17 -->|tl1-189 REQUIRES| n49
  n17 -->|tl1-190 ENFORCES| n49
  n17 -->|tl1-191 REQUIRES| n50
  n17 -->|tl1-192 ENFORCES| n50
  n16 -->|tl1-193 REQUIRES| n49
  n16 -->|tl1-194 ENFORCES| n49
  n16 -->|tl1-195 REQUIRES| n51
  n16 -->|tl1-196 ENFORCES| n51
  n16 -->|tl1-197 REQUIRES| n52
  n16 -->|tl1-198 ENFORCES| n52
  n16 -->|tl1-199 REQUIRES| n53
  n16 -->|tl1-200 ENFORCES| n53
  n16 -->|tl1-201 REQUIRES| n54
  n16 -->|tl1-202 ENFORCES| n54
  n16 -->|tl1-203 REQUIRES| n55
  n16 -->|tl1-204 ENFORCES| n55
  n16 -.->|tl1-205 REQUIRES| n65
  n16 -.->|tl1-206 REQUIRES| n66
  n16 -.->|tl1-207 REQUIRES| n67
  n16 -.->|tl1-208 REQUIRES| n68
  n16 -.->|tl1-209 REQUIRES| n60
  n73 -->|tl1-300 MITIGATED_BY| n49
  n74 -->|tl1-301 VIOLATES| n71
  n74 -->|tl1-302 MITIGATED_BY| n66
  n75 -->|tl1-303 VIOLATES| n71
  n75 -->|tl1-304 MITIGATED_BY| n65
  n76 -->|tl1-305 MITIGATED_BY| n62
  n79 -->|tl1-306 MITIGATED_BY| n70
  n80 -->|tl1-307 MITIGATED_BY| n70
  n81 -->|tl1-308 VIOLATES| n72
  n81 -->|tl1-309 MITIGATED_BY| n67
  n82 -->|tl1-310 MITIGATED_BY| n64
  n83 -->|tl1-311 MITIGATED_BY| n60
  n84 -->|tl1-312 MITIGATED_BY| n56
  n85 -->|tl1-313 MITIGATED_BY| n69
  n88 -->|tl1-314 MITIGATED_BY| n68
  n90 -->|tl1-315 MITIGATED_BY| n63
  n94 -->|tl1-316 MITIGATED_BY| n60
  n91 -->|tl1-317 MITIGATED_BY| n49
  n93 -->|tl1-318 MITIGATED_BY| n52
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
  class n31 ctx
  class n32 ctx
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
  class n73 threat
  class n74 threat
  class n75 threat
  class n76 threat
  class n77 threat
  class n78 threat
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
  linkStyle 58 stroke:#B3261E,stroke-width:2px
  linkStyle 59 stroke:#B3261E,stroke-width:2px
  linkStyle 62 stroke:#B3261E,stroke-width:2px
  linkStyle 63 stroke:#B3261E,stroke-width:2px
  linkStyle 68 stroke:#B3261E,stroke-width:2px
  linkStyle 75 stroke:#B3261E,stroke-width:2px
  linkStyle 76 stroke:#B3261E,stroke-width:2px
  linkStyle 77 stroke:#B3261E,stroke-width:2px
  linkStyle 82 stroke:#B3261E,stroke-width:2px
  linkStyle 83 stroke:#B3261E,stroke-width:2px
  linkStyle 84 stroke:#B3261E,stroke-width:2px
  linkStyle 85 stroke:#B3261E,stroke-width:2px
  linkStyle 86 stroke:#B3261E,stroke-width:2px
  linkStyle 91 stroke:#B3261E,stroke-width:2px
  linkStyle 92 stroke:#B3261E,stroke-width:2px
  linkStyle 93 stroke:#B3261E,stroke-width:2px
  linkStyle 98 stroke:#B3261E,stroke-width:2px
  linkStyle 99 stroke:#B3261E,stroke-width:2px
  linkStyle 100 stroke:#B3261E,stroke-width:2px
  linkStyle 105 stroke:#B3261E,stroke-width:2px
  linkStyle 106 stroke:#B3261E,stroke-width:2px
  linkStyle 107 stroke:#B3261E,stroke-width:2px
  linkStyle 114 stroke:#B3261E,stroke-width:2px
  linkStyle 115 stroke:#B3261E,stroke-width:2px
  linkStyle 122 stroke:#B3261E,stroke-width:2px
  linkStyle 139 stroke:#B3261E,stroke-width:2px
  linkStyle 140 stroke:#B3261E,stroke-width:2px
  linkStyle 161 stroke:#B3261E,stroke-width:2px
  linkStyle 162 stroke:#B3261E,stroke-width:2px
  linkStyle 163 stroke:#B3261E,stroke-width:2px
  linkStyle 164 stroke:#B3261E,stroke-width:2px
  linkStyle 165 stroke:#B3261E,stroke-width:2px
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
- `n21 | boa:fn:contacts:db.ContactsDb.add_contact | Function | extracted | src/accounts/contacts/db.py:49`
- `n22 | boa:fn:contacts:db.ContactsDb.get_contacts | Function | extracted | src/accounts/contacts/db.py:61`
- `n23 | boa:fn:frontend:frontend.create_app._auth_callback_helper | Function | extracted | src/frontend/frontend.py:602`
- `n24 | boa:fn:frontend:frontend.create_app._generate_csrf_token | Function | extracted | src/frontend/frontend.py:722`
- `n25 | boa:fn:frontend:frontend.create_app.verify_token | Function | extracted | src/frontend/frontend.py:751`
- `n26 | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | Function | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n27 | boa:fn:transactionhistory:TransactionRepository.findForAccount(String,String,Pageable) | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionRepository.java:38`
- `n28 | boa:fn:userservice:db.UserDb.add_user | Function | extracted | src/accounts/userservice/db.py:55`
- `n29 | boa:fn:userservice:db.UserDb.generate_accountid | Function | extracted | src/accounts/userservice/db.py:67`
- `n30 | boa:fn:userservice:db.UserDb.get_user | Function | extracted | src/accounts/userservice/db.py:87`
- `n31 | boa:fn:userservice:userservice.create_app | Function | extracted | src/accounts/userservice/userservice.py:93`
- `n32 | boa:fn:userservice:userservice.create_app.login | Function | extracted | src/accounts/userservice/userservice.py:231`
- `n33 | boa:actor:anonymous | Actor | inferred | src/frontend/frontend.py:394`
- `n34 | boa:actor:customer | Actor | inferred | src/frontend/frontend.py:105`
- `n35 | boa:actor:internal-service | Actor | inferred | kubernetes-manifests/config.yaml:28`
- `n36 | boa:actor:oauth-client | Actor | inferred | src/frontend/frontend.py:612`
- `n37 | boa:boundary:browser-frontend | Boundary | extracted | kubernetes-manifests/frontend.yaml:35`
- `n38 | boa:boundary:service-service | Boundary | extracted | src/frontend/frontend.py:792`
- `n39 | boa:boundary:service-db | Boundary | extracted | src/accounts/userservice/db.py:31`
- `n40 | boa:boundary:frontend-oauth | Boundary | extracted | src/frontend/frontend.py:612`
- `n41 | boa:data:users | DataAsset | extracted | src/accounts/userservice/db.py:33`
- `n42 | boa:data:contacts | DataAsset | extracted | src/accounts/contacts/db.py:33`
- `n43 | boa:data:ledger | DataAsset | extracted | src/ledger/ledger-db/initdb/0_init_tables.sql:15`
- `n44 | boa:data:session-token | DataAsset | extracted | src/accounts/userservice/userservice.py:281`
- `n45 | boa:data:jwt-private-key | DataAsset | extracted | src/accounts/userservice/userservice.py:320`
- `n46 | boa:data:jwt-public-key | DataAsset | extracted | src/frontend/frontend.py:804`
- `n47 | boa:data:db-credentials | DataAsset | extracted | kubernetes-manifests/ledger-db.yaml:18`
- `n48 | boa:control:jwt-sign | Control | extracted | src/accounts/userservice/userservice.py:272`
- `n49 | boa:control:jwt-verify | Control | extracted | src/frontend/frontend.py:759`
- `n50 | boa:control:object-authz | Control | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:158`
- `n51 | boa:control:sender-binding | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:86`
- `n52 | boa:control:input-validation | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:74`
- `n53 | boa:control:balance-check | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:168`
- `n54 | boa:control:uuid-dedupe | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:155`
- `n55 | boa:control:append-only-ledger | Control | extracted | src/ledger/ledger-db/initdb/0_init_tables.sql:28`
- `n56 | boa:control:csrf | Control | extracted | src/frontend/frontend.py:727`
- `n57 | boa:control:cookie-flags | Control | extracted | src/frontend/frontend.py:506`
- `n58 | boa:control:redirect-allowlist | Control | extracted | src/frontend/frontend.py:715`
- `n59 | boa:control:oauth-client-id | Control | extracted | src/frontend/frontend.py:410`
- `n60 | boa:control:rate-limit | Control | extracted | src/accounts/userservice/userservice.py:61`
- `n61 | boa:control:password-hash | Control | extracted | src/accounts/userservice/userservice.py:167`
- `n62 | boa:control:tls | Control | inferred | required by this proposal`
- `n63 | boa:control:security-headers | Control | inferred | required by this proposal`
- `n64 | boa:control:token-revocation | Control | inferred | required by this proposal`
- `n65 | boa:control:atomic-funds | Control | inferred | required by this proposal`
- `n66 | boa:control:deposit-authz | Control | inferred | required by this proposal`
- `n67 | boa:control:durable-idempotency | Control | inferred | required by this proposal`
- `n68 | boa:control:audit | Control | inferred | required by this proposal`
- `n69 | boa:control:password-policy | Control | inferred | required by this proposal`
- `n70 | boa:control:consent-record | Control | inferred | required by this proposal`
- `n71 | boa:inv:funds-conserved | Invariant | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:164`
- `n72 | boa:inv:once-only | Invariant | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:154`
- `n73 | boa:threat:committed-signing-key | ThreatCandidate | extracted | extras/jwt/jwt-secret.yaml:15`
- `n74 | boa:threat:unbacked-deposit | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:86`
- `n75 | boa:threat:double-spend | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:166`
- `n76 | boa:threat:cleartext | ThreatCandidate | inferred | kubernetes-manifests/frontend.yaml:73`
- `n77 | boa:threat:demo-credentials | ThreatCandidate | inferred | kubernetes-manifests/config.yaml:39`
- `n78 | boa:threat:db-exposure | ThreatCandidate | inferred | kubernetes-manifests/ledger-db.yaml:18`
- `n79 | boa:threat:oauth-token-release | ThreatCandidate | inferred | src/frontend/frontend.py:613`
- `n80 | boa:threat:consent-bypass | ThreatCandidate | inferred | src/frontend/frontend.py:537`
- `n81 | boa:threat:duplicate-transaction | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:155`
- `n82 | boa:threat:no-revocation | ThreatCandidate | inferred | src/frontend/frontend.py:711`
- `n83 | boa:threat:limiter-weakness | ThreatCandidate | inferred | src/accounts/userservice/userservice.py:89`
- `n84 | boa:threat:login-csrf | ThreatCandidate | inferred | src/frontend/frontend.py:452`
- `n85 | boa:threat:weak-password | ThreatCandidate | inferred | src/accounts/userservice/userservice.py:218`
- `n86 | boa:threat:pii-exposure | ThreatCandidate | inferred | src/accounts/userservice/userservice.py:203`
- `n87 | boa:threat:internal-plaintext | ThreatCandidate | inferred | src/frontend/frontend.py:800`
- `n88 | boa:threat:no-audit | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:182`
- `n89 | boa:threat:csrf-key-fallback | ThreatCandidate | inferred | src/frontend/frontend.py:724`
- `n90 | boa:threat:no-headers | ThreatCandidate | inferred | src/frontend/frontend.py:62`
- `n91 | boa:threat:info-disclosure | ThreatCandidate | inferred | src/frontend/frontend.py:87`
- `n92 | boa:threat:message-spoofing | ThreatCandidate | inferred | src/frontend/frontend.py:175`
- `n93 | boa:threat:malformed-input | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:74`
- `n94 | boa:threat:write-flood | ThreatCandidate | inferred | src/accounts/contacts/contacts.py:93`
- `n95 | boa:threat:token-scope | ThreatCandidate | inferred | src/accounts/userservice/userservice.py:273`
- `n96 | boa:threat:field-binding | ThreatCandidate | inferred | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:137`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl1-001 | boa:actor:anonymous | INVOKES | boa:ep:frontend:GET:/ | inferred | MISSING`
- `boa:e:tl1-002 | boa:actor:anonymous | INVOKES | boa:ep:frontend:GET:/login | inferred | MISSING`
- `boa:e:tl1-003 | boa:actor:anonymous | INVOKES | boa:ep:frontend:POST:/login | inferred | MISSING`
- `boa:e:tl1-004 | boa:actor:anonymous | INVOKES | boa:ep:frontend:GET:/signup | inferred | MISSING`
- `boa:e:tl1-005 | boa:actor:anonymous | INVOKES | boa:ep:frontend:POST:/signup | inferred | MISSING`
- `boa:e:tl1-006 | boa:actor:anonymous | INVOKES | boa:ep:frontend:GET:/whereami | inferred | MISSING`
- `boa:e:tl1-007 | boa:actor:customer | INVOKES | boa:ep:frontend:GET:/home | inferred | MISSING`
- `boa:e:tl1-008 | boa:actor:customer | INVOKES | boa:ep:frontend:POST:/payment | inferred | MISSING`
- `boa:e:tl1-009 | boa:actor:customer | INVOKES | boa:ep:frontend:POST:/deposit | inferred | MISSING`
- `boa:e:tl1-010 | boa:actor:customer | INVOKES | boa:ep:frontend:POST:/logout | inferred | MISSING`
- `boa:e:tl1-011 | boa:actor:customer | INVOKES | boa:ep:frontend:GET:/consent | inferred | MISSING`
- `boa:e:tl1-012 | boa:actor:customer | INVOKES | boa:ep:frontend:POST:/consent | inferred | MISSING`
- `boa:e:tl1-013 | boa:actor:internal-service | INVOKES | boa:ep:userservice:POST:/users | extracted | src/frontend/frontend.py:685`
- `boa:e:tl1-014 | boa:actor:internal-service | INVOKES | boa:ep:userservice:POST:/login | extracted | src/frontend/frontend.py:469`
- `boa:e:tl1-015 | boa:actor:internal-service | INVOKES | boa:ep:contacts:GET:/contacts/{username} | extracted | src/frontend/frontend.py:133`
- `boa:e:tl1-016 | boa:actor:internal-service | INVOKES | boa:ep:contacts:POST:/contacts/{username} | extracted | src/frontend/frontend.py:385`
- `boa:e:tl1-017 | boa:actor:internal-service | INVOKES | boa:ep:balancereader:GET:/balances/{accountId} | extracted | src/frontend/frontend.py:121`
- `boa:e:tl1-018 | boa:actor:internal-service | INVOKES | boa:ep:transactionhistory:GET:/transactions/{accountId} | extracted | src/frontend/frontend.py:127`
- `boa:e:tl1-019 | boa:actor:internal-service | INVOKES | boa:ep:ledgerwriter:POST:/transactions | extracted | src/frontend/frontend.py:355`
- `boa:e:tl1-020 | boa:ep:frontend:GET:/ | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-021 | boa:ep:frontend:GET:/home | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-022 | boa:ep:frontend:GET:/login | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-023 | boa:ep:frontend:POST:/login | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-024 | boa:ep:frontend:GET:/signup | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-025 | boa:ep:frontend:POST:/signup | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-026 | boa:ep:frontend:POST:/logout | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-027 | boa:ep:frontend:POST:/payment | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-028 | boa:ep:frontend:POST:/deposit | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-029 | boa:ep:frontend:GET:/consent | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-030 | boa:ep:frontend:POST:/consent | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-031 | boa:ep:frontend:GET:/whereami | CROSSES | boa:boundary:browser-frontend | inferred | MISSING`
- `boa:e:tl1-032 | boa:ep:userservice:POST:/users | CROSSES | boa:boundary:service-service | extracted | src/frontend/frontend.py:685`
- `boa:e:tl1-033 | boa:ep:userservice:POST:/login | CROSSES | boa:boundary:service-service | extracted | src/frontend/frontend.py:469`
- `boa:e:tl1-034 | boa:ep:contacts:GET:/contacts/{username} | CROSSES | boa:boundary:service-service | extracted | src/frontend/frontend.py:133`
- `boa:e:tl1-035 | boa:ep:contacts:POST:/contacts/{username} | CROSSES | boa:boundary:service-service | extracted | src/frontend/frontend.py:385`
- `boa:e:tl1-036 | boa:ep:balancereader:GET:/balances/{accountId} | CROSSES | boa:boundary:service-service | extracted | src/frontend/frontend.py:121`
- `boa:e:tl1-037 | boa:ep:transactionhistory:GET:/transactions/{accountId} | CROSSES | boa:boundary:service-service | extracted | src/frontend/frontend.py:127`
- `boa:e:tl1-038 | boa:ep:ledgerwriter:POST:/transactions | CROSSES | boa:boundary:service-service | extracted | src/frontend/frontend.py:355`
- `boa:e:tl1-039 | boa:fn:frontend:frontend.create_app._auth_callback_helper | CROSSES | boa:boundary:frontend-oauth | extracted | src/frontend/frontend.py:612`
- `boa:e:tl1-040 | boa:fn:userservice:db.UserDb.get_user | CROSSES | boa:boundary:service-db | extracted | src/accounts/userservice/db.py:98`
- `boa:e:tl1-041 | boa:fn:contacts:db.ContactsDb.get_contacts | CROSSES | boa:boundary:service-db | extracted | src/accounts/contacts/db.py:74`
- `boa:e:tl1-042 | boa:fn:balancereader:TransactionRepository.findBalance(String,String) | CROSSES | boa:boundary:service-db | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/TransactionRepository.java:30`
- `boa:e:tl1-043 | boa:fn:userservice:db.UserDb.add_user | WRITES | boa:data:users | extracted | src/accounts/userservice/db.py:65`
- `boa:e:tl1-044 | boa:fn:userservice:db.UserDb.get_user | READS | boa:data:users | extracted | src/accounts/userservice/db.py:99`
- `boa:e:tl1-045 | boa:fn:userservice:db.UserDb.generate_accountid | READS | boa:data:users | extracted | src/accounts/userservice/db.py:79`
- `boa:e:tl1-046 | boa:fn:contacts:db.ContactsDb.add_contact | WRITES | boa:data:contacts | extracted | src/accounts/contacts/db.py:59`
- `boa:e:tl1-047 | boa:fn:contacts:db.ContactsDb.get_contacts | READS | boa:data:contacts | extracted | src/accounts/contacts/db.py:75`
- `boa:e:tl1-048 | boa:fn:ledgerwriter:LedgerWriterController.addTransaction(String,Transaction) | WRITES | boa:data:ledger | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:177`
- `boa:e:tl1-049 | boa:fn:balancereader:TransactionRepository.findBalance(String,String) | READS | boa:data:ledger | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/TransactionRepository.java:30`
- `boa:e:tl1-050 | boa:fn:transactionhistory:TransactionRepository.findForAccount(String,String,Pageable) | READS | boa:data:ledger | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionRepository.java:38`
- `boa:e:tl1-051 | boa:fn:userservice:userservice.create_app.login | READS | boa:data:jwt-private-key | extracted | src/accounts/userservice/userservice.py:281`
- `boa:e:tl1-052 | boa:fn:userservice:userservice.create_app.login | WRITES | boa:data:session-token | extracted | src/accounts/userservice/userservice.py:281`
- `boa:e:tl1-053 | boa:fn:frontend:frontend.create_app.verify_token | READS | boa:data:jwt-public-key | extracted | src/frontend/frontend.py:761`
- `boa:e:tl1-054 | boa:fn:frontend:frontend.create_app._generate_csrf_token | READS | boa:data:jwt-public-key | extracted | src/frontend/frontend.py:724`
- `boa:e:tl1-055 | boa:fn:frontend:frontend.create_app._auth_callback_helper | READS | boa:data:session-token | extracted | src/frontend/frontend.py:613`
- `boa:e:tl1-056 | boa:fn:userservice:userservice.create_app | READS | boa:data:db-credentials | extracted | src/accounts/userservice/userservice.py:325`
- `boa:e:tl1-100 | boa:ep:frontend:GET:/ | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-101 | boa:ep:frontend:GET:/ | ENFORCES | boa:control:jwt-verify | extracted | src/frontend/frontend.py:95`
- `boa:e:tl1-102 | boa:ep:frontend:GET:/ | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-103 | boa:ep:frontend:GET:/ | REQUIRES | boa:control:security-headers | inferred | MISSING`
- `boa:e:tl1-104 | boa:ep:frontend:GET:/home | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-105 | boa:ep:frontend:GET:/home | ENFORCES | boa:control:jwt-verify | extracted | src/frontend/frontend.py:105`
- `boa:e:tl1-106 | boa:ep:frontend:GET:/home | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-107 | boa:ep:frontend:GET:/home | REQUIRES | boa:control:security-headers | inferred | MISSING`
- `boa:e:tl1-108 | boa:ep:frontend:GET:/login | REQUIRES | boa:control:redirect-allowlist | inferred | MISSING`
- `boa:e:tl1-109 | boa:ep:frontend:GET:/login | ENFORCES | boa:control:redirect-allowlist | extracted | src/frontend/frontend.py:415`
- `boa:e:tl1-110 | boa:ep:frontend:GET:/login | REQUIRES | boa:control:oauth-client-id | inferred | MISSING`
- `boa:e:tl1-111 | boa:ep:frontend:GET:/login | ENFORCES | boa:control:oauth-client-id | extracted | src/frontend/frontend.py:410`
- `boa:e:tl1-112 | boa:ep:frontend:GET:/login | REQUIRES | boa:control:security-headers | inferred | MISSING`
- `boa:e:tl1-113 | boa:ep:frontend:POST:/login | REQUIRES | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-114 | boa:ep:frontend:POST:/login | ENFORCES | boa:control:rate-limit | extracted | src/frontend/frontend.py:469, src/accounts/userservice/userservice.py:250`
- `boa:e:tl1-115 | boa:ep:frontend:POST:/login | REQUIRES | boa:control:cookie-flags | inferred | MISSING`
- `boa:e:tl1-116 | boa:ep:frontend:POST:/login | ENFORCES | boa:control:cookie-flags | extracted | src/frontend/frontend.py:506`
- `boa:e:tl1-117 | boa:ep:frontend:POST:/login | REQUIRES | boa:control:redirect-allowlist | inferred | MISSING`
- `boa:e:tl1-118 | boa:ep:frontend:POST:/login | ENFORCES | boa:control:redirect-allowlist | extracted | src/frontend/frontend.py:482`
- `boa:e:tl1-119 | boa:ep:frontend:POST:/login | REQUIRES | boa:control:csrf | inferred | MISSING`
- `boa:e:tl1-120 | boa:ep:frontend:POST:/login | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-121 | boa:ep:frontend:GET:/signup | REQUIRES | boa:control:security-headers | inferred | MISSING`
- `boa:e:tl1-122 | boa:ep:frontend:POST:/signup | REQUIRES | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-123 | boa:ep:frontend:POST:/signup | ENFORCES | boa:control:rate-limit | extracted | src/frontend/frontend.py:685, src/accounts/userservice/userservice.py:150`
- `boa:e:tl1-124 | boa:ep:frontend:POST:/signup | REQUIRES | boa:control:input-validation | inferred | MISSING`
- `boa:e:tl1-125 | boa:ep:frontend:POST:/signup | ENFORCES | boa:control:input-validation | extracted | src/accounts/userservice/userservice.py:157`
- `boa:e:tl1-126 | boa:ep:frontend:POST:/signup | REQUIRES | boa:control:password-policy | inferred | MISSING`
- `boa:e:tl1-127 | boa:ep:frontend:POST:/signup | REQUIRES | boa:control:csrf | inferred | MISSING`
- `boa:e:tl1-128 | boa:ep:frontend:POST:/signup | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-129 | boa:ep:frontend:POST:/logout | REQUIRES | boa:control:csrf | inferred | MISSING`
- `boa:e:tl1-130 | boa:ep:frontend:POST:/logout | REQUIRES | boa:control:token-revocation | inferred | MISSING`
- `boa:e:tl1-131 | boa:ep:frontend:POST:/payment | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-132 | boa:ep:frontend:POST:/payment | ENFORCES | boa:control:jwt-verify | extracted | src/frontend/frontend.py:223`
- `boa:e:tl1-133 | boa:ep:frontend:POST:/payment | REQUIRES | boa:control:csrf | inferred | MISSING`
- `boa:e:tl1-134 | boa:ep:frontend:POST:/payment | ENFORCES | boa:control:csrf | extracted | src/frontend/frontend.py:227`
- `boa:e:tl1-135 | boa:ep:frontend:POST:/payment | REQUIRES | boa:control:atomic-funds | inferred | MISSING`
- `boa:e:tl1-136 | boa:ep:frontend:POST:/payment | REQUIRES | boa:control:durable-idempotency | inferred | MISSING`
- `boa:e:tl1-137 | boa:ep:frontend:POST:/payment | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-138 | boa:ep:frontend:POST:/deposit | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-139 | boa:ep:frontend:POST:/deposit | ENFORCES | boa:control:jwt-verify | extracted | src/frontend/frontend.py:291`
- `boa:e:tl1-140 | boa:ep:frontend:POST:/deposit | REQUIRES | boa:control:csrf | inferred | MISSING`
- `boa:e:tl1-141 | boa:ep:frontend:POST:/deposit | ENFORCES | boa:control:csrf | extracted | src/frontend/frontend.py:295`
- `boa:e:tl1-142 | boa:ep:frontend:POST:/deposit | REQUIRES | boa:control:deposit-authz | inferred | MISSING`
- `boa:e:tl1-143 | boa:ep:frontend:POST:/deposit | REQUIRES | boa:control:durable-idempotency | inferred | MISSING`
- `boa:e:tl1-144 | boa:ep:frontend:POST:/deposit | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-145 | boa:ep:frontend:GET:/consent | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-146 | boa:ep:frontend:GET:/consent | ENFORCES | boa:control:jwt-verify | extracted | src/frontend/frontend.py:536`
- `boa:e:tl1-147 | boa:ep:frontend:GET:/consent | REQUIRES | boa:control:redirect-allowlist | inferred | MISSING`
- `boa:e:tl1-148 | boa:ep:frontend:GET:/consent | ENFORCES | boa:control:redirect-allowlist | extracted | src/frontend/frontend.py:526`
- `boa:e:tl1-149 | boa:ep:frontend:GET:/consent | REQUIRES | boa:control:consent-record | inferred | MISSING`
- `boa:e:tl1-150 | boa:ep:frontend:GET:/consent | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-151 | boa:ep:frontend:GET:/consent | REQUIRES | boa:control:security-headers | inferred | MISSING`
- `boa:e:tl1-152 | boa:ep:frontend:POST:/consent | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-153 | boa:ep:frontend:POST:/consent | ENFORCES | boa:control:jwt-verify | extracted | src/frontend/frontend.py:569`
- `boa:e:tl1-154 | boa:ep:frontend:POST:/consent | REQUIRES | boa:control:csrf | inferred | MISSING`
- `boa:e:tl1-155 | boa:ep:frontend:POST:/consent | ENFORCES | boa:control:csrf | extracted | src/frontend/frontend.py:572`
- `boa:e:tl1-156 | boa:ep:frontend:POST:/consent | REQUIRES | boa:control:redirect-allowlist | inferred | MISSING`
- `boa:e:tl1-157 | boa:ep:frontend:POST:/consent | ENFORCES | boa:control:redirect-allowlist | extracted | src/frontend/frontend.py:579`
- `boa:e:tl1-158 | boa:ep:frontend:POST:/consent | REQUIRES | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-159 | boa:ep:frontend:GET:/whereami | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-160 | boa:ep:userservice:POST:/users | REQUIRES | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-161 | boa:ep:userservice:POST:/users | ENFORCES | boa:control:rate-limit | extracted | src/accounts/userservice/userservice.py:150`
- `boa:e:tl1-162 | boa:ep:userservice:POST:/users | REQUIRES | boa:control:input-validation | inferred | MISSING`
- `boa:e:tl1-163 | boa:ep:userservice:POST:/users | ENFORCES | boa:control:input-validation | extracted | src/accounts/userservice/userservice.py:156, src/accounts/userservice/userservice.py:224`
- `boa:e:tl1-164 | boa:ep:userservice:POST:/users | REQUIRES | boa:control:password-hash | inferred | MISSING`
- `boa:e:tl1-165 | boa:ep:userservice:POST:/users | ENFORCES | boa:control:password-hash | extracted | src/accounts/userservice/userservice.py:167`
- `boa:e:tl1-166 | boa:ep:userservice:POST:/users | REQUIRES | boa:control:password-policy | inferred | MISSING`
- `boa:e:tl1-167 | boa:ep:userservice:POST:/login | REQUIRES | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-168 | boa:ep:userservice:POST:/login | ENFORCES | boa:control:rate-limit | extracted | src/accounts/userservice/userservice.py:250`
- `boa:e:tl1-169 | boa:ep:userservice:POST:/login | REQUIRES | boa:control:password-hash | inferred | MISSING`
- `boa:e:tl1-170 | boa:ep:userservice:POST:/login | ENFORCES | boa:control:password-hash | extracted | src/accounts/userservice/userservice.py:261, src/accounts/userservice/userservice.py:266`
- `boa:e:tl1-171 | boa:ep:userservice:POST:/login | REQUIRES | boa:control:jwt-sign | inferred | MISSING`
- `boa:e:tl1-172 | boa:ep:userservice:POST:/login | ENFORCES | boa:control:jwt-sign | extracted | src/accounts/userservice/userservice.py:281`
- `boa:e:tl1-173 | boa:ep:contacts:GET:/contacts/{username} | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-174 | boa:ep:contacts:GET:/contacts/{username} | ENFORCES | boa:control:jwt-verify | extracted | src/accounts/contacts/contacts.py:77`
- `boa:e:tl1-175 | boa:ep:contacts:GET:/contacts/{username} | REQUIRES | boa:control:object-authz | inferred | MISSING`
- `boa:e:tl1-176 | boa:ep:contacts:GET:/contacts/{username} | ENFORCES | boa:control:object-authz | extracted | src/accounts/contacts/contacts.py:80`
- `boa:e:tl1-177 | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-178 | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:control:jwt-verify | extracted | src/accounts/contacts/contacts.py:112`
- `boa:e:tl1-179 | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:control:object-authz | inferred | MISSING`
- `boa:e:tl1-180 | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:control:object-authz | extracted | src/accounts/contacts/contacts.py:115`
- `boa:e:tl1-181 | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:control:input-validation | inferred | MISSING`
- `boa:e:tl1-182 | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:control:input-validation | extracted | src/accounts/contacts/contacts.py:121, src/accounts/contacts/contacts.py:160`
- `boa:e:tl1-183 | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-184 | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:control:audit | inferred | MISSING`
- `boa:e:tl1-185 | boa:ep:balancereader:GET:/balances/{accountId} | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-186 | boa:ep:balancereader:GET:/balances/{accountId} | ENFORCES | boa:control:jwt-verify | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:156`
- `boa:e:tl1-187 | boa:ep:balancereader:GET:/balances/{accountId} | REQUIRES | boa:control:object-authz | inferred | MISSING`
- `boa:e:tl1-188 | boa:ep:balancereader:GET:/balances/{accountId} | ENFORCES | boa:control:object-authz | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:158`
- `boa:e:tl1-189 | boa:ep:transactionhistory:GET:/transactions/{accountId} | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-190 | boa:ep:transactionhistory:GET:/transactions/{accountId} | ENFORCES | boa:control:jwt-verify | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175`
- `boa:e:tl1-191 | boa:ep:transactionhistory:GET:/transactions/{accountId} | REQUIRES | boa:control:object-authz | inferred | MISSING`
- `boa:e:tl1-192 | boa:ep:transactionhistory:GET:/transactions/{accountId} | ENFORCES | boa:control:object-authz | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:177`
- `boa:e:tl1-193 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-194 | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:control:jwt-verify | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:148`
- `boa:e:tl1-195 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:sender-binding | inferred | MISSING`
- `boa:e:tl1-196 | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:control:sender-binding | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:162, src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:86`
- `boa:e:tl1-197 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:input-validation | inferred | MISSING`
- `boa:e:tl1-198 | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:control:input-validation | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:74`
- `boa:e:tl1-199 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:balance-check | inferred | MISSING`
- `boa:e:tl1-200 | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:control:balance-check | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:168`
- `boa:e:tl1-201 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:uuid-dedupe | inferred | MISSING`
- `boa:e:tl1-202 | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:control:uuid-dedupe | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:155`
- `boa:e:tl1-203 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:append-only-ledger | inferred | MISSING`
- `boa:e:tl1-204 | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:control:append-only-ledger | extracted | src/ledger/ledger-db/initdb/0_init_tables.sql:28`
- `boa:e:tl1-205 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:atomic-funds | inferred | MISSING`
- `boa:e:tl1-206 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:deposit-authz | inferred | MISSING`
- `boa:e:tl1-207 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:durable-idempotency | inferred | MISSING`
- `boa:e:tl1-208 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:audit | inferred | MISSING`
- `boa:e:tl1-209 | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-300 | boa:threat:committed-signing-key | MITIGATED_BY | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-301 | boa:threat:unbacked-deposit | VIOLATES | boa:inv:funds-conserved | inferred | MISSING`
- `boa:e:tl1-302 | boa:threat:unbacked-deposit | MITIGATED_BY | boa:control:deposit-authz | inferred | MISSING`
- `boa:e:tl1-303 | boa:threat:double-spend | VIOLATES | boa:inv:funds-conserved | inferred | MISSING`
- `boa:e:tl1-304 | boa:threat:double-spend | MITIGATED_BY | boa:control:atomic-funds | inferred | MISSING`
- `boa:e:tl1-305 | boa:threat:cleartext | MITIGATED_BY | boa:control:tls | inferred | MISSING`
- `boa:e:tl1-306 | boa:threat:oauth-token-release | MITIGATED_BY | boa:control:consent-record | inferred | MISSING`
- `boa:e:tl1-307 | boa:threat:consent-bypass | MITIGATED_BY | boa:control:consent-record | inferred | MISSING`
- `boa:e:tl1-308 | boa:threat:duplicate-transaction | VIOLATES | boa:inv:once-only | inferred | MISSING`
- `boa:e:tl1-309 | boa:threat:duplicate-transaction | MITIGATED_BY | boa:control:durable-idempotency | inferred | MISSING`
- `boa:e:tl1-310 | boa:threat:no-revocation | MITIGATED_BY | boa:control:token-revocation | inferred | MISSING`
- `boa:e:tl1-311 | boa:threat:limiter-weakness | MITIGATED_BY | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-312 | boa:threat:login-csrf | MITIGATED_BY | boa:control:csrf | inferred | MISSING`
- `boa:e:tl1-313 | boa:threat:weak-password | MITIGATED_BY | boa:control:password-policy | inferred | MISSING`
- `boa:e:tl1-314 | boa:threat:no-audit | MITIGATED_BY | boa:control:audit | inferred | MISSING`
- `boa:e:tl1-315 | boa:threat:no-headers | MITIGATED_BY | boa:control:security-headers | inferred | MISSING`
- `boa:e:tl1-316 | boa:threat:write-flood | MITIGATED_BY | boa:control:rate-limit | inferred | MISSING`
- `boa:e:tl1-317 | boa:threat:info-disclosure | MITIGATED_BY | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:tl1-318 | boa:threat:malformed-input | MITIGATED_BY | boa:control:input-validation | inferred | MISSING`

## Threat candidates → actions in this PR

| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |
|---|---|---|---|---|---|
| HIGH | Pre-existing: JWT signing keypair committed to the repository | CWE-798 | Rotate the key, deliver it from a secret manager and remove it from the repository. Anyone holding it can forge a token for any account wherever it is deployed. | Deployed public key differs from the committed one; a token signed with the committed key is rejected; secret scan passes | Add secret scanning to CI; check history and iac/acm-multienv-cicd-anthos-autopilot/base/jwt-secret.yaml |
| HIGH | Pre-existing: any customer can create money via external-source transactions | CWE-862 | A non-local source routing number skips sender binding and balance check, with no amount limit and any destination account. Require an authorised funding source and bind the destination to the caller. | Test: transaction from an unverified external source is rejected; destination other than caller is rejected | Business-logic test against ledgerwriter directly, not only through the frontend |
| HIGH | Pre-existing: concurrent payments can overdraw | CWE-367 | The balance is read from another service's cache, then the row is inserted separately. Make check and insert atomic per sender against the ledger. | Parallel payments totalling more than the balance: only the covered ones succeed | Concurrency test with more than one replica and a delayed balancereader |
| HIGH | Pre-existing: credentials and session cookie over plain HTTP | CWE-319 | Base manifests expose port 80 with SCHEME=http, so the cookie has no Secure flag. Terminate TLS, redirect HTTP and set SCHEME=https. | HTTP request redirected; Set-Cookie has Secure; HSTS present | Verify the deployed overlay, see Q2 |
| HIGH | Pre-existing: shared demo password prefilled on the login page | CWE-798 | Disable demo data and default credentials outside demonstrations. | Login page HTML contains no password; demo accounts cannot sign in | Policy check on USE_DEMO_DATA and DEMO_LOGIN_PASSWORD per environment |
| HIGH | Pre-existing: default database passwords and no network policy | CWE-1392 | Any workload reaching the database service could read PII or insert ledger rows. Use secret-managed credentials, least-privilege roles and NetworkPolicy. | Connection from an unrelated pod fails; no password literal in manifests | IaC scan; mesh or cluster policy may exist outside the repository (Q3) |
| HIGH | Pre-existing: full session token sent to the OAuth client | CWE-522 | The client receives the customer's banking JWT, which also authorises payments. Issue a scoped, audience-bound code or token. Applies only when OAuth config is present. | Token received by the client is rejected by ledgerwriter and contacts | See Q4 |
| MEDIUM | Pre-existing: unsigned consent cookie releases token on GET | CWE-565 | consented=true is not bound to user or client, and GET /consent acts on it without CSRF check. POST /login also does not recheck client_id. Store consent server side. | Forged cookie or second user in the same browser still sees the consent form | OAuth flow test |
| MEDIUM | Pre-existing: duplicate check is optional, racy and per process | CWE-837 | Require the key, scope it to the account and enforce uniqueness in the database. Today it is a one-hour in-memory cache, shared across users. | Parallel and post-restart replays create one row | Also test a request with no uuid |
| MEDIUM | Pre-existing: stolen token stays valid after logout | CWE-613 | Logout only deletes cookies; the token lives for 3600 seconds. Decide on revocation or a shorter lifetime. | Replayed token after logout is rejected | See Q5 |
| MEDIUM | Pre-existing: rate limit is spoofable and allows targeted lockout | CWE-307 | The first X-Forwarded-For value is trusted, so direct callers choose their IP key. Ten failures lock any username for the window. State is per process. Trust only known proxies and share state. | Spoofed header does not reset the limit; lockout behaviour documented | Check what remote_addr the frontend sees behind the load balancer |
| MEDIUM | Pre-existing: login, signup and logout lack CSRF protection | CWE-352 | Add Origin check and pre-session CSRF token so a victim cannot be signed into an attacker's account or signed out. | Cross-origin form POST is rejected | DAST CSRF check |
| MEDIUM | Pre-existing: no password strength rule | CWE-521 | Set a server-side minimum length and breached-password check. The empty-field check at userservice.py:220 also accepts whitespace-only values. | One-character and whitespace-only passwords are rejected | See Q7 |
| MEDIUM | Pre-existing: SSN stored as plain text and signup data debug-logged | CWE-312 | Remove the full-request debug log (includes password and SSN) and decide on field encryption. The log emits only at debug level; manifests set info. | Debug run shows no password or SSN | Logging lint; see Q8 |
| MEDIUM | Pre-existing: service calls carry passwords and tokens over HTTP | CWE-319 | Enforce mutual TLS between services or confirm a mesh does. | Plaintext connection refused in the deployed cluster | See Q3 |
| MEDIUM | Pre-existing: money and payee changes are not attributable in logs | CWE-778 | Emit actor, operation, outcome, reference and time for accepted and denied requests, without tokens or raw account numbers. | Audit event present for success and denial | See Q9 |
| LOW | Pre-existing: CSRF key falls back to the public key | CWE-321 | Require a secret CSRF_SECRET; the base frontend manifest lines read show none. Forgery also needs the victim token. | Startup fails without the secret | Config policy check |
| LOW | Pre-existing: no browser security headers set by the app | CWE-1021 | Set frame-ancestors, CSP and HSTS. SameSite=Lax limits cross-site framing. | Response header test | An ingress may add headers |
| LOW | Pre-existing: unauthenticated cluster, pod and zone disclosure | CWE-200 | Restrict or remove. | Anonymous request is denied | See Q6 |
| LOW | Pre-existing: attacker-chosen page messages and backend error text | CWE-451 | Use message codes instead of the msg query text; do not return exception messages on 500 (LedgerWriterController.java:200). | Arbitrary msg text is not rendered | Template review |
| LOW | Pre-existing: malformed input can cause unhandled errors | CWE-20 | Null ledger fields, a bare Bearer header or non-string contact fields are not handled. Validate types and nulls first. | Fuzz cases return 400 or 401 | API fuzzing; behaviour inferred, not run |
| LOW | Pre-existing: no rate limit on ledger and contact writes | CWE-770 | Add per-account limits and a contact cap. | Burst returns 429 | Load test |
| LOW | Pre-existing: tokens carry no issuer or audience | CWE-345 | Add iss and aud and require them in every verifier. | Token with wrong audience is rejected | Related to the OAuth token release |
| LOW | Pre-existing: ledger entity bound directly from the request body | CWE-915 | Use a request DTO so a client cannot supply transactionId or timestamp. Effect on persistence not verified. | Request with transactionId is rejected or ignored and still stored once | Integration test with a real database |

## Control gaps (REQUIRES without ENFORCES)

- `boa:e:tl1-102`: `boa:ep:frontend:GET:/` → `boa:control:tls`. Served over HTTP in base manifests
- `boa:e:tl1-103`: `boa:ep:frontend:GET:/` → `boa:control:security-headers`. None set in app
- `boa:e:tl1-106`: `boa:ep:frontend:GET:/home` → `boa:control:tls`. Served over HTTP
- `boa:e:tl1-107`: `boa:ep:frontend:GET:/home` → `boa:control:security-headers`. None set
- `boa:e:tl1-112`: `boa:ep:frontend:GET:/login` → `boa:control:security-headers`. None set
- `boa:e:tl1-119`: `boa:ep:frontend:POST:/login` → `boa:control:csrf`. No check in handler
- `boa:e:tl1-120`: `boa:ep:frontend:POST:/login` → `boa:control:tls`. Password over HTTP
- `boa:e:tl1-121`: `boa:ep:frontend:GET:/signup` → `boa:control:security-headers`. None set
- `boa:e:tl1-126`: `boa:ep:frontend:POST:/signup` → `boa:control:password-policy`. No rule
- `boa:e:tl1-127`: `boa:ep:frontend:POST:/signup` → `boa:control:csrf`. No check in handler
- `boa:e:tl1-128`: `boa:ep:frontend:POST:/signup` → `boa:control:tls`. PII over HTTP
- `boa:e:tl1-129`: `boa:ep:frontend:POST:/logout` → `boa:control:csrf`. No check in handler
- `boa:e:tl1-130`: `boa:ep:frontend:POST:/logout` → `boa:control:token-revocation`. Cookie deletion only
- `boa:e:tl1-135`: `boa:ep:frontend:POST:/payment` → `boa:control:atomic-funds`. Downstream check is not atomic
- `boa:e:tl1-136`: `boa:ep:frontend:POST:/payment` → `boa:control:durable-idempotency`. In-memory only
- `boa:e:tl1-137`: `boa:ep:frontend:POST:/payment` → `boa:control:tls`. HTTP
- `boa:e:tl1-142`: `boa:ep:frontend:POST:/deposit` → `boa:control:deposit-authz`. External source never verified
- `boa:e:tl1-143`: `boa:ep:frontend:POST:/deposit` → `boa:control:durable-idempotency`. In-memory only
- `boa:e:tl1-144`: `boa:ep:frontend:POST:/deposit` → `boa:control:tls`. HTTP
- `boa:e:tl1-149`: `boa:ep:frontend:GET:/consent` → `boa:control:consent-record`. Client cookie only
- `boa:e:tl1-150`: `boa:ep:frontend:GET:/consent` → `boa:control:tls`. HTTP
- `boa:e:tl1-151`: `boa:ep:frontend:GET:/consent` → `boa:control:security-headers`. None set
- `boa:e:tl1-158`: `boa:ep:frontend:POST:/consent` → `boa:control:tls`. HTTP
- `boa:e:tl1-159`: `boa:ep:frontend:GET:/whereami` → `boa:control:jwt-verify`. No authentication; need depends on Q6
- `boa:e:tl1-166`: `boa:ep:userservice:POST:/users` → `boa:control:password-policy`. No rule
- `boa:e:tl1-183`: `boa:ep:contacts:POST:/contacts/{username}` → `boa:control:rate-limit`. None
- `boa:e:tl1-184`: `boa:ep:contacts:POST:/contacts/{username}` → `boa:control:audit`. Generic log line only
- `boa:e:tl1-205`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:control:atomic-funds`. Check then insert
- `boa:e:tl1-206`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:control:deposit-authz`. Non-local source unchecked
- `boa:e:tl1-207`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:control:durable-idempotency`. In-memory optional key
- `boa:e:tl1-208`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:control:audit`. No actor or reference logged
- `boa:e:tl1-209`: `boa:ep:ledgerwriter:POST:/transactions` → `boa:control:rate-limit`. None

## Open questions (UNKNOWN)

| ID | Question | Why unknown | Owner |
|---|---|---|---|
| Q1 | What must authorise an incoming external credit, and what amount limits apply? | No rule in source; domain pack covers only history export | Payments owner |
| Q2 | Which overlay is deployed, and does its ingress enforce TLS and replace demo settings and keys? | Production overlays were not read | Platform owner |
| Q3 | Is there mesh mutual TLS or network policy outside this repository? | No NetworkPolicy or PeerAuthentication kind found in the source search | Platform owner |
| Q4 | Is the OAuth client flow enabled anywhere, and what may that client do? | Config map is optional | Identity owner |
| Q5 | What session lifetime and revocation does the bank require? | Undecided policy | Security owner |
| Q6 | Should /whereami be public? | Undecided policy | Application owner |
| Q7 | What password and MFA policy applies? | Undecided policy | Security owner |
| Q8 | What protection and retention apply to SSN and other PII? | Undecided policy | Privacy owner |
| Q9 | Which events must be audited and for how long? | Undecided policy | Audit owner |
| Q10 | May a customer add any account as a contact, or must the payee be verified? | Only format, self and duplicate checks exist | Payments owner |

## Domain rules applied

- none

Coverage: read 15 paths. 19 non-probe endpoints assessed. 14 health, readiness and version probes judged low risk and not assessed individually: frontend /version /ready; userservice /version /ready; contacts /version /ready; ledgerwriter /version /ready; balancereader /version /ready /healthy; transactionhistory /version /ready /healthy. Static review only, nothing run. Not read: frontend static JavaScript, ledger readers and caches, balancereader and transactionhistory verifier generators (verify calls read in controllers), accounts schema and seed data, most overlays, iac, CI, load generator. Dependencies and known advisories not assessed. REQUIRES edges are proposed expectations, not approved policy. The base edge file was read only through its first 207 of 281 lines.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
