# Security review: export transaction history

**Draft for review.** The export routes must not ship without checks on who owns each job and, at download, who owns the account now. I found no way in the source read to look up current ownership (Q2), so rule H1 can't yet be met.

- **Mode:** a change to a mapped project, based on `boa-f86183a-c0` (source commit `f86183a`).
- **Rules:** H1–H4 from the history-export H v0.1 pack; owner approval (D04) is still pending.
- **Assumption:** the three routes live in `transactionhistory`, with the browser reaching them through `frontend`. The requirement doesn't say this (Q1).

## Threats, actions and evidence

| # | Sev | CWE | Threat | Action in this PR | Evidence for the reviewer |
|---|---|---|---|---|---|
| T01 | HIGH | 639 | Another customer reads a job's status or file by ID | Store requester and account on the job, and check both on every read. Unknown and foreign IDs get the same response | Customer B gets "not found" for A's job on status and download |
| T02 | HIGH | 862 | Export requested for someone else's account | Verify the token, match the account to `acct` and check current ownership before any lookup or write | Foreign account and missing, expired or forged tokens are denied; no job is created; denial is audited |
| T03 | HIGH | 863 | File delivered after ownership changed, because the token's `acct` claim is stale | At download, require the original requester and current ownership from the authoritative source. Deny if it is unavailable | After an ownership change, neither old nor new owner can download, even with a valid token |
| T04 | HIGH | 552 | CSV readable without the download route | Private storage, unguessable server-generated names, no public links, temporary files cleaned up | Storage config review; test that no direct URL serves the file |
| T05 | MEDIUM | – | Export silently truncated, or includes another bank's account with the same number | New date-bounded query that keeps the account **and** routing number filter. Don't use the history cache or its 100-row default limit | Tests with over 100 rows, a foreign routing number and boundary dates |
| T06 | MEDIUM | 770 | Exports exhaust the database, workers or storage | Bounded queue and workers, per-customer job cap, row and file caps, paged reads (values: Q7) | Over-limit and full-queue requests are rejected cleanly |
| T07 | MEDIUM | 20 | Bad date range or request key | Strict parsing, ordered range within 30 days, bounded key, parameterized queries | Reversed, future, too-long and malformed inputs write nothing |
| T08 | MEDIUM | 362 | Duplicate jobs, or a key shared across customers (H3) | Unique constraint on customer, account and key. Same range returns the original job, even if failed; a different range is a conflict | Parallel requests give one job; a conflict leaves it unchanged |
| T09 | MEDIUM | 362 | Illegal state change or partial file (H2) | Only the processor moves `requested` to `ready` or `failed`, atomically. Publish the file before marking `ready`. Handle jobs stuck after a restart | Final states can't change; only `ready` downloads; a crash mid-write never yields `ready` |
| T10 | MEDIUM | 352 | Forged cross-site export request | The frontend POST verifies the token, then CSRF. No job creation on GET | Bad CSRF token or foreign Origin gets 403 with no backend call |
| T11 | MEDIUM | 532, 778 | Audit missing, or audit and logs leak data (H4) | Record operation, outcome, opaque reference and time, for accepted and denied requests. No rows, tokens or raw account numbers | Log-capture tests on both paths |
| T12 | MEDIUM | 613 | A copied token still works after logout (existing issue). Logout only deletes cookies (`src/frontend/frontend.py:711`) | No download links or tokens that outlive the session; ticket revocation separately | Expired token can't download; ticket exists |
| T13 | LOW | 1236 | Spreadsheet formula injection if free text, such as contact labels, is added | CSV library, fixed columns, neutralize risky leading characters in text | Writer test with hostile text |
| T14 | LOW | 525 | Download gets cached, or its filename leaks the account number | `no-store`, `attachment`, `nosniff`, server-generated filename, preserved through the proxy | Header assertions at the frontend |
| T15 | LOW | 321 | CSRF key falls back to the public key (existing issue, `src/frontend/frontend.py:724`) | Confirm `CSRF_SECRET` is set; track removing the fallback | Deployment config showing the secret |

## Existing controls to reuse

`TH` = `src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory`

| Control | Where |
|---|---|
| Bearer token verification | `TH/TransactionHistoryController.java:175` |
| Requested account must equal the `acct` claim (not a current-ownership check) | `TH/TransactionHistoryController.java:177` |
| Account and routing number filter in the history query | `TH/TransactionRepository.java:38` |
| Frontend token signature check | `src/frontend/frontend.py:751`, used at `:223` |
| Origin and CSRF token check | `src/frontend/frontend.py:727`, used at `:227` |
| Cookie flags: `HttpOnly`, `SameSite=Lax`, `Secure` only under HTTPS | `src/frontend/frontend.py:503` |

Don't copy two habits from the existing route: it returns 401 for an authorization failure (`TH/TransactionHistoryController.java:180`), and it logs account IDs at debug level (`:111`).

**Control gaps:** all 19 required links from the new routes, proxy and processor are still unmet, since none of that code exists. Current-ownership checking also has no existing control to reuse.

## Open questions (all UNKNOWN)

| # | Question | Why it can't be decided | Owner |
|---|---|---|---|
| Q1 | Which service hosts the routes, jobs and files? | Not stated; no export storage seen | Developer, architect |
| Q2 | What is the authoritative source of current ownership? | `acct` is fixed at login; no lookup route seen | Domain and userservice owners |
| Q3 | How long are files kept, and can they be downloaded again? | Retention is outside the pack | Domain owner |
| Q4 | Can a failed job be retried with a new key? | Outside the pack | Domain owner |
| Q5 | Are joint or delegated accounts possible? | Outside the pack; grant no such access meanwhile | Domain owner |
| Q6 | "Last 30 days" from today, or any 30-day span? Which time zone and bounds? | Wording is ambiguous | Product owner |
| Q7 | What rate, concurrency and size limits apply? | No policy supplied | Service owner |
| Q8 | Can the requester still see status after ownership changes? | H1 doesn't cover status | Domain owner |
| Q9 | Where do audit events go, who reads them, and for how long? | No audit sink seen | Audit owner |
| Q10 | Is H v0.1 approved? | D04 is pending | Domain owner |

## Not done
- **`/atlas` command:** it isn't installed here, so I followed the skill and contract text supplied in the session.
- **Vendoring:** `skills/atlas/` isn't in this folder. I didn't create it, because you also asked for exactly one written file.
- **Validation and Markdown view:** I have no shell tool, and I found no `tools/atlas_map.py` in this folder. The proposal is unvalidated.
- **Commit and PR:** nothing was committed; this folder isn't a git repository.
- **Coverage:** I didn't review JWT verifier setup, deployment config, the database schema or existing tests.

Once you have the tool, run `python3 -I tools/atlas_map.py validate .atlas .atlas/proposals/atlas/transaction-history-export-p1.json`.

**Proposal:** `.atlas/proposals/atlas/transaction-history-export-p1.json`

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`