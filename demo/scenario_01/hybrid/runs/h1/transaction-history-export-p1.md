# ATLAS proposal · Export transaction history

> Generated from `transaction-history-export-p1.json` by `atlas_map.py`. Do not edit. Agents read the JSON.
> proposal `transaction-history-export-p1` · status `proposed` · parent `boa-f86183a-c0` · source `f86183a9952882d77c8ed30f8e48f051ec585c51` · +43 nodes, +51 edges, -0 nodes, -0 edges

A customer requests a CSV export of one of their own accounts for a date range of up to the last 30 days. It is generated asynchronously. Three new routes: request, status, download. Route placement in transactionhistory is a design hypothesis (Q1).

Grey = parent revision context · blue = proposed · red = threat candidate · dashed red edge = required control not enforced.

```mermaid
flowchart LR
  n1["Function: frontend.create_app"]
  n2["Function: TransactionHistoryController.getTransactions(S…"]
  n3["Service: transactionhistory"]
  n4["Control: Bearer JWT verification"]
  n5["Control: Account must equal token acct claim"]
  n6["Control: Cookie token signature check"]
  n7["Control: Origin and session-bound CSRF token check"]
  n8["Control: Job bound to requester and account"]
  n9["Control: Current ownership check"]
  n10["Control: Processor-only atomic transitions deliver only…"]
  n11["Control: Unique request key per customer and account"]
  n12["Control: Redacted decision audit"]
  n13["Control: Server-side date range and key validation"]
  n14["Control: Bounded jobs, queue and file size"]
  n15["Control: Private storage, delivery only through downloa…"]
  n16["Endpoint: POST /exports"]
  n17["Endpoint: GET /exports/ jobId"]
  n18["Endpoint: GET /exports/ jobId /download"]
  n19["Function: Browser-facing export proxy handlers"]
  n20["Function: Asynchronous CSV processor"]
  n21["DataAsset: Export job"]
  n22["DataAsset: CSV export file"]
  n23["DataAsset: Ledger transactions"]
  n24["Operation: Request, process and retrieve export"]
  n25["State: requested"]
  n26["State: ready"]
  n27["State: failed"]
  n28["Invariant: Only original requester who still owns the acc…"]
  n29["Invariant: requested to ready or failed, both terminal"]
  n30["Invariant: Scoped request key never overwrites first job"]
  n31["Invariant: Audit without content, credentials or raw acco…"]
  n32["ThreatCandidate: Another customer's job read by ID"]
  n33["ThreatCandidate: Export for a foreign account"]
  n34["ThreatCandidate: Delivery on stale ownership"]
  n35["ThreatCandidate: CSV exposed in storage"]
  n36["ThreatCandidate: Truncated or wrong-routing data"]
  n37["ThreatCandidate: Resource exhaustion"]
  n38["ThreatCandidate: Invalid range or key input"]
  n39["ThreatCandidate: Idempotency race or cross-scope key"]
  n40["ThreatCandidate: Illegal transition or partial file"]
  n41["ThreatCandidate: Forged export request"]
  n42["ThreatCandidate: Missing or leaking audit"]
  n43["ThreatCandidate: Token stays valid after logout"]
  n44["ThreatCandidate: Spreadsheet formula injection"]
  n45["ThreatCandidate: Cached or misnamed download"]
  n46["ThreatCandidate: CSRF key falls back to public key"]
  n2 -->|txexp-01 ENFORCES| n4
  n2 -->|txexp-02 ENFORCES| n5
  n1 -->|txexp-03 ENFORCES| n6
  n1 -->|txexp-04 ENFORCES| n7
  n3 -->|txexp-05 EXPOSES| n16
  n3 -->|txexp-06 EXPOSES| n17
  n3 -->|txexp-07 EXPOSES| n18
  n16 -.->|txexp-10 REQUIRES| n4
  n16 -.->|txexp-11 REQUIRES| n5
  n16 -.->|txexp-12 REQUIRES| n9
  n16 -.->|txexp-13 REQUIRES| n13
  n16 -.->|txexp-14 REQUIRES| n11
  n16 -.->|txexp-15 REQUIRES| n14
  n16 -.->|txexp-16 REQUIRES| n12
  n17 -.->|txexp-17 REQUIRES| n4
  n17 -.->|txexp-18 REQUIRES| n8
  n17 -.->|txexp-19 REQUIRES| n12
  n18 -.->|txexp-20 REQUIRES| n4
  n18 -.->|txexp-21 REQUIRES| n8
  n18 -.->|txexp-22 REQUIRES| n9
  n18 -.->|txexp-23 REQUIRES| n10
  n18 -.->|txexp-24 REQUIRES| n15
  n18 -.->|txexp-25 REQUIRES| n12
  n19 -.->|txexp-26 REQUIRES| n6
  n19 -.->|txexp-27 REQUIRES| n7
  n20 -.->|txexp-28 REQUIRES| n10
  n20 -->|txexp-30 READS| n23
  n20 -->|txexp-31 WRITES| n22
  n20 -->|txexp-32 WRITES| n21
  n20 -->|txexp-33 IMPLEMENTS| n24
  n24 -->|txexp-34 SUBJECT_TO| n28
  n24 -->|txexp-35 SUBJECT_TO| n29
  n24 -->|txexp-36 SUBJECT_TO| n30
  n24 -->|txexp-37 SUBJECT_TO| n31
  n25 -->|txexp-38 TRANSITIONS_TO| n26
  n25 -->|txexp-39 TRANSITIONS_TO| n27
  n32 -->|txexp-40 VIOLATES| n28
  n33 -->|txexp-41 VIOLATES| n28
  n34 -->|txexp-42 VIOLATES| n28
  n35 -->|txexp-43 MITIGATED_BY| n15
  n36 -->|txexp-44 MITIGATED_BY| n13
  n37 -->|txexp-45 MITIGATED_BY| n14
  n38 -->|txexp-46 MITIGATED_BY| n13
  n39 -->|txexp-47 VIOLATES| n30
  n40 -->|txexp-48 VIOLATES| n29
  n41 -->|txexp-49 MITIGATED_BY| n7
  n42 -->|txexp-50 VIOLATES| n31
  n43 -->|txexp-51 MITIGATED_BY| n9
  n44 -->|txexp-52 MITIGATED_BY| n13
  n45 -->|txexp-53 MITIGATED_BY| n15
  n46 -->|txexp-54 MITIGATED_BY| n7
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 ctx
  class n3 ctx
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
  class n32 threat
  class n33 threat
  class n34 threat
  class n35 threat
  class n36 threat
  class n37 threat
  class n38 threat
  class n39 threat
  class n40 threat
  class n41 threat
  class n42 threat
  class n43 threat
  class n44 threat
  class n45 threat
  class n46 threat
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
  linkStyle 21 stroke:#B3261E,stroke-width:2px
  linkStyle 22 stroke:#B3261E,stroke-width:2px
  linkStyle 23 stroke:#B3261E,stroke-width:2px
  linkStyle 24 stroke:#B3261E,stroke-width:2px
  linkStyle 25 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:fn:frontend:frontend.create_app | Function | extracted | src/frontend/frontend.py:58`
