# Scenario 01 · What the developer would see in the PR (MOCK)

> MOCK · illustrates a possible integration · nothing here is running · DRAFT · execution NOT_RUN · release NOT_ASSESSED

The rendered version is the third tab of [viewer.html](viewer.html). This file is the text of the same idea.

## Checks on the PR
- `atlas-map-check` (required): in this example it would **fail**: 5 required controls unbound (`boa:e:p27`–`p31`) and 3 HIGH candidates without evidence.
- Existing pipeline stages (SCA, SAST, DAST): unchanged, run as today.

## Bot comment: focus list
Map pin `boa-f86183a-b0` (target state: matches an accepted baseline; today it is a draft projection until DEV-A publishes a pin). Delta `scn01-p1`. Coverage partial.

| Do in this PR | Why | Reviewer should see |
|---|---|---|
| Bind token verify and account-claim check to all 3 new routes | `boa:tc:export-routes-without-auth` · HIGH · 5 unbound edges | Verify-then-bind before data access; wrong-account token rejected |
| Look up jobs by jobId **and** requester | `boa:tc:export-bola-jobid` · HIGH | Customer B + A's jobId denied and audited |
| Re-check requester and **current** owner on download | `boa:tc:export-after-ownership-change` · HIGH | Ownership-change test: old and new owner both denied |

Also (MEDIUM/LOW): key scope, row/range cap, processor-only state changes, audit redaction, CSV cell escaping. 8 candidates, all hypotheses.

For later stages (information only, no results imported): new routes `POST /exports`, `GET /exports/:jobId`, `GET /exports/:jobId/file`; suggested checks: two accounts, swapped jobId, no token.

## Stale map guardrail
PR names baseline `boa-f86183a-b1`, accepted pin is `boa-f86183a-b0` → `STALE_REVISION`; request a refreshed baseline; no action issued, no edge promoted.

## How it could fit the engineer workflow
| Where | What |
|---|---|
| Before code | Dev drafts the map delta from the requirement (Cursor + ATLAS skill). Helps, but is not enforcement. |
| In the PR | Required check `atlas-map-check`: records valid, pin not stale, no required control unbound, HIGH candidates mitigated or accepted by a named owner. |
| Review | CODEOWNERS on map and policy files; independent security reviewer; no self-approval. |
| After merge | Delta becomes the new accepted baseline (single writer). An extractor later compares observed code with the map and reports drift. |
| Existing pipeline | SCA, SAST and DAST stay as they are and receive a focus list. ATLAS does not replace, import from or score them. |

## Phased rollout
1. Comment only; measure whether developers act on it.
2. Visible check, not required.
3. Required for risky paths (auth, payments, export).
4. Required everywhere, only if the measurements justify it.

## Limits
- The check can show the map is consistent and current. It cannot prove the map captures every change; that needs an extractor and drift comparison, which do not exist yet.
- Too much friction or too many false alarms gets the check disabled; measure both.
- Needs an approved runner in CI (decision D07 is open).

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
