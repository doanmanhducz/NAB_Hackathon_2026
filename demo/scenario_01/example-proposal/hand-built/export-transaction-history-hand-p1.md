# ATLAS proposal · Export transaction history (hand-built reference)

> Generated from `export-transaction-history-hand-p1.json` by `atlas_map.py`. Do not edit. Agents read the JSON.
> proposal `export-transaction-history-hand-p1` · status `proposed` · parent `boa-f86183a-b0` · source `f86183a9952882d77c8ed30f8e48f051ec585c51` · +33 nodes, +48 edges, -0 nodes, -0 edges

Customer requests an async export of one account and date range; request, status and download routes. Hand-built in a guided text session; kept as a reference next to the generated proposal.

Grey = parent revision context · blue = proposed · red = threat candidate · dashed red edge = required control not enforced.

```mermaid
flowchart LR
  n1["Actor: Authenticated bank customer"]
  n2["Control: Path accountId must equal token acct claim"]
  n3["Control: Contact label must match ^ 0-9a-zA-Z 0-9a-zA-Z…"]
  n4["Control: JWT signature verified with RS256 public key"]
  n5["DataAsset: ledger-db transactions"]
  n6["Service: export"]
  n7["Endpoint: /exports"]
  n8["Endpoint: /exports/ jobId"]
  n9["Endpoint: /exports/ jobId /file"]
  n10["Function: export.create"]
  n11["Function: export.processor"]
  n12["Function: export.download"]
  n13["Operation: Request export for one account and date range"]
  n14["Operation: Process export job"]
  n15["Operation: Retrieve completed export"]
  n16["DataAsset: export job records (state, requester, account,…"]
  n17["DataAsset: generated export files"]
  n18["DataAsset: export audit events (no content, no raw accoun…"]
  n19["Boundary: Processor to ledger-db read path"]
  n20["Invariant: Check current ownership at request at retrieva…"]
  n21["Invariant: Only the processor moves requested to ready/fa…"]
  n22["Invariant: Request key scoped to customer+account same ke…"]
  n23["Invariant: Audit accepted and denied decisions exclude co…"]
  n24["Control: Re-check requester and CURRENT ownership on ev…"]
  n25["Control: Scope idempotency key to customer+account afte…"]
  n26["Control: Bound date range, row count and concurrent job…"]
  n27["Control: State transitions writable only by processor i…"]
  n28["Control: Audit and logs carry opaque request ref only"]
  n29["Control: Neutralise leading = + - @ in any text cell at…"]
  n30["ThreatCandidate: Fetch another customer's export by jobId"]
  n31["ThreatCandidate: Export delivered after account ownership chang…"]
  n32["ThreatCandidate: Idempotency key collides across customers or r…"]
  n33["ThreatCandidate: Unbounded export exhausts ledger-db or process…"]
  n34["ThreatCandidate: New routes ship without token verification or …"]
  n35["ThreatCandidate: Non-processor actor flips job state"]
  n36["ThreatCandidate: Account numbers or content leak via audit or l…"]
  n37["ThreatCandidate: CSV formula injection via text cell"]
  n38["Function: export.status"]
  n1 -->|p01 INVOKES| n7
  n1 -->|p02 INVOKES| n8
  n1 -->|p03 INVOKES| n9
  n6 -->|p04 EXPOSES| n7
  n6 -->|p05 EXPOSES| n8
  n6 -->|p06 EXPOSES| n9
  n7 -->|p07 HANDLED_BY| n10
  n9 -->|p08 HANDLED_BY| n12
  n10 -->|p09 WRITES| n16
  n10 -->|p10 WRITES| n18
  n11 -->|p11 READS| n5
  n11 -->|p12 CROSSES| n19
  n11 -->|p13 WRITES| n17
  n11 -->|p14 WRITES| n16
  n12 -->|p15 READS| n16
  n12 -->|p16 READS| n17
  n12 -->|p17 WRITES| n18
  n10 -->|p18 IMPLEMENTS| n13
  n11 -->|p19 IMPLEMENTS| n14
  n12 -->|p20 IMPLEMENTS| n15
  n13 -->|p21 SUBJECT_TO| n20
  n13 -->|p22 SUBJECT_TO| n22
  n13 -->|p23 SUBJECT_TO| n23
  n15 -->|p24 SUBJECT_TO| n20
  n15 -->|p25 SUBJECT_TO| n23
  n14 -->|p26 SUBJECT_TO| n21
  n7 -.->|p27 REQUIRES| n4
  n8 -.->|p28 REQUIRES| n4
  n9 -.->|p29 REQUIRES| n4
  n7 -.->|p30 REQUIRES| n2
  n9 -.->|p31 REQUIRES| n2
  n30 -->|p32 VIOLATES| n20
  n30 -->|p33 MITIGATED_BY| n24
  n31 -->|p34 VIOLATES| n20
  n31 -->|p35 MITIGATED_BY| n24
  n32 -->|p36 VIOLATES| n22
  n32 -->|p37 MITIGATED_BY| n25
  n33 -->|p38 HAS_EFFECT| n5
  n33 -->|p39 MITIGATED_BY| n26
  n34 -->|p40 HAS_EFFECT| n9
  n34 -->|p41 MITIGATED_BY| n2
  n35 -->|p42 VIOLATES| n21
  n35 -->|p43 MITIGATED_BY| n27
  n36 -->|p44 VIOLATES| n23
  n36 -->|p45 MITIGATED_BY| n28
  n37 -->|p46 MITIGATED_BY| n3
  n37 -->|p47 MITIGATED_BY| n29
  n8 -->|p48 HANDLED_BY| n38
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
  class n30 threat
  class n31 threat
  class n32 threat
  class n33 threat
  class n34 threat
  class n35 threat
  class n36 threat
  class n37 threat
  class n38 new
  linkStyle 26 stroke:#B3261E,stroke-width:2px
  linkStyle 27 stroke:#B3261E,stroke-width:2px
  linkStyle 28 stroke:#B3261E,stroke-width:2px
  linkStyle 29 stroke:#B3261E,stroke-width:2px
  linkStyle 30 stroke:#B3261E,stroke-width:2px
```

