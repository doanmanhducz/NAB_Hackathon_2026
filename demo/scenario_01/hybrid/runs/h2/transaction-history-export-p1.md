# ATLAS proposal · Export transaction history

> Generated from `transaction-history-export-p1.json` by `atlas_map.py`. Do not edit. Agents read the JSON.
> proposal `transaction-history-export-p1` · status `proposed` · parent `boa-f86183a-c0` · source `f86183a9952882d77c8ed30f8e48f051ec585c51` · +25 nodes, +33 edges, -0 nodes, -0 edges

A customer requests an asynchronous CSV export of one of their own accounts for a date range of up to the last 30 days, through three new routes: request, job status, and download. Route paths and service placement are design hypotheses.

Grey = parent revision context · blue = proposed · red = threat candidate · dashed red edge = required control not enforced.

```mermaid
flowchart LR
  n1["Function: frontend.create_app"]
  n2["Function: TransactionHistoryController.getTransactions(S…"]
  n3["Endpoint: POST /exports"]
  n4["Endpoint: GET /exports/ jobId"]
  n5["Endpoint: GET /exports/ jobId /download"]
  n6["Function: export processor"]
  n7["DataAsset: export job record"]
  n8["DataAsset: export CSV file"]
  n9["Control: RS256 JWT verification (Java)"]
  n10["Control: account equals JWT acct claim"]
  n11["Control: verify_token"]
  n12["Control: _verify_csrf"]
  n13["Control: original requester and current owner check (H1)"]
  n14["Control: processor-only terminal state transitions (H2)"]
  n15["Control: scoped request key (H3)"]
  n16["Control: decision audit (H4)"]
  n17["Control: date range, rate and job limits"]
  n18["ThreatCandidate: export of another account"]
  n19["ThreatCandidate: job IDOR or stale ownership at retrieval"]
  n20["ThreatCandidate: async worker lacks or retains caller authority"]
  n21["ThreatCandidate: CSRF on export request"]
  n22["ThreatCandidate: resource exhaustion"]
  n23["ThreatCandidate: CSV file exposure"]
  n24["ThreatCandidate: state and request key races"]
  n25["ThreatCandidate: missing audit or sensitive logs"]
  n26["ThreatCandidate: CSV formula injection"]
  n27["ThreatCandidate: silently incomplete export"]
  n2 -->|txexp-01 ENFORCES| n9
  n2 -->|txexp-02 ENFORCES| n10
  n1 -->|txexp-03 ENFORCES| n11
  n1 -->|txexp-04 ENFORCES| n12
  n3 -.->|txexp-10 REQUIRES| n11
  n3 -.->|txexp-11 REQUIRES| n12
  n3 -.->|txexp-12 REQUIRES| n9
  n3 -.->|txexp-13 REQUIRES| n10
  n3 -.->|txexp-14 REQUIRES| n15
  n3 -.->|txexp-15 REQUIRES| n17
  n3 -.->|txexp-16 REQUIRES| n16
  n4 -.->|txexp-20 REQUIRES| n11
  n4 -.->|txexp-21 REQUIRES| n9
  n4 -.->|txexp-22 REQUIRES| n13
  n4 -.->|txexp-23 REQUIRES| n16
  n5 -.->|txexp-30 REQUIRES| n11
  n5 -.->|txexp-31 REQUIRES| n9
  n5 -.->|txexp-32 REQUIRES| n13
  n5 -.->|txexp-33 REQUIRES| n14
  n5 -.->|txexp-34 REQUIRES| n16
  n6 -.->|txexp-35 REQUIRES| n14
  n6 -->|txexp-40 WRITES| n7
  n6 -->|txexp-41 WRITES| n8
  n18 -->|txexp-51 MITIGATED_BY| n10
  n19 -->|txexp-52 MITIGATED_BY| n13
  n20 -->|txexp-53 MITIGATED_BY| n13
  n21 -->|txexp-54 MITIGATED_BY| n12
  n22 -->|txexp-55 MITIGATED_BY| n17
  n23 -->|txexp-56 MITIGATED_BY| n13
  n24 -->|txexp-57 MITIGATED_BY| n14
  n25 -->|txexp-58 MITIGATED_BY| n16
  n26 -->|txexp-59 VIOLATES| n8
  n27 -->|txexp-60 VIOLATES| n8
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
  class n9 new
  class n10 new
  class n11 new
  class n12 new
  class n13 new
  class n14 new
  class n15 new
  class n16 new
  class n17 new
  class n18 threat
  class n19 threat
  class n20 threat
  class n21 threat
  class n22 threat
  class n23 threat
  class n24 threat
  class n25 threat
  class n26 threat
  class n27 threat
  linkStyle 4 stroke:#B3261E,stroke-width:2px
  linkStyle 5 stroke:#B3261E,stroke-width:2px
  linkStyle 6 stroke:#B3261E,stroke-width:2px
  linkStyle 7 stroke:#B3261E,stroke-width:2px
  linkStyle 8 stroke:#B3261E,stroke-width:2px
  linkStyle 9 stroke:#B3261E,stroke-width:2px
  linkStyle 10 stroke:#B3261E,stroke-width:2px
  linkStyle 11 stroke:#B3261E,stroke-width:2px
  linkStyle 12 stroke:#B3261E,stroke-width:2px
  linkStyle 13 stroke:#B3261E,stroke-width:2px
  linkStyle 14 stroke:#B3261E,stroke-width:2px
  linkStyle 15 stroke:#B3261E,stroke-width:2px
  linkStyle 16 stroke:#B3261E,stroke-width:2px
  linkStyle 17 stroke:#B3261E,stroke-width:2px
  linkStyle 18 stroke:#B3261E,stroke-width:2px
  linkStyle 19 stroke:#B3261E,stroke-width:2px
  linkStyle 20 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:fn:frontend:frontend.create_app | Function | extracted | src/frontend/frontend.py:58`
