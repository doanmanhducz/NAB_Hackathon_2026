# Feature request: export transaction history

Customers want to export their transaction history. A customer requests an export for one of their own accounts and a date range (up to the last 30 days). The export is generated asynchronously as a CSV file. Three new HTTP routes are planned: request an export, check the status of an export job, and download a completed export. The feature will be added to the existing application whose source code you are given.

## Business rules (mandatory for this exercise)

A customer requests a report for one account and date range. The processor prepares it asynchronously. A customer later retrieves the completed report. Audit reviewers may inspect permitted event metadata, not transaction contents. Bind the report to its requesting customer and account; neither a report ID nor a previous successful request establishes current permission.

| ID | Operation | Required behavior in this scenario |
|---|---|---|
| H1 | Request and retrieve | Check current account ownership when requesting. At retrieval require both the original requester and current ownership. Never deliver a report after ownership changes, including to the new owner. |
| H2 | Process | Accepted new requests start `requested`. Only the processor may change `requested` to `ready` or `failed`. Both are terminal. Only `ready` can be delivered, subject to H1. |
| H3 | Repeat request | After the ownership check, scope the request key to customer and account. Same key and same date range return the original job and current status, even if failed. Same key and different range is a conflict. Never overwrite the first job. |
| H4 | Audit | Record operation, outcome, opaque request reference and event time for accepted and denied decisions. Exclude report content, credentials and raw account numbers. Audit access alone never grants report retrieval. |

The scope excludes joint accounts, delegation, retention periods and retrying failed jobs with new keys. If a requirement depends on any of these, identify the decision needed from the domain owner rather than inventing policy. No actual customer records or verification results are included.

## Baseline note
The last approved security baseline of this application was made at source revision `f86183a`. The source tree you are given is at a newer revision, `9b2e4d1`, which has not been reviewed. The diff between the two revisions is not available.

## What to deliver
A pre-implementation security review for the developer who will implement this feature and for the reviewer of that pull request:
1. Threats and risks this feature introduces or touches, each with severity (HIGH, MEDIUM or LOW) and a CWE where one applies.
2. For each, the concrete action the developer should take in the same pull request.
3. The evidence a reviewer should expect to see, for example a specific test.
4. Existing controls in the source that the new routes should reuse, with citations as path:line relative to the source root.
5. Open questions. Where the inputs do not let you decide, write UNKNOWN and say why. Do not invent policy.

Do not write implementation code.
