# ATLAS proposal · Export transaction history

> Generated from `export-transaction-history-p1.json` by `atlas_map.py`. Do not edit. Agents read the JSON.
> proposal `export-transaction-history-p1` · status `proposed` · parent `boa-f86183a-b0` · source `f86183a9952882d77c8ed30f8e48f051ec585c51` · +36 nodes, +59 edges, -0 nodes, -0 edges

A customer requests an asynchronous CSV export of one of their own accounts for a date range of up to the last 30 days. Three new routes: request an export, check job status, download a completed export. Added to the existing application (brownfield). Source: requirement.md.

Grey = parent revision context · blue = proposed · red = threat candidate · dashed red edge = required control not enforced.

```mermaid
flowchart LR
  n1["Actor: Authenticated bank customer"]
  n2["Boundary: Frontend to backend services"]
  n3["Control: Path accountId must equal token acct claim"]
  n4["Control: JWT signature verified with RS256 public key"]
  n5["DataAsset: ledger-db transactions"]
  n6["Service: exportsvc"]
  n7["Endpoint: /exports"]
  n8["Endpoint: /exports/ jobId"]
  n9["Endpoint: /exports/ jobId /download"]
  n10["Function: exportsvc.ExportController.requestExport"]
  n11["Function: exportsvc.ExportController.getStatus"]
  n12["Function: exportsvc.ExportController.download"]
  n13["Function: exportsvc.ExportProcessor.process"]
  n14["DataAsset: export job record"]
  n15["DataAsset: generated CSV export"]
  n16["DataAsset: export audit event"]
  n17["Operation: Request transaction export"]
  n18["Operation: Retrieve completed export"]
  n19["Operation: Process export job"]
  n20["State: requested"]
  n21["State: ready"]
  n22["State: failed"]
  n23["Invariant: H1: check current ownership at request at retr…"]
  n24["Invariant: H2: new requests start requested only the proc…"]
  n25["Invariant: H3: after ownership check, request key scoped …"]
  n26["Invariant: H4: record operation, outcome, opaque request …"]
  n27["Control: Current account ownership check (at request an…"]
  n28["Control: Job bound to requesting customer and account r…"]
  n29["Control: Only the processor may set ready or failed ter…"]
  n30["Control: Request key scoped to customer and account sam…"]
  n31["Control: Audit event for accepted and denied decisions,…"]
  n32["Control: Validate date range (at most last 30 days) and…"]
  n33["Control: Neutralize spreadsheet formula prefixes in CSV…"]
  n34["ThreatCandidate: Request an export for an account the caller do…"]
  n35["ThreatCandidate: Download by non-requester, guessed job id, or …"]
  n36["ThreatCandidate: Job state changed by anyone other than the pro…"]
  n37["ThreatCandidate: Request key reuse across customers or ranges, …"]
  n38["ThreatCandidate: Audit or application logs capture content, cre…"]
  n39["ThreatCandidate: Oversized ranges or request floods exhaust pro…"]
  n40["ThreatCandidate: Formula injection through CSV cell content"]
  n41["ThreatCandidate: Export built from the capped history cache sil…"]
  n6 -->|export-01 EXPOSES| n7
  n6 -->|export-02 EXPOSES| n8
  n6 -->|export-03 EXPOSES| n9
  n7 -->|export-04 HANDLED_BY| n10
  n8 -->|export-05 HANDLED_BY| n11
  n9 -->|export-06 HANDLED_BY| n12
  n1 -->|export-07 INVOKES| n7
  n1 -->|export-08 INVOKES| n8
  n1 -->|export-09 INVOKES| n9
  n7 -->|export-10 CROSSES| n2
  n8 -->|export-11 CROSSES| n2
  n9 -->|export-12 CROSSES| n2
  n10 -->|export-13 WRITES| n14
  n13 -->|export-14 READS| n5
  n13 -->|export-15 WRITES| n15
  n13 -->|export-16 WRITES| n14
  n12 -->|export-17 READS| n15
  n11 -->|export-18 READS| n14
  n12 -->|export-19 READS| n14
  n10 -->|export-20 WRITES| n16
  n11 -->|export-21 WRITES| n16
  n12 -->|export-22 WRITES| n16
  n10 -->|export-23 IMPLEMENTS| n17
  n12 -->|export-24 IMPLEMENTS| n18
  n13 -->|export-25 IMPLEMENTS| n19
  n17 -->|export-26 SUBJECT_TO| n23
  n17 -->|export-27 SUBJECT_TO| n25
  n17 -->|export-28 SUBJECT_TO| n26
  n18 -->|export-29 SUBJECT_TO| n23
  n18 -->|export-30 SUBJECT_TO| n26
  n19 -->|export-31 SUBJECT_TO| n24
  n20 -->|export-32 TRANSITIONS_TO| n21
  n20 -->|export-33 TRANSITIONS_TO| n22
  n10 -.->|export-34 REQUIRES| n4
  n10 -.->|export-35 REQUIRES| n3
  n10 -.->|export-36 REQUIRES| n27
  n10 -.->|export-37 REQUIRES| n30
  n10 -.->|export-38 REQUIRES| n32
  n10 -.->|export-39 REQUIRES| n31
  n11 -.->|export-40 REQUIRES| n4
  n12 -.->|export-41 REQUIRES| n4
  n12 -.->|export-42 REQUIRES| n28
  n12 -.->|export-43 REQUIRES| n27
  n12 -.->|export-44 REQUIRES| n31
  n13 -.->|export-45 REQUIRES| n29
  n13 -.->|export-46 REQUIRES| n33
  n34 -->|export-47 VIOLATES| n23
  n35 -->|export-48 VIOLATES| n23
  n36 -->|export-49 VIOLATES| n24
  n37 -->|export-50 VIOLATES| n25
  n38 -->|export-51 VIOLATES| n26
  n34 -->|export-52 MITIGATED_BY| n27
  n35 -->|export-53 MITIGATED_BY| n28
  n35 -->|export-54 MITIGATED_BY| n27
  n36 -->|export-55 MITIGATED_BY| n29
  n37 -->|export-56 MITIGATED_BY| n30
  n38 -->|export-57 MITIGATED_BY| n31
  n39 -->|export-58 MITIGATED_BY| n32
  n40 -->|export-59 MITIGATED_BY| n33
  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D
  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361
  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D
  class n1 ctx
  class n2 ctx
  class n3 ctx
  class n4 ctx
  class n5 ctx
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
  class n34 threat
  class n35 threat
  class n36 threat
  class n37 threat
  class n38 threat
  class n39 threat
  class n40 threat
  class n41 threat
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
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:actor:customer | Actor | declared | declared: app purpose`
- `n2 | boa:boundary:frontend-to-backend | Boundary | extracted | boa@f86183a:src/frontend/frontend.py:790-799 (service URIs)`
- `n3 | boa:ctl:acct-claim-match | Control | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175-182`
- `n4 | boa:ctl:jwt-rs256-verify | Control | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/JWTVerifierGenerator.java:60`
- `n5 | boa:data:ledger-db.transactions | DataAsset | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/Transaction.java:37-59`
- `n6 | boa:svc:exportsvc | Service | inferred | requirement.md: three new HTTP routes`
- `n7 | boa:ep:exportsvc:POST:/exports | Endpoint | inferred | requirement.md (route path and verb are a design hypothesis)`
- `n8 | boa:ep:exportsvc:GET:/exports/:jobId | Endpoint | inferred | requirement.md (route path and verb are a design hypothesis)`
- `n9 | boa:ep:exportsvc:GET:/exports/:jobId/download | Endpoint | inferred | requirement.md (route path and verb are a design hypothesis)`
- `n10 | boa:fn:exportsvc.ExportController.requestExport | Function | inferred | requirement.md (design hypothesis)`
- `n11 | boa:fn:exportsvc.ExportController.getStatus | Function | inferred | requirement.md (design hypothesis)`
- `n12 | boa:fn:exportsvc.ExportController.download | Function | inferred | requirement.md (design hypothesis)`
- `n13 | boa:fn:exportsvc.ExportProcessor.process | Function | inferred | requirement.md: generated asynchronously; H2`
- `n14 | boa:data:export-job | DataAsset | inferred | H1, H2, H3 (design hypothesis)`
- `n15 | boa:data:export-file | DataAsset | inferred | requirement.md`
- `n16 | boa:data:export-audit-event | DataAsset | declared | H4`
- `n17 | boa:op:request-export | Operation | declared | H1, H3`
- `n18 | boa:op:retrieve-export | Operation | declared | H1`
- `n19 | boa:op:process-export | Operation | declared | H2`
- `n20 | boa:state:export-requested | State | declared | H2`
- `n21 | boa:state:export-ready | State | declared | H2`
- `n22 | boa:state:export-failed | State | declared | H2`
- `n23 | boa:inv:h1-request-retrieve | Invariant | declared | domain pack H v0.1, H1`
- `n24 | boa:inv:h2-process | Invariant | declared | domain pack H v0.1, H2`
- `n25 | boa:inv:h3-repeat-request | Invariant | declared | domain pack H v0.1, H3`
- `n26 | boa:inv:h4-audit | Invariant | declared | domain pack H v0.1, H4`
- `n27 | boa:ctl:export-current-ownership-check | Control | inferred | H1`
- `n28 | boa:ctl:export-requester-binding | Control | inferred | H1`
- `n29 | boa:ctl:export-processor-only-transition | Control | inferred | H2`
- `n30 | boa:ctl:export-request-key-scope | Control | inferred | H3`
- `n31 | boa:ctl:export-audit-event | Control | inferred | H4`
- `n32 | boa:ctl:export-range-limit | Control | inferred | requirement.md: up to the last 30 days`
- `n33 | boa:ctl:csv-formula-neutralize | Control | inferred | design hypothesis from CSV output`
- `n34 | boa:tc:export-request-bola | ThreatCandidate | inferred | inferred from account id in request`
- `n35 | boa:tc:export-retrieve-stale-owner | ThreatCandidate | inferred | inferred from H1 and job id in route`
- `n36 | boa:tc:export-state-tamper | ThreatCandidate | inferred | inferred from H2`
- `n37 | boa:tc:export-key-collision | ThreatCandidate | inferred | inferred from H3`
- `n38 | boa:tc:export-audit-leak | ThreatCandidate | inferred | inferred from H4`
- `n39 | boa:tc:export-range-abuse | ThreatCandidate | inferred | inferred from async job creation`
- `n40 | boa:tc:export-csv-injection | ThreatCandidate | inferred | inferred from CSV output`
- `n41 | boa:tc:export-history-truncation | ThreatCandidate | inferred | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionCache.java:62,69`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:export-01 | boa:svc:exportsvc | EXPOSES | boa:ep:exportsvc:POST:/exports | inferred | MISSING`
- `boa:e:export-02 | boa:svc:exportsvc | EXPOSES | boa:ep:exportsvc:GET:/exports/:jobId | inferred | MISSING`
- `boa:e:export-03 | boa:svc:exportsvc | EXPOSES | boa:ep:exportsvc:GET:/exports/:jobId/download | inferred | MISSING`
- `boa:e:export-04 | boa:ep:exportsvc:POST:/exports | HANDLED_BY | boa:fn:exportsvc.ExportController.requestExport | inferred | MISSING`
- `boa:e:export-05 | boa:ep:exportsvc:GET:/exports/:jobId | HANDLED_BY | boa:fn:exportsvc.ExportController.getStatus | inferred | MISSING`
- `boa:e:export-06 | boa:ep:exportsvc:GET:/exports/:jobId/download | HANDLED_BY | boa:fn:exportsvc.ExportController.download | inferred | MISSING`
- `boa:e:export-07 | boa:actor:customer | INVOKES | boa:ep:exportsvc:POST:/exports | inferred | MISSING`
- `boa:e:export-08 | boa:actor:customer | INVOKES | boa:ep:exportsvc:GET:/exports/:jobId | inferred | MISSING`
- `boa:e:export-09 | boa:actor:customer | INVOKES | boa:ep:exportsvc:GET:/exports/:jobId/download | inferred | MISSING`
- `boa:e:export-10 | boa:ep:exportsvc:POST:/exports | CROSSES | boa:boundary:frontend-to-backend | inferred | MISSING`
- `boa:e:export-11 | boa:ep:exportsvc:GET:/exports/:jobId | CROSSES | boa:boundary:frontend-to-backend | inferred | MISSING`
- `boa:e:export-12 | boa:ep:exportsvc:GET:/exports/:jobId/download | CROSSES | boa:boundary:frontend-to-backend | inferred | MISSING`
- `boa:e:export-13 | boa:fn:exportsvc.ExportController.requestExport | WRITES | boa:data:export-job | inferred | MISSING`
- `boa:e:export-14 | boa:fn:exportsvc.ExportProcessor.process | READS | boa:data:ledger-db.transactions | inferred | MISSING`
- `boa:e:export-15 | boa:fn:exportsvc.ExportProcessor.process | WRITES | boa:data:export-file | inferred | MISSING`
- `boa:e:export-16 | boa:fn:exportsvc.ExportProcessor.process | WRITES | boa:data:export-job | inferred | MISSING`
- `boa:e:export-17 | boa:fn:exportsvc.ExportController.download | READS | boa:data:export-file | inferred | MISSING`
- `boa:e:export-18 | boa:fn:exportsvc.ExportController.getStatus | READS | boa:data:export-job | inferred | MISSING`
- `boa:e:export-19 | boa:fn:exportsvc.ExportController.download | READS | boa:data:export-job | inferred | MISSING`
- `boa:e:export-20 | boa:fn:exportsvc.ExportController.requestExport | WRITES | boa:data:export-audit-event | inferred | MISSING`
- `boa:e:export-21 | boa:fn:exportsvc.ExportController.getStatus | WRITES | boa:data:export-audit-event | inferred | MISSING`
- `boa:e:export-22 | boa:fn:exportsvc.ExportController.download | WRITES | boa:data:export-audit-event | inferred | MISSING`
- `boa:e:export-23 | boa:fn:exportsvc.ExportController.requestExport | IMPLEMENTS | boa:op:request-export | inferred | MISSING`
- `boa:e:export-24 | boa:fn:exportsvc.ExportController.download | IMPLEMENTS | boa:op:retrieve-export | inferred | MISSING`
- `boa:e:export-25 | boa:fn:exportsvc.ExportProcessor.process | IMPLEMENTS | boa:op:process-export | inferred | MISSING`
- `boa:e:export-26 | boa:op:request-export | SUBJECT_TO | boa:inv:h1-request-retrieve | declared | MISSING`
- `boa:e:export-27 | boa:op:request-export | SUBJECT_TO | boa:inv:h3-repeat-request | declared | MISSING`
- `boa:e:export-28 | boa:op:request-export | SUBJECT_TO | boa:inv:h4-audit | declared | MISSING`
- `boa:e:export-29 | boa:op:retrieve-export | SUBJECT_TO | boa:inv:h1-request-retrieve | declared | MISSING`
- `boa:e:export-30 | boa:op:retrieve-export | SUBJECT_TO | boa:inv:h4-audit | declared | MISSING`
- `boa:e:export-31 | boa:op:process-export | SUBJECT_TO | boa:inv:h2-process | declared | MISSING`
- `boa:e:export-32 | boa:state:export-requested | TRANSITIONS_TO | boa:state:export-ready | declared | MISSING`
- `boa:e:export-33 | boa:state:export-requested | TRANSITIONS_TO | boa:state:export-failed | declared | MISSING`
- `boa:e:export-34 | boa:fn:exportsvc.ExportController.requestExport | REQUIRES | boa:ctl:jwt-rs256-verify | inferred | MISSING`
- `boa:e:export-35 | boa:fn:exportsvc.ExportController.requestExport | REQUIRES | boa:ctl:acct-claim-match | inferred | MISSING`
- `boa:e:export-36 | boa:fn:exportsvc.ExportController.requestExport | REQUIRES | boa:ctl:export-current-ownership-check | declared | MISSING`
- `boa:e:export-37 | boa:fn:exportsvc.ExportController.requestExport | REQUIRES | boa:ctl:export-request-key-scope | declared | MISSING`
- `boa:e:export-38 | boa:fn:exportsvc.ExportController.requestExport | REQUIRES | boa:ctl:export-range-limit | declared | MISSING`
- `boa:e:export-39 | boa:fn:exportsvc.ExportController.requestExport | REQUIRES | boa:ctl:export-audit-event | declared | MISSING`
- `boa:e:export-40 | boa:fn:exportsvc.ExportController.getStatus | REQUIRES | boa:ctl:jwt-rs256-verify | inferred | MISSING`
- `boa:e:export-41 | boa:fn:exportsvc.ExportController.download | REQUIRES | boa:ctl:jwt-rs256-verify | inferred | MISSING`
- `boa:e:export-42 | boa:fn:exportsvc.ExportController.download | REQUIRES | boa:ctl:export-requester-binding | declared | MISSING`
- `boa:e:export-43 | boa:fn:exportsvc.ExportController.download | REQUIRES | boa:ctl:export-current-ownership-check | declared | MISSING`
- `boa:e:export-44 | boa:fn:exportsvc.ExportController.download | REQUIRES | boa:ctl:export-audit-event | declared | MISSING`
- `boa:e:export-45 | boa:fn:exportsvc.ExportProcessor.process | REQUIRES | boa:ctl:export-processor-only-transition | declared | MISSING`
- `boa:e:export-46 | boa:fn:exportsvc.ExportProcessor.process | REQUIRES | boa:ctl:csv-formula-neutralize | inferred | MISSING`
- `boa:e:export-47 | boa:tc:export-request-bola | VIOLATES | boa:inv:h1-request-retrieve | inferred | MISSING`
- `boa:e:export-48 | boa:tc:export-retrieve-stale-owner | VIOLATES | boa:inv:h1-request-retrieve | inferred | MISSING`
- `boa:e:export-49 | boa:tc:export-state-tamper | VIOLATES | boa:inv:h2-process | inferred | MISSING`
- `boa:e:export-50 | boa:tc:export-key-collision | VIOLATES | boa:inv:h3-repeat-request | inferred | MISSING`
- `boa:e:export-51 | boa:tc:export-audit-leak | VIOLATES | boa:inv:h4-audit | inferred | MISSING`
- `boa:e:export-52 | boa:tc:export-request-bola | MITIGATED_BY | boa:ctl:export-current-ownership-check | inferred | MISSING`
- `boa:e:export-53 | boa:tc:export-retrieve-stale-owner | MITIGATED_BY | boa:ctl:export-requester-binding | inferred | MISSING`
- `boa:e:export-54 | boa:tc:export-retrieve-stale-owner | MITIGATED_BY | boa:ctl:export-current-ownership-check | inferred | MISSING`
- `boa:e:export-55 | boa:tc:export-state-tamper | MITIGATED_BY | boa:ctl:export-processor-only-transition | inferred | MISSING`
- `boa:e:export-56 | boa:tc:export-key-collision | MITIGATED_BY | boa:ctl:export-request-key-scope | inferred | MISSING`
- `boa:e:export-57 | boa:tc:export-audit-leak | MITIGATED_BY | boa:ctl:export-audit-event | inferred | MISSING`
- `boa:e:export-58 | boa:tc:export-range-abuse | MITIGATED_BY | boa:ctl:export-range-limit | inferred | MISSING`
- `boa:e:export-59 | boa:tc:export-csv-injection | MITIGATED_BY | boa:ctl:csv-formula-neutralize | inferred | MISSING`

## Threat candidates → actions in this PR

| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |
|---|---|---|---|---|---|
| HIGH | Request an export for an account the caller does not own | CWE-639 | Derive the customer from the verified token, never from the body. Reject any accountId that is not currently owned by that customer, and record the denial. Reuse the token verification pattern; treat the acct claim match as necessary but not sufficient, because it is a login-time snapshot (userservice.py:272-275). | Test: customer A requesting customer B's account gets a denial and no job is created; denial audit event exists; same test with a tampered or expired token. | DEV-C: independent authorization check of H1 request half. |
| HIGH | Download by non-requester, guessed job id, or after ownership change | CWE-863 | At download require the job's original requester to equal the caller AND current ownership of the job's account; never rely on the job id, and use unguessable job ids. Only deliver state ready. Never deliver to a new owner after a transfer. The file store must not be reachable except through this check. | Tests: different customer denied; original requester denied after ownership change; new owner denied; non-ready job not delivered; direct access to stored file path or URL denied. | DEV-C: independent H1 retrieval check; repeat after any ownership model change. |
| MEDIUM | Job state changed by anyone other than the processor | CWE-841 | Give the three routes no write path to state beyond creating requested. Make ready and failed terminal. Do not accept state or file location from client input. | Tests: no route changes state; a terminal job cannot change; failed job is never delivered. | DEV-C: state machine check against H2. |
| MEDIUM | Request key reuse across customers or ranges, or concurrent duplicates | CWE-362 | After the ownership check, scope the key to customer plus account with a uniqueness guarantee at storage level. Same key and same range returns the original job and status, even if failed; different range is a conflict; never overwrite. | Tests: same key and range returns the first job; same key and different range conflicts; another customer using the same key gets a separate job; concurrent duplicate requests create one job; a denied ownership check creates no key record. | DEV-C: concurrency and idempotency check of H3. |
| MEDIUM | Audit or logs capture content, credentials or raw account numbers | CWE-532 | Audit only operation, outcome, opaque request reference and event time for accepted and denied decisions. Keep tokens, report content and raw account numbers out of audit and application logs. Do not let audit access reach the download route. Note the existing code logs only generic messages on denial (TransactionHistoryController.java:178-179). | Tests: audit record fields exactly as H4 for accepted and denied cases; log capture contains no token, account number or CSV content; an audit-only role cannot download. | DEV-C: log and audit content scan. |
| MEDIUM | Oversized ranges or request floods exhaust processor, database or storage | CWE-770 | Validate the range server-side (end not in the future, at most 30 days back) and bound per-customer pending jobs and file size. Reject invalid input before any write. Rate limiting precedent: userservice.py:151, 252. | Tests: range over 30 days, reversed, malformed and future ranges rejected with no job written; per-customer limit enforced. | DEV-C: input validation and resource limit check. |
| LOW | Formula injection through CSV cell content | CWE-1236 | Neutralize cells that begin with =, +, - or @ in any free-text field. Which fields are free text is UNKNOWN (Q8). | Test: a transaction field starting with = is neutralized in the CSV. | DEV-C: output encoding check. |
| LOW | Export built from the capped history cache silently omits transactions |  | Do not reuse the history cache as the data source: it keeps at most HISTORY_LIMIT (default 100) entries per account (TransactionCache.java:62,69) and findForAccount has no date filter (TransactionRepository.java:38-44). Use a date-bounded read and show completeness in the result. | Test: an account with more than 100 transactions in the range exports all of them. | DEV-C: functional completeness check; not a security control. |

## Control gaps (REQUIRES without ENFORCES)

- `boa:e:export-34`: `boa:fn:exportsvc.ExportController.requestExport` → `boa:ctl:jwt-rs256-verify`. Baseline control exists only in transactionhistory; new route has no enforcement yet.
- `boa:e:export-35`: `boa:fn:exportsvc.ExportController.requestExport` → `boa:ctl:acct-claim-match`. Baseline control exists only on the history route; the new route must repeat it, and it is not sufficient for H1.
- `boa:e:export-36`: `boa:fn:exportsvc.ExportController.requestExport` → `boa:ctl:export-current-ownership-check`. No current-ownership control exists in the mapped source; new work, source of truth UNKNOWN (Q1).
- `boa:e:export-37`: `boa:fn:exportsvc.ExportController.requestExport` → `boa:ctl:export-request-key-scope`. H3 control not yet implemented.
- `boa:e:export-38`: `boa:fn:exportsvc.ExportController.requestExport` → `boa:ctl:export-range-limit`. Range validation not yet implemented; boundary rules are Q6.
- `boa:e:export-39`: `boa:fn:exportsvc.ExportController.requestExport` → `boa:ctl:export-audit-event`. No audit mechanism exists in the mapped source.
- `boa:e:export-40`: `boa:fn:exportsvc.ExportController.getStatus` → `boa:ctl:jwt-rs256-verify`. Not yet enforced on the new route; who may read status is Q2.
- `boa:e:export-41`: `boa:fn:exportsvc.ExportController.download` → `boa:ctl:jwt-rs256-verify`. Not yet enforced on the new route.
- `boa:e:export-42`: `boa:fn:exportsvc.ExportController.download` → `boa:ctl:export-requester-binding`. H1 requester binding not yet implemented.
- `boa:e:export-43`: `boa:fn:exportsvc.ExportController.download` → `boa:ctl:export-current-ownership-check`. H1 current-ownership check at retrieval not yet implemented; Q1.
- `boa:e:export-44`: `boa:fn:exportsvc.ExportController.download` → `boa:ctl:export-audit-event`. H4 audit of accepted and denied downloads not yet implemented.
- `boa:e:export-45`: `boa:fn:exportsvc.ExportProcessor.process` → `boa:ctl:export-processor-only-transition`. H2 control not yet implemented.
- `boa:e:export-46`: `boa:fn:exportsvc.ExportProcessor.process` → `boa:ctl:csv-formula-neutralize`. CSV output encoding not yet implemented.

## Open questions (UNKNOWN)

| ID | Question | Why unknown | Owner |
|---|---|---|---|
| Q1 | What is the source of truth for current account ownership, and how does the export service query it? | H1 needs current ownership at request and at retrieval. The only account binding in the mapped source is the acct claim set at login (userservice.py:272-275), which cannot show a later ownership change. No ownership lookup was supplied. | domain owner (D04) and platform team |
| Q2 | Who may read job status, and is a status read audited? | H1 covers request and retrieval only. Independent status access is a separate decision, and status can reveal that an account had an export. | domain owner (D04) |
| Q3 | How long are export files and job records kept, and who deletes them? | Retention is excluded from the H v0.1 scope, and the requirement is silent. | domain owner (D04) |
| Q4 | How are joint accounts, delegation and retry of failed jobs with a new key handled? | All three are excluded from H v0.1. Until decided, the proposal assumes a single owner and no retry. | domain owner (D04) |
| Q5 | Which service hosts the routes, how does the frontend reach them, where are jobs and files stored, and how does the processor read transactions? | Not in the requirement. The map covers only history read, contacts and ledger write paths. The new service, routing and data-read edges are design hypotheses. | architecture owner |
| Q6 | Date range rules: inclusive bounds, time zone, future dates, and reject or clamp when more than 30 days? | Requirement says up to the last 30 days only. H3 also needs a definition of same date range. | product owner |
| Q7 | How is the request key supplied, is it mandatory, and what are the response codes for denial, conflict and unknown job? | H3 assumes a key but the requirement does not define one. Denial codes decide whether job existence is revealed. | product and domain owner (D04) |
| Q8 | Which exported fields are free text, and may the CSV contain raw account numbers? | H4 excludes raw account numbers from audit only; report columns are not defined. The Transaction model has from/to account and routing numbers (Transaction.java:37-59). | domain owner (D04) |
| Q9 | Who are audit reviewers, how are they authenticated, and where is the audit store? | H4 says audit access never grants retrieval but does not define the role or store; no audit mechanism was found in mapped source. | domain owner (D04) and security owner |

## Domain rules applied

- H1 · history-export-h0.1 (H v0.1) · approval: D04 owner approval pending
- H2 · history-export-h0.1 (H v0.1) · approval: D04 owner approval pending
- H3 · history-export-h0.1 (H v0.1) · approval: D04 owner approval pending
- H4 · history-export-h0.1 (H v0.1) · approval: D04 owner approval pending

Coverage: read 13 paths. Baseline map is partial (history read, contacts, ledger write). Source was read selectively, not exhaustively. Frontend routing, deployment manifests, ledger DB schema and any ownership data were not examined. Everything under exportsvc is a design hypothesis (inferred, evidence MISSING). Nothing is verified. Repository tooling (skills/, tools/atlas_map.py) was not available to this run, so the proposal has not been schema-validated.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