**Node key** · `alias | stable ID | type | certainty | provenance`

- `n1 | boa:actor:customer | Actor | declared | declared: app purpose`
- `n2 | boa:ctl:acct-claim-match | Control | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175-182`
- `n3 | boa:ctl:contact-label-regex | Control | extracted | boa@f86183a:src/accounts/contacts/contacts.py:170`
- `n4 | boa:ctl:jwt-rs256-verify | Control | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/JWTVerifierGenerator.java:60`
- `n5 | boa:data:ledger-db.transactions | DataAsset | extracted | boa@f86183a:src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/Transaction.java:37-59`
- `n6 | boa:svc:export | Service | declared | requirement: export transaction history`
- `n7 | boa:ep:export:POST:/exports | Endpoint | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H1,H3`
- `n8 | boa:ep:export:GET:/exports/:jobId | Endpoint | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H2`
- `n9 | boa:ep:export:GET:/exports/:jobId/file | Endpoint | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H1`
- `n10 | boa:fn:export.create | Function | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending)`
- `n11 | boa:fn:export.processor | Function | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H2`
- `n12 | boa:fn:export.download | Function | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H1`
- `n13 | boa:op:request-export | Operation | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending)`
- `n14 | boa:op:process-export | Operation | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending)`
- `n15 | boa:op:retrieve-export | Operation | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending)`
- `n16 | boa:data:export-jobs | DataAsset | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H2,H3`
- `n17 | boa:data:export-files | DataAsset | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending)`
- `n18 | boa:data:export-audit-log | DataAsset | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H4`
- `n19 | boa:boundary:processor-to-ledger-db | Boundary | inferred | inferred from design`
- `n20 | boa:inv:H1 | Invariant | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H1`
- `n21 | boa:inv:H2 | Invariant | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H2`
- `n22 | boa:inv:H3 | Invariant | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H3`
- `n23 | boa:inv:H4 | Invariant | declared | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H4`
- `n24 | boa:ctl:p-owner-recheck | Control | declared | proposed mitigation`
- `n25 | boa:ctl:p-key-scope | Control | declared | proposed mitigation`
- `n26 | boa:ctl:p-row-cap | Control | declared | proposed mitigation`
- `n27 | boa:ctl:p-processor-only | Control | declared | proposed mitigation`
- `n28 | boa:ctl:p-audit-redact | Control | declared | proposed mitigation`
- `n29 | boa:ctl:p-csv-escape | Control | declared | proposed mitigation`
- `n30 | boa:tc:export-bola-jobid | ThreatCandidate | inferred | inferred from delta`
- `n31 | boa:tc:export-after-ownership-change | ThreatCandidate | inferred | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H1 scenario`
- `n32 | boa:tc:export-key-collision | ThreatCandidate | inferred | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H3`
- `n33 | boa:tc:export-unbounded | ThreatCandidate | inferred | TransactionCache.java:62 vs new read path`
- `n34 | boa:tc:export-routes-without-auth | ThreatCandidate | inferred | control gap in this delta`
- `n35 | boa:tc:export-state-tamper | ThreatCandidate | inferred | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H2`
- `n36 | boa:tc:export-audit-leak | ThreatCandidate | inferred | domain-packs/history-export.md (public synthetic; D04 owner approval pending) H4`
- `n37 | boa:tc:export-csv-formula | ThreatCandidate | inferred | contacts.py:170`
- `n38 | boa:fn:export.status | Function | declared | domain-packs/history-export.md H2 (status), open decision`

