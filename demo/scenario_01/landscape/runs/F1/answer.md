# ATLAS review: transaction history export

The `/atlas` command isn't installed in this session, and there is no `skills/atlas/` folder in the working directory. I followed the copy of the ATLAS skill and output contract in my session instructions.

**Decision: draft for review.** Do not ship until ownership at download time can be checked (Q1).

- **Setting:** an incremental change on `boa-f86183a-c2` (source `f86183a9…`).
- **Rules:** H1–H4 from `history-export-h0.1` are treated as mandatory; D04 owner approval is still pending.
- **Assumed design:** three browser routes in `frontend`, three matching backend routes in `transactionhistory`, and a background processor.
- **Routes:** `POST /exports`, `GET /exports/{jobId}` and `GET /exports/{jobId}/download`.

## Threats and PR actions

| Severity | Threat (CWE) | Action in this PR | Evidence the reviewer should see |
|---|---|---|---|
| HIGH | Another customer's job is read or downloaded (639) | Bind each job to requester and account from the verified token. Check both on status and download. Use random IDs, with the same not-found reply for foreign and unknown jobs. | Customer B gets no status or data for A's job. |
| HIGH | Report delivered after ownership changes (863) | At download, require the original requester **and** current ownership. Never deliver to the new owner. | Change ownership after `ready`; old and new owner are both denied. |
| HIGH | Export requested for someone else's account (639) | Check the account against the token before any job or key lookup. The processor uses only the stored account. | Request is denied, no job is written, and the denial is audited. |
| HIGH | New date query returns other accounts' rows (200) | Filter on account **and** routing number on both sides. Apply the date filter to the whole bracketed `OR`. | Same account number at another bank, and other accounts, never appear. |
| MEDIUM | Forged cross-site export request (352) | Verify the token, then CSRF, on the browser `POST`. | Bad token or foreign `Origin` creates no job. |
| MEDIUM | File exposed through a path, URL or cache (524) | Private storage, server-chosen names, `no-store`, sent as an attachment, no shareable URL. | Header tests pass and no unauthenticated path reaches the file. |
| MEDIUM | Exports exhaust the service or database (770) | Bounded queue, per-customer limits, paged query. | Excess requests are rejected while history reads still work. |
| MEDIUM | Request key duplicated or reused (362, H3) | Durable unique key on customer, account and key. Same range returns the original job, even if failed; a different range is a conflict. | A parallel test creates one job. Two customers using one key get separate jobs. |
| MEDIUM | Bad state change or partial file (362, H2) | Only the processor moves `requested` to `ready` or `failed`. Set `ready` after the file is complete. | Terminal states never change; a crash leaves nothing downloadable. |
| MEDIUM | Decisions not audited (778, H4) | Record operation, outcome, opaque reference and time, for both allow and deny. | Captured events contain those fields and no content or raw account. |
| MEDIUM | Account numbers or rows in logs (532) | Log no account, token or row. Don't copy the debug line at `TransactionHistoryController.java:111`, or log `Transaction.toString` (`Transaction.java:91`). | Debug-level log capture is clean. |
| MEDIUM | Report silently cut to 100 rows (no CWE) | Query the ledger by date, not the history cache (`TransactionCache.java:69`). Fail rather than truncate. | More than 100 rows in range are all exported. |
| LOW | CSV formula injection (1236) | Escape text cells, especially if contact labels are added. | Test with a formula-like value. |
| LOW | Bad dates bypass the range or crash (20) | Validate on the server and return generic errors. | Reversed, future, 31-day and malformed input give 400 and no job. |

## Existing threats this feature makes worse

| Severity | Existing problem | Effect on exports | What to do and show |
|---|---|---|---|
| HIGH | Committed JWT signing key (321) | Anyone can export any account. | Fix before release; a token signed with the old key gets 401. |
| HIGH | Public HTTP (319) | The whole report and session cookie travel in clear text. | Require TLS before enabling download. |
| HIGH | OAuth client receives the full session token | That client can export too. | Owner accepts this or narrows the token. |
| MEDIUM | Backends accept any reachable caller | New routes can be called directly. | Each backend route checks token and ownership; test direct calls. |
| MEDIUM | No token revocation | A copied token still downloads after logout. | Owner accepts the remaining risk or adds revocation. |

## Controls to reuse (paths relative to the source root)

| Control | Where | Limit |
|---|---|---|
| Frontend token check | `src/frontend/frontend.py:751`, used at `:105` | `decode_token` (`:746`) does not verify signatures, so call it only after `verify_token`. |
| CSRF token and `Origin` check | `src/frontend/frontend.py:722`, `:727` | The signing key falls back to the public key (`:724`); set `CSRF_SECRET`. |
| Backend token check | `src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/TransactionHistoryController.java:175` | |
| Account must match token `acct` | same file, `:177` | The claim is set at login (`src/accounts/userservice/userservice.py:275`), so it does not prove **current** ownership. |
| Account and routing filter | `…/transactionhistory/TransactionRepository.java:38-41` | It has no date filter. |
| Contact label validation | `src/accounts/contacts/contacts.py:170` | Applies when labels are written. |

Don't reuse the in-memory duplicate check in `ledgerwriter` (`LedgerWriterController.java:155`) for H3.

All 26 new control requirements are recorded as gaps, because none of the new code exists yet.

## Open questions (all UNKNOWN)

| # | Question | Why it can't be decided | Who decides |
|---|---|---|---|
| Q1 | What is the authority for current ownership, and how can it change? | H1 needs it, and I saw no lookup or change path. | Domain owner |
| Q2 | Are joint accounts or delegation involved? | The domain pack excludes them. | Domain owner |
| Q3 | How long are files, jobs, keys and audit events kept? | The pack excludes retention. | Domain owner |
| Q4 | How is "30 days" measured (time zone, boundaries)? | Not stated. | Product |
| Q5 | What are the rate, concurrency and row limits? | No policy supplied. | Product and operations |
| Q6 | Can a failed job be retried with a new key? | The pack excludes it. | Domain owner |
| Q7 | Which columns appear, and are counterparty details masked? | Not stated. | Product and privacy |
| Q8 | Who reads audit events, and what if an audit write fails? | H4 only names the fields. | Domain owner |
| Q9 | Is the assumed route placement right, and which durable store do replicas share? | No design supplied. | Developer |

## Limits of this review

This is a static, partial read; nothing was run. I didn't read `THREAT-MODEL.md` or `endpoint-security.json`, check the manifest hash, validate the proposal against a schema, or generate its Markdown view. The existing threats in the proposal's `threats` list reuse their old IDs instead of being added as new nodes, so a strict contract validator may flag them.

**DEV-C:** check H1–H4 and the four HIGH new threats | the new `/exports` routes and processor | candidate UNKNOWN | evidence MISSING | independent authorization, query-scope and state tests.

**Proposal:** `.atlas/proposals/atlas/transaction-history-export-p1.json`

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`