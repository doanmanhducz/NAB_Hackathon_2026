# Threat model · revision `boa-f86183a-c2`

> Generated from `graph/*.jsonl` by `atlas_writer.py`. Do not edit. Agents read the JSONL and `indexes/`.
> source `f86183a9952882d77c8ed30f8e48f051ec585c51` · parent `boa-f86183a-c1` · status `DRAFT: security layer from proposal boa-threat-landscape-p1 merged by the demo single writer without owner review`

**24 threat candidates** (HIGH 6, MEDIUM 11, LOW 7) · **28 controls** (20 read in code) · **31 control gaps** · **8 open questions**. Model-written records are candidates until an owner approves them.

## By service

| Service | Endpoints | Controls enforced | Control gaps | Threats |
|---|---|---|---|---|
| balancereader | 4 | 2 | 1 | 3 |
| contacts | 4 | 3 | 2 | 4 |
| frontend | 14 | 14 | 22 | 16 |
| ledgerwriter | 3 | 6 | 3 | 12 |
| transactionhistory | 4 | 2 | 1 | 2 |
| userservice | 4 | 5 | 2 | 7 |

## Map per service: endpoints and their controls

Solid arrow = ENFORCES (the control is applied on this request path today). Dashed red = REQUIRES with no ENFORCES: a control gap. Probes (version, ready, healthy, whereami) are left out. Keys below each diagram give the stable IDs.

### balancereader

```mermaid
flowchart LR
  n1["Endpoint: GET /balances/ accountId"]
  n2["Control: Path account equals token acct claim"]
  n3["Control: Java RS256 token verification"]
  n4["Control: Required: caller workload restriction, mTLS or…"]
  n1 -->|tl-f-13-acc ENFORCES| n2
  n1 -->|tl-f-13-jwt ENFORCES| n3
  n1 -.->|tl-r-13-svc REQUIRES| n4
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 new
  class n3 new
  class n4 new
  linkStyle 2 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:balancereader:GET:/balances/{accountId} | Endpoint | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:147`
- `n2 | boa:ctl:account-claim-match | Control | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:158`
- `n3 | boa:ctl:java-jwt-verify | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/JWTVerifierGenerator.java:61`
- `n4 | boa:ctl:required:service-authn | Control | inferred | atlas threat model`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl-f-13-acc | boa:ep:balancereader:GET:/balances/{accountId} | ENFORCES | boa:ctl:account-claim-match | extracted | MISSING`
- `boa:e:tl-f-13-jwt | boa:ep:balancereader:GET:/balances/{accountId} | ENFORCES | boa:ctl:java-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-13-svc | boa:ep:balancereader:GET:/balances/{accountId} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`

### contacts

```mermaid
flowchart LR
  n1["Endpoint: GET /contacts/ username"]
  n2["Endpoint: POST /contacts/ username"]
  n3["Control: Contact field validation and sanitising"]
  n4["Control: Contacts RS256 token verification"]
  n5["Control: Required: caller workload restriction, mTLS or…"]
  n6["Control: Path username equals token user claim"]
  n1 -->|tl-f-16-jwt ENFORCES| n4
  n1 -->|tl-f-16-usr ENFORCES| n6
  n2 -->|tl-f-17-jwt ENFORCES| n4
  n2 -->|tl-f-17-usr ENFORCES| n6
  n2 -->|tl-f-17-val ENFORCES| n3
  n1 -.->|tl-r-16-svc REQUIRES| n5
  n2 -.->|tl-r-17-svc REQUIRES| n5
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 ctx
  class n3 new
  class n4 new
  class n5 new
  class n6 new
  linkStyle 5 stroke:#B3261E,stroke-width:2px
  linkStyle 6 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:contacts:GET:/contacts/{username} | Endpoint | extracted | src/accounts/contacts/contacts.py:64`
- `n2 | boa:ep:contacts:POST:/contacts/{username} | Endpoint | extracted | src/accounts/contacts/contacts.py:93`
- `n3 | boa:ctl:contact-validation | Control | extracted | src/accounts/contacts/contacts.py:151`
- `n4 | boa:ctl:py-jwt-verify | Control | extracted | src/accounts/contacts/contacts.py:77`
- `n5 | boa:ctl:required:service-authn | Control | inferred | atlas threat model`
- `n6 | boa:ctl:username-claim-match | Control | extracted | src/accounts/contacts/contacts.py:80`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl-f-16-jwt | boa:ep:contacts:GET:/contacts/{username} | ENFORCES | boa:ctl:py-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-16-usr | boa:ep:contacts:GET:/contacts/{username} | ENFORCES | boa:ctl:username-claim-match | extracted | MISSING`
- `boa:e:tl-f-17-jwt | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:ctl:py-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-17-usr | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:ctl:username-claim-match | extracted | MISSING`
- `boa:e:tl-f-17-val | boa:ep:contacts:POST:/contacts/{username} | ENFORCES | boa:ctl:contact-validation | extracted | MISSING`
- `boa:e:tl-r-16-svc | boa:ep:contacts:GET:/contacts/{username} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-17-svc | boa:ep:contacts:POST:/contacts/{username} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`