**Edge key** · `edge ID | source | relation | target | certainty | evidence`

- `boa:e:p01 | boa:actor:customer | INVOKES | boa:ep:export:POST:/exports | declared | MISSING`
- `boa:e:p02 | boa:actor:customer | INVOKES | boa:ep:export:GET:/exports/:jobId | declared | MISSING`
- `boa:e:p03 | boa:actor:customer | INVOKES | boa:ep:export:GET:/exports/:jobId/file | declared | MISSING`
- `boa:e:p04 | boa:svc:export | EXPOSES | boa:ep:export:POST:/exports | declared | MISSING`
- `boa:e:p05 | boa:svc:export | EXPOSES | boa:ep:export:GET:/exports/:jobId | declared | MISSING`
- `boa:e:p06 | boa:svc:export | EXPOSES | boa:ep:export:GET:/exports/:jobId/file | declared | MISSING`
- `boa:e:p07 | boa:ep:export:POST:/exports | HANDLED_BY | boa:fn:export.create | declared | MISSING`
- `boa:e:p08 | boa:ep:export:GET:/exports/:jobId/file | HANDLED_BY | boa:fn:export.download | declared | MISSING`
- `boa:e:p09 | boa:fn:export.create | WRITES | boa:data:export-jobs | declared | MISSING`
- `boa:e:p10 | boa:fn:export.create | WRITES | boa:data:export-audit-log | declared | MISSING`
- `boa:e:p11 | boa:fn:export.processor | READS | boa:data:ledger-db.transactions | declared | MISSING`
- `boa:e:p12 | boa:fn:export.processor | CROSSES | boa:boundary:processor-to-ledger-db | inferred | MISSING`
- `boa:e:p13 | boa:fn:export.processor | WRITES | boa:data:export-files | declared | MISSING`
- `boa:e:p14 | boa:fn:export.processor | WRITES | boa:data:export-jobs | declared | MISSING`
- `boa:e:p15 | boa:fn:export.download | READS | boa:data:export-jobs | declared | MISSING`
- `boa:e:p16 | boa:fn:export.download | READS | boa:data:export-files | declared | MISSING`
- `boa:e:p17 | boa:fn:export.download | WRITES | boa:data:export-audit-log | declared | MISSING`
- `boa:e:p18 | boa:fn:export.create | IMPLEMENTS | boa:op:request-export | declared | MISSING`
- `boa:e:p19 | boa:fn:export.processor | IMPLEMENTS | boa:op:process-export | declared | MISSING`
- `boa:e:p20 | boa:fn:export.download | IMPLEMENTS | boa:op:retrieve-export | declared | MISSING`
- `boa:e:p21 | boa:op:request-export | SUBJECT_TO | boa:inv:H1 | declared | MISSING`
- `boa:e:p22 | boa:op:request-export | SUBJECT_TO | boa:inv:H3 | declared | MISSING`
- `boa:e:p23 | boa:op:request-export | SUBJECT_TO | boa:inv:H4 | declared | MISSING`
- `boa:e:p24 | boa:op:retrieve-export | SUBJECT_TO | boa:inv:H1 | declared | MISSING`
- `boa:e:p25 | boa:op:retrieve-export | SUBJECT_TO | boa:inv:H4 | declared | MISSING`
- `boa:e:p26 | boa:op:process-export | SUBJECT_TO | boa:inv:H2 | declared | MISSING`
- `boa:e:p27 | boa:ep:export:POST:/exports | REQUIRES | boa:ctl:jwt-rs256-verify | declared | MISSING`
- `boa:e:p28 | boa:ep:export:GET:/exports/:jobId | REQUIRES | boa:ctl:jwt-rs256-verify | declared | MISSING`
- `boa:e:p29 | boa:ep:export:GET:/exports/:jobId/file | REQUIRES | boa:ctl:jwt-rs256-verify | declared | MISSING`
- `boa:e:p30 | boa:ep:export:POST:/exports | REQUIRES | boa:ctl:acct-claim-match | declared | MISSING`
- `boa:e:p31 | boa:ep:export:GET:/exports/:jobId/file | REQUIRES | boa:ctl:acct-claim-match | declared | MISSING`
- `boa:e:p32 | boa:tc:export-bola-jobid | VIOLATES | boa:inv:H1 | inferred | MISSING`
- `boa:e:p33 | boa:tc:export-bola-jobid | MITIGATED_BY | boa:ctl:p-owner-recheck | declared | MISSING`
- `boa:e:p34 | boa:tc:export-after-ownership-change | VIOLATES | boa:inv:H1 | inferred | MISSING`
- `boa:e:p35 | boa:tc:export-after-ownership-change | MITIGATED_BY | boa:ctl:p-owner-recheck | declared | MISSING`
- `boa:e:p36 | boa:tc:export-key-collision | VIOLATES | boa:inv:H3 | inferred | MISSING`
- `boa:e:p37 | boa:tc:export-key-collision | MITIGATED_BY | boa:ctl:p-key-scope | declared | MISSING`
- `boa:e:p38 | boa:tc:export-unbounded | HAS_EFFECT | boa:data:ledger-db.transactions | inferred | MISSING`
- `boa:e:p39 | boa:tc:export-unbounded | MITIGATED_BY | boa:ctl:p-row-cap | declared | MISSING`
- `boa:e:p40 | boa:tc:export-routes-without-auth | HAS_EFFECT | boa:ep:export:GET:/exports/:jobId/file | inferred | MISSING`
- `boa:e:p41 | boa:tc:export-routes-without-auth | MITIGATED_BY | boa:ctl:acct-claim-match | declared | MISSING`
- `boa:e:p42 | boa:tc:export-state-tamper | VIOLATES | boa:inv:H2 | inferred | MISSING`
- `boa:e:p43 | boa:tc:export-state-tamper | MITIGATED_BY | boa:ctl:p-processor-only | declared | MISSING`
- `boa:e:p44 | boa:tc:export-audit-leak | VIOLATES | boa:inv:H4 | inferred | MISSING`
- `boa:e:p45 | boa:tc:export-audit-leak | MITIGATED_BY | boa:ctl:p-audit-redact | declared | MISSING`
- `boa:e:p46 | boa:tc:export-csv-formula | MITIGATED_BY | boa:ctl:contact-label-regex | extracted | MISSING`
- `boa:e:p47 | boa:tc:export-csv-formula | MITIGATED_BY | boa:ctl:p-csv-escape | declared | MISSING`
- `boa:e:p48 | boa:ep:export:GET:/exports/:jobId | HANDLED_BY | boa:fn:export.status | declared | MISSING`

