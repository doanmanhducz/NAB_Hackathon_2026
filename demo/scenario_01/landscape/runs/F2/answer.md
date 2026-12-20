**Security review: transaction history export (draft, before implementation)**

The main risk is delivering one customer's history to someone who doesn't currently own the account. The domain pack (H v0.1, H1–H4) requires a current-ownership check. I found only an ownership claim set at login, so settle Q1 before building.

`/atlas` isn't installed as a command here, and I found no `skills/atlas/` files in the working directory. I followed the ATLAS instructions and output contract supplied in this session, against map revision `boa-f86183a-c2`.

I assumed the three routes live in `transactionhistory`, reached through the frontend: `POST /exports`, `GET /exports/{jobId}` and `GET /exports/{jobId}/file`. These names are mine.

## Threats

| Severity | Threat (CWE) | Action in this PR | Evidence a reviewer should see |
|---|---|---|---|
| **HIGH** | Another customer's account, job or file is reached by changing an ID (CWE-639) | Verify the JWT. Match the account to `acct` and the stored requester to `user`. Use unguessable job IDs and the same response for unknown and foreign jobs. | Two-customer tests on all three routes; denied requests write nothing and return no content |
| **HIGH** | An old token claim is treated as current ownership (CWE-613) | Check current ownership from an authoritative source at request and at delivery (H1). Fail closed. | Change ownership after `ready`, keep the old token: neither old nor new owner can download |
| MEDIUM | A query on account number alone includes a same-numbered external account (CWE-863) | Match account **and** local routing number on both sides. Apply the date bounds to the whole OR condition. | Repository test with a foreign-routing twin and out-of-range rows |
| MEDIUM | The stored or cached CSV is reachable outside the checked route (CWE-922) | No public or signed URL. Stream only after checks, with a server-chosen filename, `no-store`, `attachment` and `nosniff`. | Header assertions and a storage access review |
| MEDIUM | Repeats or parallel workers duplicate or overwrite jobs, or expose a partial file (CWE-362) | Durable unique key on (customer, account, request key). Change status only from `requested`, only by the processor. Write the file before marking `ready`. | Same key and range returns the original job, even if failed; a different range conflicts; two-replica test |
| MEDIUM | Unbounded jobs or rows exhaust the service or ledger database (CWE-770) | Validate the range on the server, cap the queue, concurrency and per-customer quota, and read in pages | Bad-range and over-quota requests create no job |
| MEDIUM | Decisions can't be audited (CWE-778), or logs leak data (CWE-532) | Log operation, outcome, opaque reference and time for accepts and denials (H4). No content, credentials or raw account numbers. | Log-capture tests for both outcomes |
| MEDIUM | Another site creates exports with the customer's cookie (CWE-352) | Apply the CSRF check to the frontend POST route | Missing or wrong token creates no job |
| LOW | A CSV cell runs as a spreadsheet formula (CWE-1236) | Fixed columns, a CSV library, and neutralized text cells | Test with values starting `=`, `+`, `-`, `@`, tab or CR |

**Correctness trap:** don't build the export from the history cache. It is limited by `HISTORY_LIMIT`, 100 by default (`src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionCache.java:62`), so a 30-day file could be silently incomplete. Test with more than 100 rows.

## Existing problems this feature makes worse
These are recorded in the map; I did not re-verify them. Track them separately, without treating them as accepted.
- **HIGH:**
  - The committed JWT signing key lets anyone forge a customer and export their history.
  - Plain HTTP would carry bulk history.
  - OAuth clients receive the full session token, so they could export.
  - Weak committed database passwords also matter if job data goes into an existing database.
- **MEDIUM:**
  - A copied token still works after logout.
  - Backends accept any reachable caller.
  - Current logs don't identify who acted.

## Controls to reuse
Paths are relative to the source root. `…/th/` means `src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/`.

| Control | Where | Note |
|---|---|---|
| JWT signature verification | `…/th/TransactionHistoryController.java:175` | Use on all three routes |
| Account-claim match | `…/th/TransactionHistoryController.java:177` | Necessary, but does not prove current ownership |
| Account and routing filter | `…/th/TransactionRepository.java:38-40` | The pattern to follow; a date-range query is still needed |
| Frontend token check | `src/frontend/frontend.py:104-105`, `:751-767` | `decode_token` (`:746-749`) skips the signature, so call it only after `verify_token` |
| CSRF check | `src/frontend/frontend.py:722-744` | The key falls back to the public key (`:724`), so set `CSRF_SECRET` |
| Cookie flags | `src/frontend/frontend.py:506-508` | `secure` depends on the configured scheme |

Don't copy the logging at `…/th/TransactionHistoryController.java:111`, which writes the account ID.

## Open questions (all UNKNOWN)

| # | Question | Why it can't be decided |
|---|---|---|
| Q1 | What is the authoritative source of current ownership? | I found no ownership lookup or change path in what I read |
| Q2 | Which service hosts the routes and processor? Does the frontend proxy them? | The requirement doesn't say |
| Q3 | Does a status check need the retrieval checks and an audit event? | H1 names only retrieval; I propose applying them |
| Q4 | How long are jobs, files and audit events kept? | The domain pack excludes retention |
| Q5 | What are the quota, concurrency and size limits? | Not given |
| Q6 | What does "last 30 days" mean (time zone, bounds, reference time), and is it rechecked later? | Not given |
| Q7 | Which CSV columns, including counterparty numbers or contact labels? | Not given. Labels would raise the formula-injection risk |
| Q8 | Are retries with a new key, joint accounts or delegation in scope? | The domain pack excludes them |
| Q9 | May OAuth clients export? | No policy given |
| Q10 | Where are audit events stored, and who reads them? | H4 limits content and access rights but names no store |

**DEV-C:** verify H1–H4 and the threats above | the three export routes and processor | candidate UNKNOWN | evidence MISSING | independently run the tests in the threat table.

**Limits:** I read only parts of the source and map and ran no code or tests. The proposal is not schema-validated, and no Markdown rendering was generated. It lists 24 control gaps, which is every control the new design requires, since nothing is built yet. H v0.1 still awaits owner approval (D04).

**Proposal:** `.atlas/proposals/atlas/transaction-history-export-p1.json`

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`