### frontend

```mermaid
flowchart LR
  n1["Endpoint: GET /"]
  n2["Endpoint: GET /consent"]
  n3["Endpoint: GET /home"]
  n4["Endpoint: GET /login"]
  n5["Endpoint: GET /signup"]
  n6["Endpoint: GET /whereami"]
  n7["Endpoint: POST /consent"]
  n8["Endpoint: POST /deposit"]
  n9["Endpoint: POST /login"]
  n10["Endpoint: POST /logout"]
  n11["Endpoint: POST /payment"]
  n12["Endpoint: POST /signup"]
  n13["Control: Path account equals token acct claim"]
  n14["Control: Balance check before save (not atomic)"]
  n15["Control: bcrypt password hashing"]
  n16["Control: HttpOnly, SameSite=Lax token cookie (Secure on…"]
  n17["Control: CSRF token and Origin check"]
  n18["Control: Frontend RS256 token verification"]
  n19["Control: OAuth client_id check"]
  n20["Control: Exact OAuth redirect_uri match"]
  n21["Control: Per IP and username login limiter (in memory)"]
  n22["Control: Required: atomic balance reservation and durab…"]
  n23["Control: Required: restrict diagnostic data (not found)"]
  n24["Control: Required: proof of authority for external-sour…"]
  n25["Control: Required: anti-framing headers (not found)"]
  n26["Control: Required: server-recorded consent and scoped O…"]
  n27["Control: Required: TLS at the public edge (not found)"]
  n28["Control: Required: server-side session revocation (not …"]
  n29["Control: Local sender must be the token account"]
  n30["Control: Per IP signup limiter (in memory)"]
  n31["Control: Signup field validation and sanitising"]
  n32["Control: Account format, self-send and positive amount …"]
  n33["Control: Path username equals token user claim"]
  n1 -->|tl-f-01-ver ENFORCES| n18
  n3 -->|tl-f-02-acc ENFORCES| n13
  n3 -->|tl-f-02-usr ENFORCES| n33
  n3 -->|tl-f-02-ver ENFORCES| n18
  n4 -->|tl-f-03-cli ENFORCES| n19
  n4 -->|tl-f-03-red ENFORCES| n20
  n2 -->|tl-f-05-red ENFORCES| n20
  n2 -->|tl-f-05-ver ENFORCES| n18
  n7 -->|tl-f-06-csr ENFORCES| n17
  n7 -->|tl-f-06-red ENFORCES| n20
  n7 -->|tl-f-06-ver ENFORCES| n18
  n8 -->|tl-f-08-csr ENFORCES| n17
  n8 -->|tl-f-08-val ENFORCES| n32
  n8 -->|tl-f-08-ver ENFORCES| n18
  n11 -->|tl-f-09-bal ENFORCES| n14
  n11 -->|tl-f-09-csr ENFORCES| n17
  n11 -->|tl-f-09-snd ENFORCES| n29
  n11 -->|tl-f-09-val ENFORCES| n32
  n11 -->|tl-f-09-ver ENFORCES| n18
  n9 -->|tl-f-10-cks ENFORCES| n16
  n9 -->|tl-f-10-lrl ENFORCES| n21
  n9 -->|tl-f-10-pwd ENFORCES| n15
  n9 -->|tl-f-10-red ENFORCES| n20
  n12 -->|tl-f-12-pwd ENFORCES| n15
  n12 -->|tl-f-12-srl ENFORCES| n30
  n12 -->|tl-f-12-val ENFORCES| n31
  n1 -.->|tl-r-01-tls REQUIRES| n27
  n3 -.->|tl-r-02-tls REQUIRES| n27
  n4 -.->|tl-r-03-tls REQUIRES| n27
  n5 -.->|tl-r-04-tls REQUIRES| n27
  n2 -.->|tl-r-05-con REQUIRES| n26
  n2 -.->|tl-r-05-frm REQUIRES| n25
  n2 -.->|tl-r-05-tls REQUIRES| n27
  n7 -.->|tl-r-06-con REQUIRES| n26
  n7 -.->|tl-r-06-tls REQUIRES| n27
  n6 -.->|tl-r-07-dia REQUIRES| n23
  n8 -.->|tl-r-08-atm REQUIRES| n22
  n8 -.->|tl-r-08-ext REQUIRES| n24
  n8 -.->|tl-r-08-tls REQUIRES| n27
  n11 -.->|tl-r-09-atm REQUIRES| n22
  n11 -.->|tl-r-09-tls REQUIRES| n27
  n9 -.->|tl-r-10-csr REQUIRES| n17
  n9 -.->|tl-r-10-tls REQUIRES| n27
  n10 -.->|tl-r-11-csr REQUIRES| n17
  n10 -.->|tl-r-11-rev REQUIRES| n28
  n10 -.->|tl-r-11-tls REQUIRES| n27
  n12 -.->|tl-r-12-csr REQUIRES| n17
  n12 -.->|tl-r-12-tls REQUIRES| n27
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
  linkStyle 26 stroke:#B3261E,stroke-width:2px
  linkStyle 27 stroke:#B3261E,stroke-width:2px
  linkStyle 28 stroke:#B3261E,stroke-width:2px
  linkStyle 29 stroke:#B3261E,stroke-width:2px
  linkStyle 30 stroke:#B3261E,stroke-width:2px
  linkStyle 31 stroke:#B3261E,stroke-width:2px
  linkStyle 32 stroke:#B3261E,stroke-width:2px
  linkStyle 33 stroke:#B3261E,stroke-width:2px
  linkStyle 34 stroke:#B3261E,stroke-width:2px
  linkStyle 35 stroke:#B3261E,stroke-width:2px
  linkStyle 36 stroke:#B3261E,stroke-width:2px
  linkStyle 37 stroke:#B3261E,stroke-width:2px
  linkStyle 38 stroke:#B3261E,stroke-width:2px
  linkStyle 39 stroke:#B3261E,stroke-width:2px
  linkStyle 40 stroke:#B3261E,stroke-width:2px
  linkStyle 41 stroke:#B3261E,stroke-width:2px
  linkStyle 42 stroke:#B3261E,stroke-width:2px
  linkStyle 43 stroke:#B3261E,stroke-width:2px
  linkStyle 44 stroke:#B3261E,stroke-width:2px
  linkStyle 45 stroke:#B3261E,stroke-width:2px
  linkStyle 46 stroke:#B3261E,stroke-width:2px
  linkStyle 47 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:frontend:GET:/ | Endpoint | extracted | src/frontend/frontend.py:89`
