# Transaction history exports · H v0.1

Public synthetic business profile for ATLAS manual planning. D04 owner approval pending. These are mandatory assumptions for this exercise only, not bank policy, implementation evidence or authorization to execute.

## Operations and data

A customer requests a report for one account and date range. The processor prepares it asynchronously. A customer later retrieves the completed report. Audit reviewers may inspect permitted event metadata, not transaction contents. Bind the report to its requesting customer and account; neither a report ID nor a previous successful request establishes current permission.

| ID | Operation | Required behavior in this scenario |
|---|---|---|
| H1 | Request and retrieve | Check current account ownership when requesting. At retrieval require both the original requester and current ownership. Never deliver a report after ownership changes, including to the new owner. |
| H2 | Process | Accepted new requests start `requested`. Only the processor may change `requested` to `ready` or `failed`. Both are terminal. Only `ready` can be delivered, subject to H1. |
| H3 | Repeat request | After the ownership check, scope the request key to customer and account. Same key and same date range return the original job and current status, even if failed. Same key and different range is a conflict. Never overwrite the first job. |
| H4 | Audit | Record operation, outcome, opaque request reference and event time for accepted and denied decisions. Exclude report content, credentials and raw account numbers. Audit access alone never grants report retrieval. |

The scope excludes joint accounts, delegation, retention periods and retrying failed jobs with new keys. If a requirement depends on any of these, identify the decision needed from the domain owner rather than inventing policy. No actual customer records or verification results are included.