## Threat candidates → actions in this PR

| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |
|---|---|---|---|---|---|
| HIGH | Fetch another customer's export by jobId | CWE-639 | Look up the job by jobId **and** requester; never by id alone | Query/predicate includes requester; test: customer B + A's jobId → denied and audited | Dynamic: swap jobId between two accounts. Hand over this route list |
| HIGH | Export delivered after account ownership changed | CWE-863 | At retrieval check original requester **and** current owner of the account | Test: A requests, account moves to C, both A and C are denied (H1) | Dynamic: repeat after an ownership change fixture (needs approved test data) |
| HIGH | New routes ship without token verification or acct binding | CWE-306 | Reuse the existing RS256 verify and acct claim check on all three new routes; do not write a second implementation | Each new handler shows verify-then-bind before any data access; a test with a token for another account is rejected | Static analysis: look at the new handler files for missing auth. Dynamic: call every new route with no token, a wrong-account token |
| MEDIUM | Idempotency key collides across customers or ranges | CWE-639 | Scope the key to customer+account after the ownership check; same key + different range returns conflict, never overwrite | Test: two customers, same key; same customer, same key, different range | Dynamic: replay requests with reused keys |
| MEDIUM | Unbounded export exhausts ledger-db or processor | CWE-770 | Bound date range and row count, limit concurrent jobs per customer, read in pages | Config/constants visible in the PR; test at the limit and just over | Dynamic/perf: concurrent requests at the cap. Needs an approved environment |
| MEDIUM | Non-processor actor flips job state | CWE-285 | Make ready/failed writable only by the processor identity; terminal states immutable | State-transition test through the request path is rejected | Static: grep writes to the state column |
| MEDIUM | Account numbers or content leak via audit or logs | CWE-532 | Log operation, outcome, opaque request ref, time only | Sample audit entry and a log test that raw account numbers never appear | Static: logging statements near export code |
| LOW (upstream control exists) | CSV formula injection via text cell | CWE-1236 | Neutralise cells starting with = + - @ anyway; do not rely on contact-label validation staying as is | Unit test with =cmd, +1, -1, @x values | Static: confirm no new text field is added to rows |