- `n2 | boa:ep:frontend:GET:/consent | Endpoint | extracted | src/frontend/frontend.py:518`
- `n3 | boa:ep:frontend:GET:/home | Endpoint | extracted | src/frontend/frontend.py:99`
- `n4 | boa:ep:frontend:GET:/login | Endpoint | extracted | src/frontend/frontend.py:394`
- `n5 | boa:ep:frontend:GET:/signup | Endpoint | extracted | src/frontend/frontend.py:651`
- `n6 | boa:ep:frontend:GET:/whereami | Endpoint | extracted | src/frontend/frontend.py:81`
- `n7 | boa:ep:frontend:POST:/consent | Endpoint | extracted | src/frontend/frontend.py:563`
- `n8 | boa:ep:frontend:POST:/deposit | Endpoint | extracted | src/frontend/frontend.py:280`
- `n9 | boa:ep:frontend:POST:/login | Endpoint | extracted | src/frontend/frontend.py:452`
- `n10 | boa:ep:frontend:POST:/logout | Endpoint | extracted | src/frontend/frontend.py:702`
- `n11 | boa:ep:frontend:POST:/payment | Endpoint | extracted | src/frontend/frontend.py:212`
- `n12 | boa:ep:frontend:POST:/signup | Endpoint | extracted | src/frontend/frontend.py:672`
- `n13 | boa:ctl:account-claim-match | Control | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:158`
- `n14 | boa:ctl:balance-check | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:165`
- `n15 | boa:ctl:bcrypt | Control | extracted | src/accounts/userservice/userservice.py:167`
- `n16 | boa:ctl:fe-cookie-flags | Control | extracted | src/frontend/frontend.py:503`
- `n17 | boa:ctl:fe-csrf | Control | extracted | src/frontend/frontend.py:727`
- `n18 | boa:ctl:fe-jwt-verify | Control | extracted | src/frontend/frontend.py:751`
- `n19 | boa:ctl:fe-oauth-client-id | Control | extracted | src/frontend/frontend.py:410`
- `n20 | boa:ctl:fe-redirect-allowlist | Control | extracted | src/frontend/frontend.py:715`
- `n21 | boa:ctl:login-ratelimit | Control | extracted | src/accounts/userservice/userservice.py:250`
- `n22 | boa:ctl:required:atomic-funds | Control | inferred | atlas threat model`
- `n23 | boa:ctl:required:diagnostic-restriction | Control | inferred | atlas threat model`
- `n24 | boa:ctl:required:external-funding-authz | Control | inferred | atlas threat model`
- `n25 | boa:ctl:required:frame-protection | Control | inferred | atlas threat model`
- `n26 | boa:ctl:required:scoped-consent | Control | inferred | atlas threat model`
- `n27 | boa:ctl:required:tls | Control | inferred | atlas threat model`
- `n28 | boa:ctl:required:token-revocation | Control | inferred | atlas threat model`
- `n29 | boa:ctl:sender-authz | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:86`
- `n30 | boa:ctl:signup-ratelimit | Control | extracted | src/accounts/userservice/userservice.py:150`
- `n31 | boa:ctl:signup-validation | Control | extracted | src/accounts/userservice/userservice.py:202`
- `n32 | boa:ctl:txn-validation | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:74`
- `n33 | boa:ctl:username-claim-match | Control | extracted | src/accounts/contacts/contacts.py:80`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl-f-01-ver | boa:ep:frontend:GET:/ | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-02-acc | boa:ep:frontend:GET:/home | ENFORCES | boa:ctl:account-claim-match | extracted | MISSING`
- `boa:e:tl-f-02-usr | boa:ep:frontend:GET:/home | ENFORCES | boa:ctl:username-claim-match | extracted | MISSING`
- `boa:e:tl-f-02-ver | boa:ep:frontend:GET:/home | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-03-cli | boa:ep:frontend:GET:/login | ENFORCES | boa:ctl:fe-oauth-client-id | extracted | MISSING`
- `boa:e:tl-f-03-red | boa:ep:frontend:GET:/login | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-f-05-red | boa:ep:frontend:GET:/consent | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-f-05-ver | boa:ep:frontend:GET:/consent | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-06-csr | boa:ep:frontend:POST:/consent | ENFORCES | boa:ctl:fe-csrf | extracted | MISSING`
- `boa:e:tl-f-06-red | boa:ep:frontend:POST:/consent | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-f-06-ver | boa:ep:frontend:POST:/consent | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-08-csr | boa:ep:frontend:POST:/deposit | ENFORCES | boa:ctl:fe-csrf | extracted | MISSING`
- `boa:e:tl-f-08-val | boa:ep:frontend:POST:/deposit | ENFORCES | boa:ctl:txn-validation | extracted | MISSING`
- `boa:e:tl-f-08-ver | boa:ep:frontend:POST:/deposit | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-09-bal | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:balance-check | extracted | MISSING`
- `boa:e:tl-f-09-csr | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:fe-csrf | extracted | MISSING`
- `boa:e:tl-f-09-snd | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:sender-authz | extracted | MISSING`
- `boa:e:tl-f-09-val | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:txn-validation | extracted | MISSING`
- `boa:e:tl-f-09-ver | boa:ep:frontend:POST:/payment | ENFORCES | boa:ctl:fe-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-10-cks | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:fe-cookie-flags | extracted | MISSING`
- `boa:e:tl-f-10-lrl | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:login-ratelimit | extracted | MISSING`
- `boa:e:tl-f-10-pwd | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-f-10-red | boa:ep:frontend:POST:/login | ENFORCES | boa:ctl:fe-redirect-allowlist | extracted | MISSING`
- `boa:e:tl-f-12-pwd | boa:ep:frontend:POST:/signup | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-f-12-srl | boa:ep:frontend:POST:/signup | ENFORCES | boa:ctl:signup-ratelimit | extracted | MISSING`
- `boa:e:tl-f-12-val | boa:ep:frontend:POST:/signup | ENFORCES | boa:ctl:signup-validation | extracted | MISSING`
- `boa:e:tl-r-01-tls | boa:ep:frontend:GET:/ | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-02-tls | boa:ep:frontend:GET:/home | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-03-tls | boa:ep:frontend:GET:/login | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-04-tls | boa:ep:frontend:GET:/signup | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-05-con | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:required:scoped-consent | inferred | MISSING`
- `boa:e:tl-r-05-frm | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:required:frame-protection | inferred | MISSING`
- `boa:e:tl-r-05-tls | boa:ep:frontend:GET:/consent | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-06-con | boa:ep:frontend:POST:/consent | REQUIRES | boa:ctl:required:scoped-consent | inferred | MISSING`
- `boa:e:tl-r-06-tls | boa:ep:frontend:POST:/consent | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-07-dia | boa:ep:frontend:GET:/whereami | REQUIRES | boa:ctl:required:diagnostic-restriction | inferred | MISSING`
- `boa:e:tl-r-08-atm | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-r-08-ext | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:required:external-funding-authz | inferred | MISSING`
- `boa:e:tl-r-08-tls | boa:ep:frontend:POST:/deposit | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-09-atm | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-r-09-tls | boa:ep:frontend:POST:/payment | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-10-csr | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-r-10-tls | boa:ep:frontend:POST:/login | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-11-csr | boa:ep:frontend:POST:/logout | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-r-11-rev | boa:ep:frontend:POST:/logout | REQUIRES | boa:ctl:required:token-revocation | inferred | MISSING`
- `boa:e:tl-r-11-tls | boa:ep:frontend:POST:/logout | REQUIRES | boa:ctl:required:tls | inferred | MISSING`
- `boa:e:tl-r-12-csr | boa:ep:frontend:POST:/signup | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:tl-r-12-tls | boa:ep:frontend:POST:/signup | REQUIRES | boa:ctl:required:tls | inferred | MISSING`

### ledgerwriter

```mermaid
flowchart LR
  n1["Endpoint: POST /transactions"]
  n2["Control: DB rules block update and delete"]
  n3["Control: Balance check before save (not atomic)"]
  n4["Control: Java RS256 token verification"]
  n5["Control: Required: atomic balance reservation and durab…"]
  n6["Control: Required: proof of authority for external-sour…"]
  n7["Control: Required: caller workload restriction, mTLS or…"]
  n8["Control: Local sender must be the token account"]
  n9["Control: Account format, self-send and positive amount …"]
  n10["Control: Optional in-memory uuid dedup, 1 hour"]
  n1 -->|tl-f-15-aol ENFORCES| n2
  n1 -->|tl-f-15-bal ENFORCES| n3
  n1 -->|tl-f-15-dup ENFORCES| n10
  n1 -->|tl-f-15-jwt ENFORCES| n4
  n1 -->|tl-f-15-snd ENFORCES| n8
  n1 -->|tl-f-15-val ENFORCES| n9
  n1 -.->|tl-r-15-atm REQUIRES| n5
  n1 -.->|tl-r-15-ext REQUIRES| n6
  n1 -.->|tl-r-15-svc REQUIRES| n7
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 new
  class n3 new
  class n4 new
  class n5 new
  class n6 new
  class n7 new
  class n8 new
  class n9 new
  class n10 new
  linkStyle 6 stroke:#B3261E,stroke-width:2px
  linkStyle 7 stroke:#B3261E,stroke-width:2px
  linkStyle 8 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:ledgerwriter:POST:/transactions | Endpoint | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:133`
- `n2 | boa:ctl:append-only-ledger | Control | extracted | src/ledger/ledger-db/initdb/0_init_tables.sql:28`
- `n3 | boa:ctl:balance-check | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:165`
- `n4 | boa:ctl:java-jwt-verify | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/JWTVerifierGenerator.java:61`
- `n5 | boa:ctl:required:atomic-funds | Control | inferred | atlas threat model`
- `n6 | boa:ctl:required:external-funding-authz | Control | inferred | atlas threat model`
- `n7 | boa:ctl:required:service-authn | Control | inferred | atlas threat model`
- `n8 | boa:ctl:sender-authz | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:86`
- `n9 | boa:ctl:txn-validation | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/TransactionValidator.java:74`
- `n10 | boa:ctl:uuid-dedup | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/LedgerWriterController.java:155`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl-f-15-aol | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:append-only-ledger | extracted | MISSING`
- `boa:e:tl-f-15-bal | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:balance-check | extracted | MISSING`
- `boa:e:tl-f-15-dup | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:uuid-dedup | extracted | MISSING`
- `boa:e:tl-f-15-jwt | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:java-jwt-verify | extracted | MISSING`
- `boa:e:tl-f-15-snd | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:sender-authz | extracted | MISSING`
- `boa:e:tl-f-15-val | boa:ep:ledgerwriter:POST:/transactions | ENFORCES | boa:ctl:txn-validation | extracted | MISSING`
- `boa:e:tl-r-15-atm | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:required:atomic-funds | inferred | MISSING`
- `boa:e:tl-r-15-ext | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:required:external-funding-authz | inferred | MISSING`
- `boa:e:tl-r-15-svc | boa:ep:ledgerwriter:POST:/transactions | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`

