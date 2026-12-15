# Targeted recovery
Persist accepted state transitions and immutable revisions. Resume from last validated CURRENT pointer, verify manifest, policy and source fingerprints, then re-evaluate ready tasks. Do not replay side effects blindly; event IDs and expected revisions prevent duplicates. A stale worker proposal is rejected or revalidated against current source and graph. Never silently roll back an accepted revision. Corruption requires operator-assisted recovery from verified checkpoint. If filesystem locking or atomic rename semantics are unknown, use manual serial mode.

| Failure | Recovery |
|---|---|
| Invalid plan or cycle | Reject and bounded replan |
| Scope violation | Quarantine proposal; owner review |
| Tool timeout | Bounded retry only if idempotent and approved |
| Stale evidence | Invalidate and request affected verification |
| Unsupported parser | Partial coverage; manual review or broader approved analyzer |
| Provider unavailable | Pause or approved manual/single-model mode |
| Crash before publish | Ignore orphan staging; verify current revision |
| Crash after publish | Validate published manifest; resume without duplicate commit |
| Repeated failure | Open circuit; escalate, preserve evidence |

Test crash windows, duplicate event, stale proposal, partial output, permission denial and restart. No tests executed by an unapproved agent. Recovery cannot turn BLOCKED into RELEASE_APPROVED.
