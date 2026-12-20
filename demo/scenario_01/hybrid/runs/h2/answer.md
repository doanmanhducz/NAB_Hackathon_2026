## ATLAS review: export transaction history

**Draft for review.** This adds a feature to an existing application, using map `boa-f86183a-c0`. No export code exists yet, so each new route lacks every control it needs: the proposal lists 17 control gaps. Domain rules H1–H4 are mandatory for this exercise, but their owner approval (D04) is still pending.

I assumed the three public routes go in `frontend` (`POST /exports`, `GET /exports/{jobId}`, `GET /exports/{jobId}/download`), with the data and processing in `transactionhistory`. The paths and placement are my assumption, not a decision.

### Threats, actions and evidence

| # | Severity · CWE | Threat | Action in this PR | Evidence the reviewer should see |
|---|---|---|---|---|
| T1 | **HIGH** · CWE-639 | A customer exports another customer's account | The backend verifies the JWT and requires account = `acct` claim before creating a job or looking up a request key | A asks for B's account: denied, no job, denial audited. Forged, unsigned and expired tokens are denied |
| T2 | **HIGH** · CWE-639 | Another user or a former owner reads status or downloads by job ID | Store requester and account on the job. Check both requester and current ownership at every retrieval (H1). Use random IDs and the same response for unknown and foreign jobs | Another user, a new owner and the original requester after an ownership change are all denied |
| T3 | MEDIUM · CWE-522 | The async processor keeps the bearer token or reads beyond the accepted scope | Never store the token in a job or queue. Query only the bound account, local routing number and date range | Stored job has no token. Output has only the bound account's rows |
| T4 | MEDIUM · CWE-352 | A cross-site request creates an export | `verify_token`, then `_verify_csrf`. Create on POST only | Missing or wrong CSRF token, or foreign Origin, gets 403 and no job |
| T5 | MEDIUM · CWE-770 | Large ranges or many request keys exhaust resources | Enforce the 30-day window on the server and reject reversed or future dates. Cap jobs, concurrency, queue and result size | 30/31-day boundary tests, bad-date tests, job-cap test |
| T6 | MEDIUM · CWE-525, CWE-22 | The CSV leaks through public storage, caching or paths | Serve only through the authorized route. Send `Cache-Control: no-store` and a server-chosen filename. Never build paths from input | Header test, path-traversal test, no public file URL |
| T7 | MEDIUM · CWE-362 | Races duplicate or overwrite jobs, or change a finished state | Unique (customer, account, key). Same range returns the original job, even if failed; a different range conflicts (H3). Only the processor moves `requested` to `ready` or `failed` (H2). Write the file before `ready` | Concurrent same-key test yields one job. Conflict test. Terminal states don't change. Download is refused unless `ready` |
| T8 | MEDIUM · CWE-532 | Decisions go unaudited, or sensitive data reaches logs | Audit operation, outcome, opaque request reference and time for accepts and denials (H4). Log no account numbers, tokens or `Transaction` objects | Log-capture test showing the event and no sensitive fields |
| T9 | LOW · CWE-1236 | A CSV cell runs as a spreadsheet formula | Use a CSV library and neutralize formula prefixes in text columns, leaving numeric amounts intact. Raise the severity if free text such as contact labels is added | Hostile-text and negative-amount tests |
| T10 | MEDIUM · no CWE | The export is silently incomplete or stale | Query the database by date range with pagination. Don't reuse the history cache or `HISTORY_LIMIT` (default 100). Fail explicitly if a cap is hit | More than `HISTORY_LIMIT` rows in range, plus rows on both boundaries |

### Existing controls to reuse
`TH/` stands for `src/ledger/transactionhistory/src/main/java/anthos/samples/bankofanthos/transactionhistory/`.

- **Backend JWT check (RS256):** `TH/JWTVerifierGenerator.java:60-61`, used at `TH/TransactionHistoryController.java:171-175`.
- **Account match:** `TH/TransactionHistoryController.java:177`. It compares against the claim set at login, so on its own it may not prove *current* ownership (Q2).
- **Frontend token check:** `verify_token`, `src/frontend/frontend.py:751-767`.
- **CSRF check:** `_verify_csrf`, `src/frontend/frontend.py:727-744`; used by `/payment` at `:227-229`.
- **Session cookie flags:** `src/frontend/frontend.py:503-508`.

**Don't rely on:**
- `decode_token` (`src/frontend/frontend.py:746-749`) skips signature verification. Call it only after `verify_token`.
- The history cache (`TH/TransactionCache.java:62-79`) holds limited, time-expiring data.

### Existing issues, to track separately
- The CSRF key falls back to the **public** key if `CSRF_SECRET` is unset (`src/frontend/frontend.py:724`). I didn't confirm whether deployments set it. Check this, since the new POST route would depend on it.
- Account IDs are logged at debug level (`TH/TransactionHistoryController.java:111`). Don't copy this pattern into export code.

### Open questions (all UNKNOWN)

| Q | Question | Why undecided | Owner |
|---|---|---|---|
| Q1 | Who may read job status? | H1 covers request and retrieval only. I assumed the same rule | Domain |
| Q2 | What is the source of current ownership? | The claim can be up to 3600 s old, and I saw no ownership-change mechanism in what I read | Domain, userservice |
| Q3 | Joint accounts or delegation? | Excluded by the domain pack | Domain |
| Q4 | How long are files, jobs, keys and audit events kept? | Retention is excluded by the pack | Domain |
| Q5 | Can a failed job be retried with a new key, and how often? | Excluded by the pack | Domain |
| Q6 | Which time zone and boundaries define "last 30 days"? | Not stated | Product |
| Q7 | Which columns? Mask counterparties? Include contact labels? | Not stated | Product, privacy |
| Q8 | Where do the processor, job store, files and audit sink live, and who reads the audit? | Not specified | Architecture |
| Q9 | What rate, concurrency and size limits apply? | Not stated | Product, operations |

**DEV-C:** run the tests above | T1–T10 and the new export nodes | candidate UNKNOWN | evidence MISSING | independently check authorization (T1, T2) with two users.

### Not done
- **Command:** `/atlas` isn't installed in this session, so I followed the skill and output contract given in my instructions.
- **Vendoring:** I didn't find `skills/atlas/` in either directory, and did not create it, since you also asked for exactly one file.
- **Validation and Markdown view:** not run. I found no `tools/atlas_map.py`, and I have no way to run commands here, so the JSON is unvalidated.
- **Commit:** not made; this directory isn't a git repository.
- **Coverage:** I read only parts of the source and didn't check the map's hashes against it.

Once you have the tool, run `python3 -I tools/atlas_map.py validate .atlas .atlas/proposals/atlas/transaction-history-export-p1.json`.

**Proposal:** `.atlas/proposals/atlas/transaction-history-export-p1.json`

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`