### transactionhistory

```mermaid
flowchart LR
  n1["Endpoint: GET /transactions/ accountId"]
  n2["Control: Path account equals token acct claim"]
  n3["Control: Java RS256 token verification"]
  n4["Control: Required: caller workload restriction, mTLS or…"]
  n1 -->|tl-f-14-acc ENFORCES| n2
  n1 -->|tl-f-14-jwt ENFORCES| n3
  n1 -.->|tl-r-14-svc REQUIRES| n4
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 new
  class n3 new
  class n4 new
  linkStyle 2 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:transactionhistory:GET:/transactions/{accountId} | Endpoint | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n2 | boa:ctl:account-claim-match | Control | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:158`
- `n3 | boa:ctl:java-jwt-verify | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/JWTVerifierGenerator.java:61`
- `n4 | boa:ctl:required:service-authn | Control | inferred | atlas threat model`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl-f-14-acc | boa:ep:transactionhistory:GET:/transactions/{accountId} | ENFORCES | boa:ctl:account-claim-match | extracted | MISSING`
- `boa:e:tl-f-14-jwt | boa:ep:transactionhistory:GET:/transactions/{accountId} | ENFORCES | boa:ctl:java-jwt-verify | extracted | MISSING`
- `boa:e:tl-r-14-svc | boa:ep:transactionhistory:GET:/transactions/{accountId} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`

### userservice

```mermaid
flowchart LR
  n1["Endpoint: POST /login"]
  n2["Endpoint: POST /users"]
  n3["Control: bcrypt password hashing"]
  n4["Control: RS256 signed token with expiry"]
  n5["Control: Per IP and username login limiter (in memory)"]
  n6["Control: Required: caller workload restriction, mTLS or…"]
  n7["Control: Per IP signup limiter (in memory)"]
  n8["Control: Signup field validation and sanitising"]
  n1 -->|tl-f-18-iss ENFORCES| n4
  n1 -->|tl-f-18-lrl ENFORCES| n5
  n1 -->|tl-f-18-pwd ENFORCES| n3
  n2 -->|tl-f-19-pwd ENFORCES| n3
  n2 -->|tl-f-19-srl ENFORCES| n7
  n2 -->|tl-f-19-val ENFORCES| n8
  n1 -.->|tl-r-18-svc REQUIRES| n6
  n2 -.->|tl-r-19-svc REQUIRES| n6
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 ctx
  class n3 new
  class n4 new
  class n5 new
  class n6 new
  class n7 new
  class n8 new
  linkStyle 6 stroke:#B3261E,stroke-width:2px
  linkStyle 7 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:ep:userservice:POST:/login | Endpoint | extracted | src/accounts/userservice/userservice.py:230`
- `n2 | boa:ep:userservice:POST:/users | Endpoint | extracted | src/accounts/userservice/userservice.py:128`
- `n3 | boa:ctl:bcrypt | Control | extracted | src/accounts/userservice/userservice.py:167`
- `n4 | boa:ctl:jwt-issue | Control | extracted | src/accounts/userservice/userservice.py:272`
- `n5 | boa:ctl:login-ratelimit | Control | extracted | src/accounts/userservice/userservice.py:250`
- `n6 | boa:ctl:required:service-authn | Control | inferred | atlas threat model`
- `n7 | boa:ctl:signup-ratelimit | Control | extracted | src/accounts/userservice/userservice.py:150`
- `n8 | boa:ctl:signup-validation | Control | extracted | src/accounts/userservice/userservice.py:202`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:tl-f-18-iss | boa:ep:userservice:POST:/login | ENFORCES | boa:ctl:jwt-issue | extracted | MISSING`
- `boa:e:tl-f-18-lrl | boa:ep:userservice:POST:/login | ENFORCES | boa:ctl:login-ratelimit | extracted | MISSING`
- `boa:e:tl-f-18-pwd | boa:ep:userservice:POST:/login | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-f-19-pwd | boa:ep:userservice:POST:/users | ENFORCES | boa:ctl:bcrypt | extracted | MISSING`
- `boa:e:tl-f-19-srl | boa:ep:userservice:POST:/users | ENFORCES | boa:ctl:signup-ratelimit | extracted | MISSING`
- `boa:e:tl-f-19-val | boa:ep:userservice:POST:/users | ENFORCES | boa:ctl:signup-validation | extracted | MISSING`
- `boa:e:tl-r-18-svc | boa:ep:userservice:POST:/login | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:tl-r-19-svc | boa:ep:userservice:POST:/users | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`