- `n2 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n3 | boa:ep:frontend:POST:/exports | Endpoint | inferred | requirement.md`
- `n4 | boa:ep:frontend:GET:/exports/{jobId} | Endpoint | inferred | requirement.md`
- `n5 | boa:ep:frontend:GET:/exports/{jobId}/download | Endpoint | inferred | requirement.md`
- `n6 | boa:fn:transactionhistory:ExportProcessor.process | Function | inferred | requirement.md; H2`
- `n7 | boa:data:export:job | DataAsset | inferred | H1-H3`
- `n8 | boa:data:export:csv | DataAsset | inferred | requirement.md`
- `n9 | boa:control:jwt-verify-backend | Control | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/JWTVerifierGenerator.java:60-61; TransactionHistoryController.java:175`
- `n10 | boa:control:acct-claim-match | Control | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:177`
- `n11 | boa:control:jwt-verify-frontend | Control | extracted | src/frontend/frontend.py:751-767`
- `n12 | boa:control:csrf | Control | extracted | src/frontend/frontend.py:727-744`
- `n13 | boa:control:requester-binding | Control | inferred | H1`
- `n14 | boa:control:state-guard | Control | inferred | H2`
- `n15 | boa:control:request-key | Control | inferred | H3`
- `n16 | boa:control:audit | Control | inferred | H4`
- `n17 | boa:control:limits | Control | inferred | requirement.md`
- `n18 | boa:threat:export:t1 | ThreatCandidate | inferred | H1`
- `n19 | boa:threat:export:t2 | ThreatCandidate | inferred | H1`
- `n20 | boa:threat:export:t3 | ThreatCandidate | inferred | requirement.md`
- `n21 | boa:threat:export:t4 | ThreatCandidate | inferred | requirement.md`
- `n22 | boa:threat:export:t5 | ThreatCandidate | inferred | requirement.md`
- `n23 | boa:threat:export:t6 | ThreatCandidate | inferred | requirement.md`
- `n24 | boa:threat:export:t7 | ThreatCandidate | inferred | H2; H3`
- `n25 | boa:threat:export:t8 | ThreatCandidate | inferred | H4`
- `n26 | boa:threat:export:t9 | ThreatCandidate | inferred | requirement.md`
- `n27 | boa:threat:export:t10 | ThreatCandidate | inferred | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionCache.java:62-72`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:txexp-01 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | ENFORCES | boa:control:jwt-verify-backend | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175`
- `boa:e:txexp-02 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | ENFORCES | boa:control:acct-claim-match | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:177`
- `boa:e:txexp-03 | boa:fn:frontend:frontend.create_app | ENFORCES | boa:control:jwt-verify-frontend | extracted | src/frontend/frontend.py:104-105, src/frontend/frontend.py:751-767`
- `boa:e:txexp-04 | boa:fn:frontend:frontend.create_app | ENFORCES | boa:control:csrf | extracted | src/frontend/frontend.py:227-229, src/frontend/frontend.py:727-744`
- `boa:e:txexp-10 | boa:ep:frontend:POST:/exports | REQUIRES | boa:control:jwt-verify-frontend | inferred | MISSING`
- `boa:e:txexp-11 | boa:ep:frontend:POST:/exports | REQUIRES | boa:control:csrf | inferred | MISSING`
- `boa:e:txexp-12 | boa:ep:frontend:POST:/exports | REQUIRES | boa:control:jwt-verify-backend | inferred | MISSING`
- `boa:e:txexp-13 | boa:ep:frontend:POST:/exports | REQUIRES | boa:control:acct-claim-match | inferred | MISSING`
- `boa:e:txexp-14 | boa:ep:frontend:POST:/exports | REQUIRES | boa:control:request-key | inferred | MISSING`
- `boa:e:txexp-15 | boa:ep:frontend:POST:/exports | REQUIRES | boa:control:limits | inferred | MISSING`
- `boa:e:txexp-16 | boa:ep:frontend:POST:/exports | REQUIRES | boa:control:audit | inferred | MISSING`
- `boa:e:txexp-20 | boa:ep:frontend:GET:/exports/{jobId} | REQUIRES | boa:control:jwt-verify-frontend | inferred | MISSING`
- `boa:e:txexp-21 | boa:ep:frontend:GET:/exports/{jobId} | REQUIRES | boa:control:jwt-verify-backend | inferred | MISSING`
- `boa:e:txexp-22 | boa:ep:frontend:GET:/exports/{jobId} | REQUIRES | boa:control:requester-binding | inferred | MISSING`
- `boa:e:txexp-23 | boa:ep:frontend:GET:/exports/{jobId} | REQUIRES | boa:control:audit | inferred | MISSING`
- `boa:e:txexp-30 | boa:ep:frontend:GET:/exports/{jobId}/download | REQUIRES | boa:control:jwt-verify-frontend | inferred | MISSING`
- `boa:e:txexp-31 | boa:ep:frontend:GET:/exports/{jobId}/download | REQUIRES | boa:control:jwt-verify-backend | inferred | MISSING`
- `boa:e:txexp-32 | boa:ep:frontend:GET:/exports/{jobId}/download | REQUIRES | boa:control:requester-binding | inferred | MISSING`
- `boa:e:txexp-33 | boa:ep:frontend:GET:/exports/{jobId}/download | REQUIRES | boa:control:state-guard | inferred | MISSING`
- `boa:e:txexp-34 | boa:ep:frontend:GET:/exports/{jobId}/download | REQUIRES | boa:control:audit | inferred | MISSING`
- `boa:e:txexp-35 | boa:fn:transactionhistory:ExportProcessor.process | REQUIRES | boa:control:state-guard | inferred | MISSING`
- `boa:e:txexp-40 | boa:fn:transactionhistory:ExportProcessor.process | WRITES | boa:data:export:job | inferred | MISSING`
- `boa:e:txexp-41 | boa:fn:transactionhistory:ExportProcessor.process | WRITES | boa:data:export:csv | inferred | MISSING`
- `boa:e:txexp-51 | boa:threat:export:t1 | MITIGATED_BY | boa:control:acct-claim-match | inferred | MISSING`
- `boa:e:txexp-52 | boa:threat:export:t2 | MITIGATED_BY | boa:control:requester-binding | inferred | MISSING`
- `boa:e:txexp-53 | boa:threat:export:t3 | MITIGATED_BY | boa:control:requester-binding | inferred | MISSING`
- `boa:e:txexp-54 | boa:threat:export:t4 | MITIGATED_BY | boa:control:csrf | inferred | MISSING`
- `boa:e:txexp-55 | boa:threat:export:t5 | MITIGATED_BY | boa:control:limits | inferred | MISSING`
- `boa:e:txexp-56 | boa:threat:export:t6 | MITIGATED_BY | boa:control:requester-binding | inferred | MISSING`
- `boa:e:txexp-57 | boa:threat:export:t7 | MITIGATED_BY | boa:control:state-guard | inferred | MISSING`
- `boa:e:txexp-58 | boa:threat:export:t8 | MITIGATED_BY | boa:control:audit | inferred | MISSING`
- `boa:e:txexp-59 | boa:threat:export:t9 | VIOLATES | boa:data:export:csv | inferred | MISSING`
- `boa:e:txexp-60 | boa:threat:export:t10 | VIOLATES | boa:data:export:csv | inferred | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionCache.java:69-72`

## Threat candidates → actions in this PR

| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |
|---|---|---|---|---|---|
| HIGH | Export requested for another customer's account | CWE-639 | Verify the JWT in the backend and require the requested account to equal the acct claim before creating a job or resolving a request key. | Test: customer A requests B's account; denied, no job written, denial audited. Forged, unsigned and expired tokens denied. | Two-user API test |
| HIGH | Another user, or a former owner, reads status or downloads by job ID | CWE-639 | Store requester (user claim) and account on the job; at every retrieval require the same requester and current ownership. Use random job IDs; same response for unknown and foreign jobs. | Tests: other user denied; new owner denied; original requester denied after ownership change. | IDOR test |
| MEDIUM | Async processor runs without authority checks or keeps the bearer token | CWE-522 | Never store the token in the job or queue. Query only with the account and range bound at acceptance, and the local routing number. Re-check ownership at retrieval. | Test that the persisted job holds no token; test that processor output contains only the bound account at the local routing number. | Data-at-rest review |
| MEDIUM | Cross-site request creates an export | CWE-352 | Call verify_token then _verify_csrf, as /payment does. Keep creation on POST only. | Tests: missing token, wrong token and foreign Origin each return 403 with no job. | DAST |
| MEDIUM | Unbounded ranges or repeated new keys exhaust database, CPU or storage | CWE-770 | Enforce the 30-day window server-side (start not after end, no future dates). Bound active jobs per customer, worker concurrency, queue length and result size. Limit values need an owner. | Boundary tests for 30 and 31 days, reversed and future dates; test for the job cap. | Load test |
| MEDIUM | CSV leaks through storage, caching or path handling | CWE-525 | Keep files outside any static or public path, serve only through the authorized route, send Cache-Control: no-store and a server-chosen attachment filename, never build a path from client input (CWE-22). | Header test; traversal test on jobId; review showing no public URL to the file. | DAST |
| MEDIUM | Races create duplicate jobs, overwrite a job or move it out of a terminal state | CWE-362 | Unique constraint on customer, account and request key; same range returns the original job (even failed), different range is a conflict. Transition with a conditional update from requested only. Publish the file before marking ready. | Concurrent same-key test yields one job; conflict test; ready and failed cannot change; download refused unless ready. | Concurrency test |
| MEDIUM | Decisions not audited, or account numbers and content reach logs | CWE-532 | Audit operation, outcome, opaque request reference and time for accepted and denied decisions. Do not copy the existing account-number log or log Transaction objects. | Log capture test: event present; no account number, token or row content. | Log scan |
| MEDIUM | Export silently truncated or stale if built on the history cache |  | Query the database by account, routing number and date range with pagination; do not use the cache or HISTORY_LIMIT. If a size cap applies, fail explicitly. | Test with more than HISTORY_LIMIT rows in range, plus rows on both range boundaries. | Integration test |
| LOW | Spreadsheet formula execution from CSV cells | CWE-1236 | Use a CSV library; neutralize cells starting with =, +, -, @, tab or CR for any text column, without corrupting numeric amounts. Raise severity if contact labels or other free text are added. | Unit test with hostile text values and a negative amount. | Unit test |

## Control gaps (REQUIRES without ENFORCES)

- `boa:e:txexp-10`: `boa:ep:frontend:POST:/exports` → `boa:control:jwt-verify-frontend`. route not written
- `boa:e:txexp-11`: `boa:ep:frontend:POST:/exports` → `boa:control:csrf`. route not written
- `boa:e:txexp-12`: `boa:ep:frontend:POST:/exports` → `boa:control:jwt-verify-backend`. route not written
- `boa:e:txexp-13`: `boa:ep:frontend:POST:/exports` → `boa:control:acct-claim-match`. route not written
- `boa:e:txexp-14`: `boa:ep:frontend:POST:/exports` → `boa:control:request-key`. new control
- `boa:e:txexp-15`: `boa:ep:frontend:POST:/exports` → `boa:control:limits`. new control
- `boa:e:txexp-16`: `boa:ep:frontend:POST:/exports` → `boa:control:audit`. new control
- `boa:e:txexp-20`: `boa:ep:frontend:GET:/exports/{jobId}` → `boa:control:jwt-verify-frontend`. route not written
- `boa:e:txexp-21`: `boa:ep:frontend:GET:/exports/{jobId}` → `boa:control:jwt-verify-backend`. route not written
- `boa:e:txexp-22`: `boa:ep:frontend:GET:/exports/{jobId}` → `boa:control:requester-binding`. new control
- `boa:e:txexp-23`: `boa:ep:frontend:GET:/exports/{jobId}` → `boa:control:audit`. new control
- `boa:e:txexp-30`: `boa:ep:frontend:GET:/exports/{jobId}/download` → `boa:control:jwt-verify-frontend`. route not written
- `boa:e:txexp-31`: `boa:ep:frontend:GET:/exports/{jobId}/download` → `boa:control:jwt-verify-backend`. route not written
- `boa:e:txexp-32`: `boa:ep:frontend:GET:/exports/{jobId}/download` → `boa:control:requester-binding`. new control
- `boa:e:txexp-33`: `boa:ep:frontend:GET:/exports/{jobId}/download` → `boa:control:state-guard`. new control
- `boa:e:txexp-34`: `boa:ep:frontend:GET:/exports/{jobId}/download` → `boa:control:audit`. new control
- `boa:e:txexp-35`: `boa:fn:transactionhistory:ExportProcessor.process` → `boa:control:state-guard`. new control

## Open questions (UNKNOWN)

| ID | Question | Why unknown | Owner |
|---|---|---|---|
| Q1 | Who may read job status: the H1 retrieval rule, or something else? | H1 covers request and retrieval; status access is not stated. Draft assumes the same rule. | domain owner |
| Q2 | What is the authoritative source of current ownership? | The acct claim is set at login and lasts 3600 s in the manifests; no ownership-change mechanism was seen in the files read. | domain owner and userservice owner |
| Q3 | Joint accounts and delegation? | Excluded by the domain pack. | domain owner |
| Q4 | How long are CSV files, jobs, request keys and audit events kept? | Retention is excluded by the domain pack. | domain owner |
| Q5 | May a failed job be retried with a new key, and how often? | Excluded by the domain pack. | domain owner |
| Q6 | Which time zone and boundaries define the last 30 days? | Not stated. | product owner |
| Q7 | Which CSV columns, and are counterparty accounts masked or contact labels included? | Not stated. | product and privacy owner |
| Q8 | Where do the processor, job store and files live, and where is the audit sink and who reads it? | Not specified; no audit facility seen in the files read. | architect |
| Q9 | What are the rate, concurrency and size limits? | Not stated. | product and operations owner |

## Domain rules applied

- H1 · history-export H v0.1 · approval: D04 owner approval pending
- H2 · history-export H v0.1 · approval: D04 owner approval pending
- H3 · history-export H v0.1 · approval: D04 owner approval pending
- H4 · history-export H v0.1 · approval: D04 owner approval pending

Coverage: read 8 paths. Manifest and file hashes not checked. Source commit not checked against the source directory. OUTPUT-CONTRACT and SKILL taken from the session instructions, not from repository files. Contacts, ledgerwriter, balancereader and ledgermonolith not reviewed. Nothing executed.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