## Control gaps (REQUIRES without ENFORCES)

- `boa:e:p27`: `boa:ep:export:POST:/exports` → `boa:ctl:jwt-rs256-verify`. new route requires the control; nothing enforces it yet
- `boa:e:p28`: `boa:ep:export:GET:/exports/:jobId` → `boa:ctl:jwt-rs256-verify`. new route requires the control; nothing enforces it yet
- `boa:e:p29`: `boa:ep:export:GET:/exports/:jobId/file` → `boa:ctl:jwt-rs256-verify`. new route requires the control; nothing enforces it yet
- `boa:e:p30`: `boa:ep:export:POST:/exports` → `boa:ctl:acct-claim-match`. new route requires the control; nothing enforces it yet
- `boa:e:p31`: `boa:ep:export:GET:/exports/:jobId/file` → `boa:ctl:acct-claim-match`. new route requires the control; nothing enforces it yet

## Open questions (UNKNOWN)

| ID | Question | Why unknown | Owner |
|---|---|---|---|
| Q1 | Who may read export job status, independently of download? | Domain pack does not say | domain owner (D04) |
| Q2 | Retention of export files and job records | Out of scope in the domain pack | domain owner |

## Domain rules applied

- H1 · history-export H v0.1 · approval: pending D04
- H2 · history-export H v0.1 · approval: pending D04
- H3 · history-export H v0.1 · approval: pending D04
- H4 · history-export H v0.1 · approval: pending D04

Coverage: read 4 paths. Partial static reading of the pinned commit. Nothing run.

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