## Threats

| Severity | Threat | CWE | Affects | Action | Evidence a reviewer should see |
|---|---|---|---|---|---|
| HIGH | Pre-existing: committed JWT signing key lets anyone forge any customer | CWE-321 | GET /balances/{accountId}, GET /transactions/{accountId}, POST /transactions, GET /contacts/{username}, POST /contacts/{username}, GET /home, POST /payment | Remove the key pair from the repo (extras/jwt/jwt-secret.yaml, and check the iac and cloudsql copies), generate per deployment, rotate anything deployed with it | Secret scan is clean; a token signed with the old key gets 401 |
| HIGH | Pre-existing: weak database passwords committed in manifests | CWE-798 | POST /transactions, POST /users, POST /contacts/{username} | Use a secret manager and unique passwords (ledger-db.yaml:18, accounts-db.yaml:19); restrict DB reachability | No literal password in manifests; other pods cannot connect |
| HIGH | Pre-existing: OAuth client receives the full session JWT; consent is an unbound cookie | CWE-522 | GET /consent, POST /consent, GET /login | Issue a code exchanged for a scoped, audience-bound token; record consent per user and client; check client_id on /consent | Client token is rejected by ledgerwriter; consent of one user is not reused |
| HIGH | Pre-existing: concurrent payments can pass the same balance check | CWE-367 | POST /transactions, POST /payment | Check and write atomically in the ledger database | Parallel payments exceeding the balance yield only covered successes |
| HIGH | Pre-existing: public frontend serves credentials, SSN and session over HTTP | CWE-319 | POST /login, POST /signup, GET /home, POST /payment | Terminate TLS at the edge, set SCHEME=https, add HSTS | HTTP redirects to HTTPS; token cookie has Secure |
| HIGH | Pre-existing: a signed-in customer can credit accounts from an unverified external source | CWE-345 | POST /deposit, POST /transactions | Require a trusted funding source or restrict deposits; require the local recipient to be the caller for external-source credits | External-source credit to another account is rejected |
| MEDIUM | Pre-existing: login, signup and logout have no CSRF check | CWE-352 | POST /login, POST /signup, POST /logout | Add pre-session CSRF tokens and Origin checks | Cross-origin form post is rejected |
| MEDIUM | Pre-existing: demo account credentials are configured and prefilled on the login page | CWE-798 | GET /login, POST /login | Disable demo data and prefill outside demos (config.yaml:39-42, login.html:73) | Production render has an empty password field and no seed users |
| MEDIUM | Pre-existing: backends accept any reachable caller; X-Forwarded-For is trusted for rate limits | CWE-348 | POST /login, POST /users, POST /transactions | Restrict callers by network policy or mesh identity; trust XFF only from the frontend | Foreign pod is refused |
| MEDIUM | Pre-existing: anyone can lock a known username; limiter state is per process and the IP may be shared | CWE-645 | POST /login, POST /login | Combine username and source for throttling, use shared state, verify the real client IP | Victim can still sign in from another source during an attack |
| MEDIUM | Pre-existing: success and denial logs do not identify actor or account | CWE-778 | POST /transactions, GET /balances/{accountId}, GET /transactions/{accountId} | Add structured security events with opaque actor and request references | Denied request produces an attributable event without secrets |
| MEDIUM | Pre-existing: a copied token stays valid for up to an hour after logout | CWE-613 | POST /logout, POST /transactions | Add revocation or short lifetimes with renewal | Replayed token after logout is rejected |
| MEDIUM | Pre-existing: SSN and PII written without application-level protection | CWE-312 | POST /users | Decide need for SSN; encrypt or tokenise | Stored column is not readable |
| MEDIUM | Pre-existing: debug logging writes the whole signup form, including password and SSN | CWE-532 | POST /users, POST /contacts/{username} | Never log request bodies (userservice.py:203, contacts.py:153, 175) | Debug-level test log has no password or SSN |
| MEDIUM | Pre-existing: duplicate transactions when uuid is absent, concurrent, after restart or on another replica | CWE-837 | POST /transactions, POST /payment, POST /deposit | Require an idempotency key, scope it to the account, enforce by a database unique constraint | Parallel same-key requests give one row |
| MEDIUM | Pre-existing: id-order polling may skip late commits, leaving a cached balance wrong | CWE-362 | GET /balances/{accountId}, POST /transactions | Do not authorise spending from the cache; use an ordered change feed | Out-of-order commit test keeps the balance correct |
| MEDIUM | Pre-existing: any non-empty password is accepted | CWE-521 | POST /users, POST /signup | Apply a length and breached-password rule | One-character password is rejected |
| LOW | Pre-existing: no anti-framing header seen on consent | CWE-1021 | GET /consent | Set frame-ancestors | Response header test |
| LOW | Pre-existing: request may set transactionId and get success without a new row | CWE-915 | POST /transactions | Use a request DTO without id or timestamp | Supplied id is ignored or rejected |
| LOW | Pre-existing: CSRF HMAC key falls back to the public key | CWE-321 | POST /payment, POST /deposit, POST /consent | Require a random CSRF_SECRET | Startup fails without it |
| LOW | Pre-existing: /whereami discloses cluster, pod and zone without authentication | CWE-200 | GET /whereami | Remove or restrict | Public request is denied |
| LOW | Pre-existing: missing or wrongly typed fields can raise unhandled errors | CWE-20 | POST /contacts/{username}, POST /transactions, POST /payment | Validate types and nulls before use, including is_external | Malformed requests return 400 and write nothing |
| LOW | Pre-existing: backend error text and any msg query value are shown to users | CWE-209 | GET /home, GET /login, POST /transactions | Use fixed message codes; return generic 500 bodies (LedgerWriterController.java:200) | Arbitrary msg is not rendered |
| LOW | Pre-existing: signup response differs for an existing username | CWE-204 | POST /users | Accept the risk explicitly or make responses uniform | Recorded decision |