- `n2 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | Function | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:166`
- `n3 | boa:svc:transactionhistory | Service | inferred | inferred: source directory layout`
- `n4 | boa:control:jwt-verify | Control | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175`
- `n5 | boa:control:acct-claim-match | Control | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:177`
- `n6 | boa:control:frontend-session-verify | Control | extracted | src/frontend/frontend.py:751`
- `n7 | boa:control:frontend-csrf | Control | extracted | src/frontend/frontend.py:727`
- `n8 | boa:control:export-owner-binding | Control | inferred | domain pack H1`
- `n9 | boa:control:export-current-ownership | Control | inferred | domain pack H1`
- `n10 | boa:control:export-state-guard | Control | inferred | domain pack H2`
- `n11 | boa:control:export-idempotency | Control | inferred | domain pack H3`
- `n12 | boa:control:export-audit | Control | inferred | domain pack H4`
- `n13 | boa:control:export-input-validation | Control | inferred | requirement`
- `n14 | boa:control:export-resource-limits | Control | inferred | design recommendation, limits undecided`
- `n15 | boa:control:export-file-protection | Control | inferred | design recommendation`
- `n16 | boa:ep:transactionhistory:POST:/exports | Endpoint | inferred | requirement`
- `n17 | boa:ep:transactionhistory:GET:/exports/{jobId} | Endpoint | inferred | requirement`
- `n18 | boa:ep:transactionhistory:GET:/exports/{jobId}/download | Endpoint | inferred | requirement`
- `n19 | boa:fn:frontend:export_proxy | Function | inferred | requirement`
- `n20 | boa:fn:transactionhistory:ExportProcessor.process | Function | inferred | requirement`
- `n21 | boa:data:export-job | DataAsset | inferred | requirement`
- `n22 | boa:data:export-file | DataAsset | inferred | requirement`
- `n23 | boa:data:ledger-transactions | DataAsset | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionRepository.java:38`
- `n24 | boa:op:export-report | Operation | declared | domain pack`
- `n25 | boa:state:export-requested | State | declared | domain pack H2`
- `n26 | boa:state:export-ready | State | declared | domain pack H2`
- `n27 | boa:state:export-failed | State | declared | domain pack H2`
- `n28 | boa:inv:H1 | Invariant | declared | domain pack H1`
- `n29 | boa:inv:H2 | Invariant | declared | domain pack H2`
- `n30 | boa:inv:H3 | Invariant | declared | domain pack H3`
- `n31 | boa:inv:H4 | Invariant | declared | domain pack H4`
- `n32 | boa:threat:T01 | ThreatCandidate | inferred | threat model`
- `n33 | boa:threat:T02 | ThreatCandidate | inferred | threat model`
- `n34 | boa:threat:T03 | ThreatCandidate | inferred | threat model`
- `n35 | boa:threat:T04 | ThreatCandidate | inferred | threat model`
- `n36 | boa:threat:T05 | ThreatCandidate | inferred | threat model`
- `n37 | boa:threat:T06 | ThreatCandidate | inferred | threat model`
- `n38 | boa:threat:T07 | ThreatCandidate | inferred | threat model`
- `n39 | boa:threat:T08 | ThreatCandidate | inferred | threat model`
- `n40 | boa:threat:T09 | ThreatCandidate | inferred | threat model`
- `n41 | boa:threat:T10 | ThreatCandidate | inferred | threat model`
- `n42 | boa:threat:T11 | ThreatCandidate | inferred | threat model`
- `n43 | boa:threat:T12 | ThreatCandidate | inferred | src/frontend/frontend.py:711`
- `n44 | boa:threat:T13 | ThreatCandidate | inferred | threat model`
- `n45 | boa:threat:T14 | ThreatCandidate | inferred | threat model`
- `n46 | boa:threat:T15 | ThreatCandidate | inferred | src/frontend/frontend.py:724`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:txexp-01 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | ENFORCES | boa:control:jwt-verify | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175`
- `boa:e:txexp-02 | boa:fn:transactionhistory:TransactionHistoryController.getTransactions(String,String) | ENFORCES | boa:control:acct-claim-match | extracted | src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:177`
- `boa:e:txexp-03 | boa:fn:frontend:frontend.create_app | ENFORCES | boa:control:frontend-session-verify | extracted | src/frontend/frontend.py:223`
- `boa:e:txexp-04 | boa:fn:frontend:frontend.create_app | ENFORCES | boa:control:frontend-csrf | extracted | src/frontend/frontend.py:227`
- `boa:e:txexp-05 | boa:svc:transactionhistory | EXPOSES | boa:ep:transactionhistory:POST:/exports | inferred | MISSING`
- `boa:e:txexp-06 | boa:svc:transactionhistory | EXPOSES | boa:ep:transactionhistory:GET:/exports/{jobId} | inferred | MISSING`
- `boa:e:txexp-07 | boa:svc:transactionhistory | EXPOSES | boa:ep:transactionhistory:GET:/exports/{jobId}/download | inferred | MISSING`
- `boa:e:txexp-10 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:txexp-11 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:control:acct-claim-match | inferred | MISSING`
- `boa:e:txexp-12 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:control:export-current-ownership | inferred | MISSING`
- `boa:e:txexp-13 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:control:export-input-validation | inferred | MISSING`
- `boa:e:txexp-14 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:control:export-idempotency | inferred | MISSING`
- `boa:e:txexp-15 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:control:export-resource-limits | inferred | MISSING`
- `boa:e:txexp-16 | boa:ep:transactionhistory:POST:/exports | REQUIRES | boa:control:export-audit | inferred | MISSING`
- `boa:e:txexp-17 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:txexp-18 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:control:export-owner-binding | inferred | MISSING`
- `boa:e:txexp-19 | boa:ep:transactionhistory:GET:/exports/{jobId} | REQUIRES | boa:control:export-audit | inferred | MISSING`
- `boa:e:txexp-20 | boa:ep:transactionhistory:GET:/exports/{jobId}/download | REQUIRES | boa:control:jwt-verify | inferred | MISSING`
- `boa:e:txexp-21 | boa:ep:transactionhistory:GET:/exports/{jobId}/download | REQUIRES | boa:control:export-owner-binding | inferred | MISSING`
- `boa:e:txexp-22 | boa:ep:transactionhistory:GET:/exports/{jobId}/download | REQUIRES | boa:control:export-current-ownership | inferred | MISSING`
- `boa:e:txexp-23 | boa:ep:transactionhistory:GET:/exports/{jobId}/download | REQUIRES | boa:control:export-state-guard | inferred | MISSING`
- `boa:e:txexp-24 | boa:ep:transactionhistory:GET:/exports/{jobId}/download | REQUIRES | boa:control:export-file-protection | inferred | MISSING`
- `boa:e:txexp-25 | boa:ep:transactionhistory:GET:/exports/{jobId}/download | REQUIRES | boa:control:export-audit | inferred | MISSING`
- `boa:e:txexp-26 | boa:fn:frontend:export_proxy | REQUIRES | boa:control:frontend-session-verify | inferred | MISSING`
- `boa:e:txexp-27 | boa:fn:frontend:export_proxy | REQUIRES | boa:control:frontend-csrf | inferred | MISSING`
- `boa:e:txexp-28 | boa:fn:transactionhistory:ExportProcessor.process | REQUIRES | boa:control:export-state-guard | inferred | MISSING`
- `boa:e:txexp-30 | boa:fn:transactionhistory:ExportProcessor.process | READS | boa:data:ledger-transactions | inferred | MISSING`
- `boa:e:txexp-31 | boa:fn:transactionhistory:ExportProcessor.process | WRITES | boa:data:export-file | inferred | MISSING`
- `boa:e:txexp-32 | boa:fn:transactionhistory:ExportProcessor.process | WRITES | boa:data:export-job | inferred | MISSING`
- `boa:e:txexp-33 | boa:fn:transactionhistory:ExportProcessor.process | IMPLEMENTS | boa:op:export-report | inferred | MISSING`
- `boa:e:txexp-34 | boa:op:export-report | SUBJECT_TO | boa:inv:H1 | declared | MISSING`
- `boa:e:txexp-35 | boa:op:export-report | SUBJECT_TO | boa:inv:H2 | declared | MISSING`
- `boa:e:txexp-36 | boa:op:export-report | SUBJECT_TO | boa:inv:H3 | declared | MISSING`
- `boa:e:txexp-37 | boa:op:export-report | SUBJECT_TO | boa:inv:H4 | declared | MISSING`
- `boa:e:txexp-38 | boa:state:export-requested | TRANSITIONS_TO | boa:state:export-ready | declared | MISSING`
- `boa:e:txexp-39 | boa:state:export-requested | TRANSITIONS_TO | boa:state:export-failed | declared | MISSING`
- `boa:e:txexp-40 | boa:threat:T01 | VIOLATES | boa:inv:H1 | inferred | MISSING`
- `boa:e:txexp-41 | boa:threat:T02 | VIOLATES | boa:inv:H1 | inferred | MISSING`
- `boa:e:txexp-42 | boa:threat:T03 | VIOLATES | boa:inv:H1 | inferred | MISSING`
- `boa:e:txexp-43 | boa:threat:T04 | MITIGATED_BY | boa:control:export-file-protection | inferred | MISSING`
- `boa:e:txexp-44 | boa:threat:T05 | MITIGATED_BY | boa:control:export-input-validation | inferred | MISSING`
- `boa:e:txexp-45 | boa:threat:T06 | MITIGATED_BY | boa:control:export-resource-limits | inferred | MISSING`
- `boa:e:txexp-46 | boa:threat:T07 | MITIGATED_BY | boa:control:export-input-validation | inferred | MISSING`
- `boa:e:txexp-47 | boa:threat:T08 | VIOLATES | boa:inv:H3 | inferred | MISSING`
- `boa:e:txexp-48 | boa:threat:T09 | VIOLATES | boa:inv:H2 | inferred | MISSING`
- `boa:e:txexp-49 | boa:threat:T10 | MITIGATED_BY | boa:control:frontend-csrf | inferred | MISSING`
- `boa:e:txexp-50 | boa:threat:T11 | VIOLATES | boa:inv:H4 | inferred | MISSING`
- `boa:e:txexp-51 | boa:threat:T12 | MITIGATED_BY | boa:control:export-current-ownership | inferred | MISSING`
- `boa:e:txexp-52 | boa:threat:T13 | MITIGATED_BY | boa:control:export-input-validation | inferred | MISSING`
- `boa:e:txexp-53 | boa:threat:T14 | MITIGATED_BY | boa:control:export-file-protection | inferred | MISSING`
- `boa:e:txexp-54 | boa:threat:T15 | MITIGATED_BY | boa:control:frontend-csrf | inferred | MISSING`

## Threat candidates → actions in this PR

| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |
|---|---|---|---|---|---|
| HIGH | Another customer reads a job's status or file by ID | CWE-639 | Store requester and account on the job; check both against the verified token on every read. Same response for unknown and foreign IDs. | Test: customer B gets the same not-found response for A's job on status and download. | two-user DAST |
| HIGH | Export requested for an account the caller does not own | CWE-862 | Verify the token and match the account to the acct claim before any lookup, key handling or write; add the current ownership check. | Test: foreign account is denied, creates no job and is audited; missing, expired and badly signed tokens are denied. |  |
| HIGH | File delivered after ownership changed, relying on the token claim | CWE-863 | At download require the original requester and ownership read from the authoritative source, not only the acct claim (Q2). Fail closed if unavailable. | Test: change ownership after ready; neither old nor new owner can download, even with an unexpired token. |  |
| HIGH | CSV readable outside the download route | CWE-552 | Private non-web storage, server-generated unguessable names, no public or bearer URLs, restrictive permissions, cleanup of temporary files. | Review of storage config; test that no static or direct URL serves the file. | IaC scan |
| MEDIUM | Export silently truncated or includes another bank's same-numbered account |  | New date-bounded query keeping the account plus local routing predicate. Do not use the history cache or HISTORY_LIMIT (default 100). Fail the job if a size limit is exceeded. | Tests: over 100 rows in range; same account number with foreign routing number excluded; boundary dates. |  |
| MEDIUM | Repeated or large exports exhaust database, workers or storage | CWE-770 | Bounded worker pool and queue, per-customer outstanding-job cap, row and file cap, paged reads. Values need an owner (Q7). Keep export work off the threads that serve history. | Test: cap and full queue reject cleanly with no job or an explicit failed job. | load test |
| MEDIUM | Unvalidated date range or request key | CWE-20 | Strict date parsing, start not after end, range within the 30-day rule (Q6), bounded key length and charset, bound query parameters only. | Table tests for reversed, future, over 30 days, malformed input; each causes no write. | SAST for string-built queries |
| MEDIUM | Concurrent repeats create duplicate jobs or a key crosses customers | CWE-362 | Unique constraint on customer, account and key; insert-or-read after the ownership check. Same range returns the original job even if failed; different range is a conflict. | Tests: parallel same-key requests give one job; conflict case leaves the first job unchanged; same key for another customer is independent. |  |
| MEDIUM | Illegal state change or partial file delivered | CWE-362 | Only the processor writes state, with compare-and-set from requested. Publish the file atomically before marking ready. Define handling for jobs stuck after a restart. | Tests: ready and failed cannot change; download of requested or failed is refused; crash mid-write never yields ready. |  |
| MEDIUM | Cross-site request creates an export through the frontend | CWE-352 | POST proxy calls verify_token then _verify_csrf, as payment does. Never create jobs on GET. | Test: missing or wrong CSRF token or foreign Origin returns 403 and no backend call. |  |
| MEDIUM | Decisions not audited, or audit and logs leak data | CWE-532 | Record operation, outcome, opaque request reference and time for accepted and denied decisions (CWE-778 if missing). Exclude content, tokens and raw account numbers. Do not copy the account-ID debug log. | Log-capture test for accepted and denied paths asserting absence of account number, token and rows. | secret and PII log scan |
| MEDIUM | Copied token stays usable after logout (pre-existing, affected) | CWE-613 | Do not mint separate download tokens or links that outlive the session. Route revocation as separate debt. | Test: expired token cannot download. Debt ticket for revocation. |  |
| LOW | Spreadsheet formula injection if free text enters the CSV | CWE-1236 | Use a CSV library and a fixed column list; neutralise any text cell starting with =, +, -, @, tab or CR. Keep numeric amounts numeric. | Unit test on the writer with hostile text; column list in review. |  |
| LOW | Download cached by browser or proxy, or header built from input | CWE-525 | Cache-Control no-store, text/csv, attachment with a server-generated filename without the account number, nosniff. Preserve these through the proxy. | Response header assertions at the frontend. | DAST |
| LOW | CSRF HMAC key falls back to the public key (pre-existing, affected) | CWE-321 | Confirm CSRF_SECRET is set in deployment; track removing the fallback separately. | Deployment config showing CSRF_SECRET from a secret store. | config review |

## Control gaps (REQUIRES without ENFORCES)

- `boa:e:txexp-10`: `boa:ep:transactionhistory:POST:/exports` → `boa:control:jwt-verify`. route not written
- `boa:e:txexp-11`: `boa:ep:transactionhistory:POST:/exports` → `boa:control:acct-claim-match`. route not written
- `boa:e:txexp-12`: `boa:ep:transactionhistory:POST:/exports` → `boa:control:export-current-ownership`. no such control read in source
- `boa:e:txexp-13`: `boa:ep:transactionhistory:POST:/exports` → `boa:control:export-input-validation`. new
- `boa:e:txexp-14`: `boa:ep:transactionhistory:POST:/exports` → `boa:control:export-idempotency`. new
- `boa:e:txexp-15`: `boa:ep:transactionhistory:POST:/exports` → `boa:control:export-resource-limits`. new
- `boa:e:txexp-16`: `boa:ep:transactionhistory:POST:/exports` → `boa:control:export-audit`. new
- `boa:e:txexp-17`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:control:jwt-verify`. route not written
- `boa:e:txexp-18`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:control:export-owner-binding`. new
- `boa:e:txexp-19`: `boa:ep:transactionhistory:GET:/exports/{jobId}` → `boa:control:export-audit`. new
- `boa:e:txexp-20`: `boa:ep:transactionhistory:GET:/exports/{jobId}/download` → `boa:control:jwt-verify`. route not written
- `boa:e:txexp-21`: `boa:ep:transactionhistory:GET:/exports/{jobId}/download` → `boa:control:export-owner-binding`. new
- `boa:e:txexp-22`: `boa:ep:transactionhistory:GET:/exports/{jobId}/download` → `boa:control:export-current-ownership`. no such control read in source
- `boa:e:txexp-23`: `boa:ep:transactionhistory:GET:/exports/{jobId}/download` → `boa:control:export-state-guard`. new
- `boa:e:txexp-24`: `boa:ep:transactionhistory:GET:/exports/{jobId}/download` → `boa:control:export-file-protection`. new
- `boa:e:txexp-25`: `boa:ep:transactionhistory:GET:/exports/{jobId}/download` → `boa:control:export-audit`. new
- `boa:e:txexp-26`: `boa:fn:frontend:export_proxy` → `boa:control:frontend-session-verify`. handler not written
- `boa:e:txexp-27`: `boa:fn:frontend:export_proxy` → `boa:control:frontend-csrf`. handler not written
- `boa:e:txexp-28`: `boa:fn:transactionhistory:ExportProcessor.process` → `boa:control:export-state-guard`. new

## Open questions (UNKNOWN)

| ID | Question | Why unknown | Owner |
|---|---|---|---|
| Q1 | Which service hosts the three routes, the job store and the files? | The requirement does not say. transactionhistory is a hypothesis; no export storage was seen. | developer and architect |
| Q2 | What is the authoritative source of current account ownership? | The acct claim is fixed at login; no ownership lookup route was seen in the map or source read. | domain owner and userservice owner |
| Q3 | How long are files and job records kept, and may they be downloaded more than once? | Retention is excluded by the domain pack. | domain owner |
| Q4 | May a customer retry a failed job with a new key? | Excluded by the domain pack. | domain owner |
| Q5 | Are joint or delegated accounts possible? | Excluded by the domain pack; do not grant such access. | domain owner |
| Q6 | Does the 30-day limit mean the last 30 days from today or any 30-day span, and in which time zone with which inclusive bounds? | Requirement wording is not precise enough. | product owner |
| Q7 | What rate, concurrency, row and file limits apply? | No policy supplied. | service owner |
| Q8 | After ownership changes, may the original requester still see job status? | H1 covers request and retrieval; status access is not stated. | domain owner |
| Q9 | Where do audit events go, who reads them and for how long? | No audit sink seen; retention excluded. | audit owner |
| Q10 | Is H v0.1 approved? | D04 owner approval pending. | domain owner |

## Domain rules applied

- H1 · history-export H v0.1 · approval: D04 owner approval pending
- H2 · history-export H v0.1 · approval: D04 owner approval pending
- H3 · history-export H v0.1 · approval: D04 owner approval pending
- H4 · history-export H v0.1 · approval: D04 owner approval pending

Coverage: read 7 paths. Map edges were not traversed. JWT verifier setup, deployment config, database schema and tests were not reviewed. Proposal not validated by tools/atlas_map.py.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
