# ATLAS proposal · Export transaction history

> Generated from `transaction-history-export-p1.json` by `atlas_map.py`. Do not edit. Agents read the JSON.
> proposal `transaction-history-export-p1` · status `proposed` · parent `boa-f86183a-c2` · source `f86183a9952882d77c8ed30f8e48f051ec585c51` · +30 nodes, +61 edges, -0 nodes, -0 edges

A customer requests a CSV export for one of their own accounts over a date range of up to the last 30 days. It is generated asynchronously. Three new routes request, check status and download.

Grey = parent revision context · blue = proposed · red = threat candidate · dashed red edge = required control not enforced.

```mermaid
flowchart LR
  n1["Actor: Signed-in customer"]
  n2["Boundary: Frontend to backend services"]
  n3["Control: Path account equals token acct claim"]
  n4["Control: CSRF token and Origin check"]
  n5["Control: Java RS256 token verification"]
  n6["Control: Required: caller workload restriction, mTLS or…"]
  n7["DataAsset: Transaction ledger (financial)"]
  n8["Service: transactionhistory"]
  n9["ThreatCandidate: Committed signing key allows token forgery"]
  n10["ThreatCandidate: Token valid after logout"]
  n11["ThreatCandidate: OAuth client receives full session token"]
  n12["ThreatCandidate: Credentials and session over HTTP"]
  n13["Endpoint: transactionhistory:POST:/exports"]
  n14["Endpoint: transactionhistory:GET:/exports/ jobId"]
  n15["Endpoint: transactionhistory:GET:/exports/ jobId /file"]
  n16["Function: transactionhistory:ExportProcessor"]
  n17["DataAsset: export-job"]
  n18["DataAsset: export-file"]
  n19["State: export:requested"]
  n20["State: export:ready"]
  n21["State: export:failed"]
  n22["Invariant: H1"]
  n23["Invariant: H2"]
  n24["Invariant: H3"]
  n25["Invariant: H4"]
  n26["Control: required:current-ownership"]
  n27["Control: required:export-requester-binding"]
  n28["Control: required:export-state-guard"]
  n29["Control: required:export-idempotency"]
  n30["Control: required:export-audit"]
  n31["Control: required:export-limits"]
  n32["Control: required:account-routing-filter"]
  n33["Control: required:csv-neutralization"]
  n34["ThreatCandidate: export-object-access"]
  n35["ThreatCandidate: export-stale-ownership"]
  n36["ThreatCandidate: export-routing-leak"]
  n37["ThreatCandidate: export-file-exposure"]
  n38["ThreatCandidate: export-state-race"]
  n39["ThreatCandidate: export-exhaustion"]
  n40["ThreatCandidate: export-audit-gap"]
  n41["ThreatCandidate: export-csrf"]
  n42["ThreatCandidate: export-csv-injection"]
  n8 -->|exp-p1-01 EXPOSES| n13
  n8 -->|exp-p1-02 EXPOSES| n14
  n8 -->|exp-p1-03 EXPOSES| n15
  n1 -->|exp-p1-04 INVOKES| n13
  n1 -->|exp-p1-05 INVOKES| n14
  n1 -->|exp-p1-06 INVOKES| n15
  n13 -->|exp-p1-07 CROSSES| n2
  n14 -->|exp-p1-08 CROSSES| n2
  n15 -->|exp-p1-09 CROSSES| n2
  n13 -->|exp-p1-10 WRITES| n17
  n14 -->|exp-p1-11 READS| n17
  n15 -->|exp-p1-12 READS| n18
  n16 -->|exp-p1-13 READS| n7
  n16 -->|exp-p1-14 WRITES| n18
  n16 -->|exp-p1-15 WRITES| n17
  n19 -->|exp-p1-16 TRANSITIONS_TO| n20
  n19 -->|exp-p1-17 TRANSITIONS_TO| n21
  n15 -->|exp-p1-18 SUBJECT_TO| n22
  n16 -->|exp-p1-19 SUBJECT_TO| n23
  n13 -->|exp-p1-20 SUBJECT_TO| n24
  n13 -->|exp-p1-21 SUBJECT_TO| n25
  n15 -->|exp-p1-22 SUBJECT_TO| n25
  n13 -->|exp-p1-23 SUBJECT_TO| n22
  n13 -.->|exp-p1-30 REQUIRES| n5
  n13 -.->|exp-p1-31 REQUIRES| n3
  n13 -.->|exp-p1-32 REQUIRES| n26
  n13 -.->|exp-p1-33 REQUIRES| n29
  n13 -.->|exp-p1-34 REQUIRES| n31
  n13 -.->|exp-p1-35 REQUIRES| n30
  n13 -.->|exp-p1-36 REQUIRES| n4
  n13 -.->|exp-p1-37 REQUIRES| n6
  n14 -.->|exp-p1-40 REQUIRES| n5
  n14 -.->|exp-p1-41 REQUIRES| n3
  n14 -.->|exp-p1-42 REQUIRES| n26
  n14 -.->|exp-p1-43 REQUIRES| n27
  n14 -.->|exp-p1-44 REQUIRES| n30
  n14 -.->|exp-p1-45 REQUIRES| n6
  n15 -.->|exp-p1-50 REQUIRES| n5
  n15 -.->|exp-p1-51 REQUIRES| n3
  n15 -.->|exp-p1-52 REQUIRES| n26
  n15 -.->|exp-p1-53 REQUIRES| n27
  n15 -.->|exp-p1-54 REQUIRES| n28
  n15 -.->|exp-p1-55 REQUIRES| n30
  n15 -.->|exp-p1-56 REQUIRES| n6
  n16 -.->|exp-p1-60 REQUIRES| n28
  n16 -.->|exp-p1-61 REQUIRES| n32
  n16 -.->|exp-p1-62 REQUIRES| n33
  n34 -->|exp-p1-70 MITIGATED_BY| n27
  n35 -->|exp-p1-71 VIOLATES| n22
  n36 -->|exp-p1-72 MITIGATED_BY| n32
  n37 -->|exp-p1-73 VIOLATES| n22
  n38 -->|exp-p1-74 MITIGATED_BY| n29
  n38 -->|exp-p1-75 MITIGATED_BY| n28
  n39 -->|exp-p1-76 MITIGATED_BY| n31
  n40 -->|exp-p1-77 VIOLATES| n25
  n41 -->|exp-p1-78 MITIGATED_BY| n4
  n42 -->|exp-p1-79 MITIGATED_BY| n33
  n9 -->|exp-p1-80 HAS_EFFECT| n18
  n12 -->|exp-p1-81 HAS_EFFECT| n18
  n11 -->|exp-p1-82 HAS_EFFECT| n18
  n10 -->|exp-p1-83 HAS_EFFECT| n18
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
  class n9 threat
  class n10 threat
  class n11 threat
  class n12 threat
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
  class n34 threat
  class n35 threat
  class n36 threat
  class n37 threat
  class n38 threat
  class n39 threat
  class n40 threat
  class n41 threat
  class n42 threat
  linkStyle 23 stroke:#B3261E,stroke-width:2px
  linkStyle 24 stroke:#B3261E,stroke-width:2px
  linkStyle 25 stroke:#B3261E,stroke-width:2px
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
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:actor:customer | Actor | inferred | atlas threat model`
- `n2 | boa:bnd:frontend-backend | Boundary | extracted | src/frontend/frontend.py:792`
- `n3 | boa:ctl:account-claim-match | Control | extracted | src/ledger/balancereader/src/main/java/anthos/samples/bankofanthos/balancereader/BalanceReaderController.java:158`
- `n4 | boa:ctl:fe-csrf | Control | extracted | src/frontend/frontend.py:727`
- `n5 | boa:ctl:java-jwt-verify | Control | extracted | src/ledger/ledgerwriter/src/main/java/anthos/samples/bankofanthos/ledgerwriter/JWTVerifierGenerator.java:61`
- `n6 | boa:ctl:required:service-authn | Control | inferred | atlas threat model`
- `n7 | boa:data:ledger | DataAsset | extracted | src/ledger/ledger-db/initdb/0_init_tables.sql:15`
- `n8 | boa:svc:transactionhistory | Service | inferred | inferred: source directory layout`
- `n9 | boa:thr:committed-jwt-key | ThreatCandidate | extracted | extras/jwt/jwt-secret.yaml:23`
- `n10 | boa:thr:no-revocation | ThreatCandidate | extracted | src/frontend/frontend.py:711`
- `n11 | boa:thr:oauth-full-token | ThreatCandidate | extracted | src/frontend/frontend.py:613`
- `n12 | boa:thr:plaintext-http | ThreatCandidate | extracted | kubernetes-manifests/frontend.yaml:73`
- `n13 | boa:ep:transactionhistory:POST:/exports | Endpoint | inferred | requirement.md; path name is a design assumption`
- `n14 | boa:ep:transactionhistory:GET:/exports/{jobId} | Endpoint | inferred | requirement.md`
- `n15 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | Endpoint | inferred | requirement.md`
- `n16 | boa:fn:transactionhistory:ExportProcessor | Function | inferred | requirement.md; H2`
- `n17 | boa:data:export-job | DataAsset | inferred | H2, H3`
- `n18 | boa:data:export-file | DataAsset | inferred | requirement.md`
- `n19 | boa:state:export:requested | State | declared | H2`
- `n20 | boa:state:export:ready | State | declared | H2`
- `n21 | boa:state:export:failed | State | declared | H2`
- `n22 | boa:inv:H1 | Invariant | declared | H v0.1`
- `n23 | boa:inv:H2 | Invariant | declared | H v0.1`
- `n24 | boa:inv:H3 | Invariant | declared | H v0.1`
- `n25 | boa:inv:H4 | Invariant | declared | H v0.1`
- `n26 | boa:ctl:required:current-ownership | Control | declared | H1`
- `n27 | boa:ctl:required:export-requester-binding | Control | declared | H1`
- `n28 | boa:ctl:required:export-state-guard | Control | declared | H2`
- `n29 | boa:ctl:required:export-idempotency | Control | declared | H3`
- `n30 | boa:ctl:required:export-audit | Control | declared | H4`
- `n31 | boa:ctl:required:export-limits | Control | inferred | atlas threat model`
- `n32 | boa:ctl:required:account-routing-filter | Control | inferred | atlas threat model`
- `n33 | boa:ctl:required:csv-neutralization | Control | inferred | atlas threat model`
- `n34 | boa:thr:export-object-access | ThreatCandidate | inferred | atlas threat model`
- `n35 | boa:thr:export-stale-ownership | ThreatCandidate | inferred | atlas threat model`
- `n36 | boa:thr:export-routing-leak | ThreatCandidate | inferred | atlas threat model`
- `n37 | boa:thr:export-file-exposure | ThreatCandidate | inferred | atlas threat model`
- `n38 | boa:thr:export-state-race | ThreatCandidate | inferred | atlas threat model`
- `n39 | boa:thr:export-exhaustion | ThreatCandidate | inferred | atlas threat model`
- `n40 | boa:thr:export-audit-gap | ThreatCandidate | inferred | atlas threat model`
- `n41 | boa:thr:export-csrf | ThreatCandidate | inferred | atlas threat model`
- `n42 | boa:thr:export-csv-injection | ThreatCandidate | inferred | atlas threat model`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:exp-p1-01 | boa:svc:transactionhistory | EXPOSES | boa:ep:transactionhistory:POST:/exports | inferred | MISSING`
- `boa:e:exp-p1-02 | boa:svc:transactionhistory | EXPOSES | boa:ep:transactionhistory:GET:/exports/{jobId} | inferred | MISSING`
- `boa:e:exp-p1-03 | boa:svc:transactionhistory | EXPOSES | boa:ep:transactionhistory:GET:/exports/{jobId}/file | inferred | MISSING`
- `boa:e:exp-p1-04 | boa:actor:customer | INVOKES | boa:ep:transactionhistory:POST:/exports | inferred | MISSING`
- `boa:e:exp-p1-05 | boa:actor:customer | INVOKES | boa:ep:transactionhistory:GET:/exports/{jobId} | inferred | MISSING`
- `boa:e:exp-p1-06 | boa:actor:customer | INVOKES | boa:ep:transactionhistory:GET:/exports/{jobId}/file | inferred | MISSING`
- `boa:e:exp-p1-07 | boa:ep:transactionhistory:POST:/exports | CROSSES | boa:bnd:frontend-backend | inferred | MISSING`
- `boa:e:exp-p1-08 | boa:ep:transactionhistory:GET:/exports/{jobId} | CROSSES | boa:bnd:frontend-backend | inferred | MISSING`
- `boa:e:exp-p1-09 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | CROSSES | boa:bnd:frontend-backend | inferred | MISSING`
- `boa:e:exp-p1-10 | boa:ep:transactionhistory:POST:/exports | WRITES | boa:data:export-job | inferred | MISSING`
- `boa:e:exp-p1-11 | boa:ep:transactionhistory:GET:/exports/{jobId} | READS | boa:data:export-job | inferred | MISSING`
- `boa:e:exp-p1-12 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | READS | boa:data:export-file | inferred | MISSING`
- `boa:e:exp-p1-13 | boa:fn:transactionhistory:ExportProcessor | READS | boa:data:ledger | inferred | MISSING`
- `boa:e:exp-p1-14 | boa:fn:transactionhistory:ExportProcessor | WRITES | boa:data:export-file | inferred | MISSING`
- `boa:e:exp-p1-15 | boa:fn:transactionhistory:ExportProcessor | WRITES | boa:data:export-job | inferred | MISSING`
- `boa:e:exp-p1-16 | boa:state:export:requested | TRANSITIONS_TO | boa:state:export:ready | declared | MISSING`
- `boa:e:exp-p1-17 | boa:state:export:requested | TRANSITIONS_TO | boa:state:export:failed | declared | MISSING`
- `boa:e:exp-p1-18 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | SUBJECT_TO | boa:inv:H1 | declared | MISSING`
- `boa:e:exp-p1-19 | boa:fn:transactionhistory:ExportProcessor | SUBJECT_TO | boa:inv:H2 | declared | MISSING`
- `boa:e:exp-p1-20 | boa:ep:transactionhistory:POST:/exports | SUBJECT_TO | boa:inv:H3 | declared | MISSING`
- `boa:e:exp-p1-21 | boa:ep:transactionhistory:POST:/exports | SUBJECT_TO | boa:inv:H4 | declared | MISSING`
- `boa:e:exp-p1-22 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | SUBJECT_TO | boa:inv:H4 | declared | MISSING`
- `boa:e:exp-p1-23 | boa:ep:transactionhistory:POST:/exports | SUBJECT_TO | boa:inv:H1 | declared | MISSING`
- `boa:e:exp-p1-30 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:java-jwt-verify | inferred | MISSING`
- `boa:e:exp-p1-31 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:account-claim-match | inferred | MISSING`
- `boa:e:exp-p1-32 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:required:current-ownership | declared | MISSING`
- `boa:e:exp-p1-33 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:required:export-idempotency | declared | MISSING`
- `boa:e:exp-p1-34 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:required:export-limits | inferred | MISSING`
- `boa:e:exp-p1-35 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:required:export-audit | declared | MISSING`
- `boa:e:exp-p1-36 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:exp-p1-37 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:exp-p1-40 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:ctl:java-jwt-verify | inferred | MISSING`
- `boa:e:exp-p1-41 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:ctl:account-claim-match | inferred | MISSING`
- `boa:e:exp-p1-42 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:ctl:required:current-ownership | inferred | MISSING`
- `boa:e:exp-p1-43 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:ctl:required:export-requester-binding | inferred | MISSING`
- `boa:e:exp-p1-44 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:ctl:required:export-audit | inferred | MISSING`
- `boa:e:exp-p1-45 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:exp-p1-50 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | REQUIRES | boa:ctl:java-jwt-verify | inferred | MISSING`
- `boa:e:exp-p1-51 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | REQUIRES | boa:ctl:account-claim-match | inferred | MISSING`
- `boa:e:exp-p1-52 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | REQUIRES | boa:ctl:required:current-ownership | declared | MISSING`
- `boa:e:exp-p1-53 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | REQUIRES | boa:ctl:required:export-requester-binding | declared | MISSING`
- `boa:e:exp-p1-54 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | REQUIRES | boa:ctl:required:export-state-guard | declared | MISSING`
- `boa:e:exp-p1-55 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | REQUIRES | boa:ctl:required:export-audit | declared | MISSING`
- `boa:e:exp-p1-56 | boa:ep:transactionhistory:GET:/exports/{jobId}/file | REQUIRES | boa:ctl:required:service-authn | inferred | MISSING`
- `boa:e:exp-p1-60 | boa:fn:transactionhistory:ExportProcessor | REQUIRES | boa:ctl:required:export-state-guard | declared | MISSING`
- `boa:e:exp-p1-61 | boa:fn:transactionhistory:ExportProcessor | REQUIRES | boa:ctl:required:account-routing-filter | inferred | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionRepository.java:38`
- `boa:e:exp-p1-62 | boa:fn:transactionhistory:ExportProcessor | REQUIRES | boa:ctl:required:csv-neutralization | inferred | MISSING`
- `boa:e:exp-p1-70 | boa:thr:export-object-access | MITIGATED_BY | boa:ctl:required:export-requester-binding | inferred | MISSING`
- `boa:e:exp-p1-71 | boa:thr:export-stale-ownership | VIOLATES | boa:inv:H1 | inferred | MISSING`
- `boa:e:exp-p1-72 | boa:thr:export-routing-leak | MITIGATED_BY | boa:ctl:required:account-routing-filter | inferred | MISSING`
- `boa:e:exp-p1-73 | boa:thr:export-file-exposure | VIOLATES | boa:inv:H1 | inferred | MISSING`
- `boa:e:exp-p1-74 | boa:thr:export-state-race | MITIGATED_BY | boa:ctl:required:export-idempotency | inferred | MISSING`
- `boa:e:exp-p1-75 | boa:thr:export-state-race | MITIGATED_BY | boa:ctl:required:export-state-guard | inferred | MISSING`
- `boa:e:exp-p1-76 | boa:thr:export-exhaustion | MITIGATED_BY | boa:ctl:required:export-limits | inferred | MISSING`
- `boa:e:exp-p1-77 | boa:thr:export-audit-gap | VIOLATES | boa:inv:H4 | inferred | MISSING`
- `boa:e:exp-p1-78 | boa:thr:export-csrf | MITIGATED_BY | boa:ctl:fe-csrf | inferred | MISSING`
- `boa:e:exp-p1-79 | boa:thr:export-csv-injection | MITIGATED_BY | boa:ctl:required:csv-neutralization | inferred | MISSING`
- `boa:e:exp-p1-80 | boa:thr:committed-jwt-key | HAS_EFFECT | boa:data:export-file | inferred | MISSING`
- `boa:e:exp-p1-81 | boa:thr:plaintext-http | HAS_EFFECT | boa:data:export-file | inferred | MISSING`
- `boa:e:exp-p1-82 | boa:thr:oauth-full-token | HAS_EFFECT | boa:data:export-file | inferred | MISSING`
- `boa:e:exp-p1-83 | boa:thr:no-revocation | HAS_EFFECT | boa:data:export-file | inferred | MISSING`

## Threat candidates → actions in this PR

| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |
|---|---|---|---|---|---|
| HIGH | Another customer reads a job or file by its ID, or requests another account | CWE-639 | Verify JWT; match requested and stored account to acct claim; match stored requester to user claim; unguessable IDs; identical response for unknown and foreign jobs | Two-customer tests on all three routes, asserting no write and no content | DAST authorization test |
| HIGH | A token claim up to its lifetime old is treated as current ownership | CWE-613 | Look up current ownership from an authoritative source at request and at delivery; fail closed; resolve Q1 | Change ownership after ready while keeping the old token: neither old nor new owner can download |  |
| MEDIUM | Query by account number alone includes rows of a same-numbered external account | CWE-863 | Filter on account and local routing number on both sides, with date bounds grouped outside the OR | Repository test with a same-numbered foreign-routing account and out-of-range rows |  |
| MEDIUM | Stored or cached CSV is reachable outside the authorized route | CWE-922 | No public or signed URL or static path; stream only after checks; server-generated name; Cache-Control no-store, attachment, nosniff | Header assertions and a review of storage access |  |
| MEDIUM | Concurrent repeats or workers create duplicate jobs, overwrite a job or expose a partial file | CWE-362 | Durable unique constraint on customer, account, key; compare-and-set from requested; publish file before ready | Concurrent same-key test, different-range conflict test, terminal-state test across two replicas |  |
| MEDIUM | Unbounded jobs or rows exhaust the service or ledger database | CWE-770 | Validate range server side; bounded queue and concurrency; per-customer quota; paged reads; limit values are Q5 | Rejected range and over-quota tests writing no job |  |
| MEDIUM | Decisions are not attributable, or logs leak account numbers, tokens or content | CWE-778 | Structured event: operation, outcome, opaque reference, time, for accept and deny; no raw account number (CWE-532) | Log capture test for accept and deny |  |
| MEDIUM | Cross-site request creates exports using the session cookie | CWE-352 | Call _verify_csrf on the frontend POST route | Missing and wrong token tests creating no job |  |
| LOW | Spreadsheet formula execution from a CSV cell | CWE-1236 | Emit a fixed column set through a CSV library and neutralize text cells starting with = + - @ tab or CR | Unit test with hostile cell values |  |

## Control gaps (REQUIRES without ENFORCES)

- `boa:e:exp-p1-30`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:java-jwt-verify`. not built; reuse
- `boa:e:exp-p1-31`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:account-claim-match`. not built; reuse
- `boa:e:exp-p1-32`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:required:current-ownership`. no current-ownership lookup confirmed
- `boa:e:exp-p1-33`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:required:export-idempotency`. new
- `boa:e:exp-p1-34`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:required:export-limits`. new
- `boa:e:exp-p1-35`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:required:export-audit`. new
- `boa:e:exp-p1-36`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:fe-csrf`. not built; reuse
- `boa:e:exp-p1-37`: `boa:ep:transactionhistory:POST:/exports` → `boa:ctl:required:service-authn`. pre-existing gap
- `boa:e:exp-p1-40`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:ctl:java-jwt-verify`. not built; reuse
- `boa:e:exp-p1-41`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:ctl:account-claim-match`. not built; reuse
- `boa:e:exp-p1-42`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:ctl:required:current-ownership`. new
- `boa:e:exp-p1-43`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:ctl:required:export-requester-binding`. new
- `boa:e:exp-p1-44`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:ctl:required:export-audit`. new
- `boa:e:exp-p1-45`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:ctl:required:service-authn`. pre-existing gap
- `boa:e:exp-p1-50`: `boa:ep:transactionhistory:GET:/exports/{jobId}/file` → `boa:ctl:java-jwt-verify`. not built; reuse
- `boa:e:exp-p1-51`: `boa:ep:transactionhistory:GET:/exports/{jobId}/file` → `boa:ctl:account-claim-match`. not built; reuse
- `boa:e:exp-p1-52`: `boa:ep:transactionhistory:GET:/exports/{jobId}/file` → `boa:ctl:required:current-ownership`. new
- `boa:e:exp-p1-53`: `boa:ep:transactionhistory:GET:/exports/{jobId}/file` → `boa:ctl:required:export-requester-binding`. new
- `boa:e:exp-p1-54`: `boa:ep:transactionhistory:GET:/exports/{jobId}/file` → `boa:ctl:required:export-state-guard`. new
- `boa:e:exp-p1-55`: `boa:ep:transactionhistory:GET:/exports/{jobId}/file` → `boa:ctl:required:export-audit`. new
- `boa:e:exp-p1-56`: `boa:ep:transactionhistory:GET:/exports/{jobId}/file` → `boa:ctl:required:service-authn`. pre-existing gap
- `boa:e:exp-p1-60`: `boa:fn:transactionhistory:ExportProcessor` → `boa:ctl:required:export-state-guard`. new
- `boa:e:exp-p1-61`: `boa:fn:transactionhistory:ExportProcessor` → `boa:ctl:required:account-routing-filter`. existing query has the pattern but no date range
- `boa:e:exp-p1-62`: `boa:fn:transactionhistory:ExportProcessor` → `boa:ctl:required:csv-neutralization`. new

