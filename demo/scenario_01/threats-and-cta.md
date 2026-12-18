# Scenario 01 · Threat candidates → call to action

> DRAFT · every row is a **candidate** from static reasoning, not a finding. No exploitation, no runtime check. Severity hints are for ordering the conversation only.

How to read: each row ties a map change to **one action the developer can take in the same PR**, the **evidence a reviewer should expect**, and a **hint for later pipeline stages** (generic; the later stages keep doing their own job).

| ID | Threat candidate (CWE) | Where on the map | Hint | CTA for the developer (same PR) | Evidence the reviewer should see | Hint for later stages |
|---|---|---|---|---|---|---|
| tc.p5 | New routes ship without token check or account binding (CWE-306) | e.p27–e.p31 dotted edges | HIGH | Reuse the existing RS256 verify and `acct` claim check on all three new routes; do not write a second implementation | Each new handler shows verify-then-bind before any data access; a test with a token for another account is rejected | Static analysis: look at the new handler files for missing auth. Dynamic: call every new route with no token, a wrong-account token |
| tc.p1 | Fetch someone else's export by changing `jobId` (CWE-639) | ep.exp.download → ds.export_jobs (e.p15) | HIGH | Look up the job by `jobId` **and** requester; never by id alone | Query/predicate includes requester; test: customer B + A's jobId → denied and audited | Dynamic: swap `jobId` between two accounts. Hand over this route list |
| tc.p2 | Export delivered after ownership changed (CWE-863) | inv.H1 on op.retrieve_export | HIGH | At retrieval check original requester **and** current owner of the account | Test: A requests, account moves to C, both A and C are denied (H1) | Dynamic: repeat after an ownership change fixture (needs approved test data) |
| tc.p3 | Idempotency key collides across customers or ranges (CWE-639) | op.request_export, inv.H3 | MED | Scope the key to customer+account after the ownership check; same key + different range returns conflict, never overwrite | Test: two customers, same key; same customer, same key, different range | Dynamic: replay requests with reused keys |
| tc.p4 | Unbounded export exhausts ledger-db or the processor (CWE-770) | e.p11, bypasses ctl.history_limit | MED | Bound date range and row count, limit concurrent jobs per customer, read in pages | Config/constants visible in the PR; test at the limit and just over | Dynamic/perf: concurrent requests at the cap. Needs an approved environment |
| tc.p6 | A non-processor actor flips job state (CWE-285) | inv.H2, e.p14 | MED | Make `ready`/`failed` writable only by the processor identity; terminal states immutable | State-transition test through the request path is rejected | Static: grep writes to the state column |
| tc.p7 | Account numbers or content leak through audit or logs (CWE-532) | ds.audit_log, inv.H4 | MED | Log operation, outcome, opaque request ref, time only | Sample audit entry and a log test that raw account numbers never appear | Static: logging statements near export code |
| tc.p8 | CSV formula injection (CWE-1236) | ds.export_files | LOW | Neutralise cells starting with `= + - @` anyway; do not rely on contact-label validation staying as is | Unit test with `=cmd`, `+1`, `-1`, `@x` values | Static: confirm no new text field is added to rows |

## Why tc.p8 is LOW and shown anyway
The baseline map shows the only free-text value that reaches a transaction row is the contact label, validated by `^[0-9a-zA-Z][0-9a-zA-Z ]{0,29}$` (`contacts.py:170`). Formula characters cannot get in today. The map **lowers** this threat's priority instead of raising an alarm, and tells the developer the cheap defence-in-depth step. A tool that lists CWE-1236 for every CSV feature would not make that distinction.

## What this tells a decision maker
- 3 of 8 candidates are HIGH, and **all three come from the delta itself**, not from existing code. Existing history reads already enforce ownership; the risk is the new path not inheriting it.
- Every candidate has an owner action that fits in the same PR. None needs a new tool.
- None of the above claims that a vulnerability exists. It says: *these are the places where the design is most likely to go wrong, and these are the checks to ask for.*