## Endpoints: controls and gaps

| Endpoint | Enforced | Required but not enforced | Threats |
|---|---|---|---|
| `balancereader:GET:/balances/{accountId}` | Path account equals token acct claim, Java RS256 token verification | Required: caller workload restriction, mTLS or network policy (not found in code or manifests read) | 3 |
| `contacts:GET:/contacts/{username}` | Contacts RS256 token verification, Path username equals token user claim | Required: caller workload restriction, mTLS or network policy (not found in code or manifests read) | 1 |
| `contacts:POST:/contacts/{username}` | Contact field validation and sanitising, Contacts RS256 token verification, Path username equals token user claim | Required: caller workload restriction, mTLS or network policy (not found in code or manifests read) | 4 |
| `frontend:GET:/` | Frontend RS256 token verification | Required: TLS at the public edge (not found) | 0 |
| `frontend:GET:/consent` | Frontend RS256 token verification, Exact OAuth redirect_uri match | Required: anti-framing headers (not found), Required: server-recorded consent and scoped OAuth token (not found), Required: TLS at the public edge (not found) | 2 |
| `frontend:GET:/home` | Path account equals token acct claim, Frontend RS256 token verification, Path username equals token user claim | Required: TLS at the public edge (not found) | 3 |
| `frontend:GET:/login` | OAuth client_id check, Exact OAuth redirect_uri match | Required: TLS at the public edge (not found) | 3 |
| `frontend:GET:/signup` | - | Required: TLS at the public edge (not found) | 0 |
| `frontend:GET:/whereami` | - | Required: restrict diagnostic data (not found) | 1 |
| `frontend:POST:/consent` | CSRF token and Origin check, Frontend RS256 token verification, Exact OAuth redirect_uri match | Required: server-recorded consent and scoped OAuth token (not found), Required: TLS at the public edge (not found) | 2 |
| `frontend:POST:/deposit` | CSRF token and Origin check, Frontend RS256 token verification, Account format, self-send and positive amount checks | Required: atomic balance reservation and durable idempotency (not found), Required: proof of authority for external-source funds (not found), Required: TLS at the public edge (not found) | 3 |
| `frontend:POST:/login` | bcrypt password hashing, HttpOnly, SameSite=Lax token cookie (Secure only on https), Exact OAuth redirect_uri match, Per IP and username login limiter (in memory) | CSRF token and Origin check, Required: TLS at the public edge (not found) | 4 |
| `frontend:POST:/logout` | - | CSRF token and Origin check, Required: TLS at the public edge (not found), Required: server-side session revocation (not found) | 2 |
| `frontend:POST:/payment` | Balance check before save (not atomic), CSRF token and Origin check, Frontend RS256 token verification, Local sender must be the token account, Account format, self-send and positive amount checks | Required: atomic balance reservation and durable idempotency (not found), Required: TLS at the public edge (not found) | 6 |
| `frontend:POST:/signup` | bcrypt password hashing, Per IP signup limiter (in memory), Signup field validation and sanitising | CSRF token and Origin check, Required: TLS at the public edge (not found) | 3 |
| `ledgerwriter:POST:/transactions` | DB rules block update and delete, Balance check before save (not atomic), Java RS256 token verification, Local sender must be the token account, Account format, self-send and positive amount checks, Optional in-memory uuid dedup, 1 hour | Required: atomic balance reservation and durable idempotency (not found), Required: proof of authority for external-source funds (not found), Required: caller workload restriction, mTLS or network policy (not found in code or manifests read) | 12 |
| `transactionhistory:GET:/transactions/{accountId}` | Path account equals token acct claim, Java RS256 token verification | Required: caller workload restriction, mTLS or network policy (not found in code or manifests read) | 2 |
| `userservice:POST:/login` | bcrypt password hashing, RS256 signed token with expiry, Per IP and username login limiter (in memory) | Required: caller workload restriction, mTLS or network policy (not found in code or manifests read) | 2 |
| `userservice:POST:/users` | bcrypt password hashing, Per IP signup limiter (in memory), Signup field validation and sanitising | Required: caller workload restriction, mTLS or network policy (not found in code or manifests read) | 6 |

## Open questions (UNKNOWN)

| ID | Question | Owner |
|---|---|---|
| Q1 | Are customer-initiated external deposits, with no proof from the source bank, intended? | domain owner |
| Q2 | Which deployment is in scope (demo only or production-like), and does it use the committed JWT secret, http and demo data? | platform owner |
| Q3 | What session lifetime and revocation are required? | security owner |
| Q4 | What password and lockout policy applies? | security owner |
| Q5 | What must be audited and retained, and may SSN be stored? | compliance owner |
| Q6 | May diagnostic routes be public? | platform owner |
| Q7 | Is service-to-service traffic restricted or encrypted by a mesh or network policy, including database connections? | platform owner |
| Q8 | Are transfer limits or payment rate limits required? | domain owner |

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