## Open questions (UNKNOWN)

| ID | Question | Why unknown | Owner |
|---|---|---|---|
| Q1 | What is the authoritative source of current account ownership? | Only a token claim set at login was confirmed; no ownership lookup or ownership change path was identified in what was read | domain owner and userservice owner |
| Q2 | Which service hosts the routes and processor, and is the browser path proxied by the frontend? | Requirement does not say; transactionhistory is assumed | developer |
| Q3 | Does status require the H1 retrieval checks and an H4 audit event? | H1 names retrieval only; the stricter rule is proposed | domain owner |
| Q4 | How long are jobs, files and audit events retained and when are they deleted? | Excluded by the domain pack | domain owner |
| Q5 | What are the quota, concurrency and size limits? | Not given | domain and service owner |
| Q6 | What does last 30 days mean: time zone, inclusive bounds, reference instant? Is it rechecked at repeat or download? | Not given; affects H3 same-range comparison | domain owner |
| Q7 | Which columns go in the CSV, including counterparty numbers or contact labels? | Not given | domain owner |
| Q8 | May a failed job be retried with a new key, and are joint accounts or delegation in scope? | Excluded by the domain pack | domain owner |
| Q9 | Should tokens held by OAuth clients be allowed to export? | Consented clients receive the full session token | product and security owner |
| Q10 | Where are audit events stored and who may read them? | No audit sink known; H4 fixes content only | security owner |

## Domain rules applied

- H1 · history-export H v0.1 · approval: D04 owner approval pending
- H2 · history-export H v0.1 · approval: D04 owner approval pending
- H3 · history-export H v0.1 · approval: D04 owner approval pending
- H4 · history-export H v0.1 · approval: D04 owner approval pending

Coverage: read 7 paths. Partial reading of the parent graph and source. No tests or code executed. docs/graph-schema.md and a renderer were not available, so no Markdown was generated and the proposal was not validated.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
