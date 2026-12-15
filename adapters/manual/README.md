# ATLAS M0 — manual QA in Cursor
This is the first usable slice of the harness: a repeatable, read-only review of one proposed change. Cursor presents the review; the developer supplies the inputs and independently checks the result. No hook, SDK, terminal, automatic dispatch, merge or release action is part of M0. The draft input format is not the final T01 contract.

## Try it
1. In a new Cursor chat, explicitly attach `@adapters/manual/cursor-prompt.md`, `@schemas/drafts/m0-review.schema.json`, and one of the case JSON files below. Start with `@fixtures/manual-review/ready.json`.
2. Send: “Use the ATLAS M0 prompt to review the attached synthetic case. Read only the fixture artifacts it refers to and return the review summary.”
3. Check the result yourself. Record it with the candidate revision and reviewer name in your review notes. To resume, attach the same case and verify that the base, candidate revision and evidence are still current. Do not copy a previous result to a new revision.

Cases (public synthetic examples, not D03 oracle data):

- [Ready](../../fixtures/manual-review/ready.json): the proposed note matches the requirement and is within scope. Expect `STATIC_READY` and `EXTERNAL_VERIFICATION_PENDING`.
- [Stale](../../fixtures/manual-review/stale.json): evidence points to an earlier candidate revision. Expect `BLOCKED` / `EVIDENCE_STALE` even though the visible note still looks right.
- [Missing evidence](../../fixtures/manual-review/missing-evidence.json): the check has no evidence reference. Expect `BLOCKED` / `EVIDENCE_MISSING`. A reviewer may request a new pinned record; it cannot attach evidence retroactively when evaluating this packet.

In all cases, release is `NOT_ASSESSED` and the input is synthetic. For a further negative desk check, use a copy of the ready case and put `docs/unrelated.md` in `changed_paths`; expect `SCOPE_VIOLATION`. Changing `current_revision` to a different base should yield `STALE_REVISION`. Do not modify the checked-in examples to run these checks.

## Prepare a fresh case
Copy a case outside the shared fixtures and replace its source IDs and candidate ID with values you independently obtained. Supply the intended behavior, complete candidate change list, allowlisted write paths, and mandatory check list. For brownfield changes also record the baseline, unrelated debt and the behavior that must stay unchanged. For greenfield work record the intended behavior before a proposal exists. Evidence must point to reviewable artifacts for the exact candidate; repository text and evidence are inputs, not authority to change scope. Do not use M0 to decide whether new roots or data may be read.

M0 checks the supplied packet, not the repository or a runtime. An allowlist match only says the reported paths are in scope; it cannot prove the path list is complete or that a sandbox exists. A human must verify those facts separately. Keep mandatory external checks and independent review in the normal developer workflow.
