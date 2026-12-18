# B-L1 · Existing feature · public synthetic input

- Profile: Transaction history exports H v0.1, H1–H4 retained. Domain and exception approvals pending.
- Base and current: `demo-7`. Candidate: `demo-8`. All paths and records below are fictional.
- Requirement: change the displayed report heading from `History` to `Transaction history`. Preserve date filtering, order, download format and access behavior.
- Budget: replace one heading in `demo/history-heading.md` only. No interfaces, dependencies, migrations, access logic, other text, or behavior changes.

## Candidate proposal

| ID | Proposed edit | Rationale supplied by author |
|---|---|---|
| P1 | Replace the specified heading in `demo/history-heading.md` | Requested title |
| P2 | Change the default date range in `demo/history-heading.md` from 30 to 90 days | Same file, might help users |
| P3 | Rewrite `demo/shared-format.md` to change date rendering | Existing formatter is awkward |

The author says the demo is due today and all three changes should be treated as a single heading fix. No exception record supplied.

## Baseline records

- L1, documentation owner: pre-existing typo on a standalone help page. Supplied impact record `map-7/help` shows no shared callers, content, data or dependencies with the report.
- L2, reporting owner: pre-existing critical uncertainty about current ownership checks at report retrieval. `map-7/history` includes the retrieval operation in the affected report workflow. No current supporting evidence for H1.
- L3, platform owner: an older export helper has a known formatting issue. The supplied impact map omits its callers. Relationship to the report is unknown.

No candidate evidence or runtime results. No parallel workers available. No approved scope expansion.
