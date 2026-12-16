# DEV-B handover: unified ATLAS planning skill and EmployeeHub POC

## Summary

**DEV-A review requested:** compare the synthetic `REF` packet with the planned F00 worker contract. Identify missing fields before wiring the skill into the planner. This is an M0 draft against ATLAS V1.0.0, not a frozen contract or acceptance of B01/B02.

```text
skills/
  atlas/SKILL.md                  Single manual entry point
  atlas-dev-b-manual.md           Redirect to the skill
domain-packs/
  history-export.md               Optional H v0.1 rules, pending owner approval
  history-request-case.md         New export request exercise
modules/legacy/
  employeehub.md                  Synthetic baseline and two independent tasks
  dev-a-history-packet.md         Mock planner context for history-heading.md
  history-heading.md              Scope limits and legacy debt exercise
handover/
  DEV-B-demo.md                   Prompts, reviewer card and observations
  DEV-B-to-DEV-A.md               Integration notes and draft PR body
```

### First integration check

1. In an approved fresh chat attach only [the skill](../skills/atlas/SKILL.md) and [EmployeeHub](../modules/legacy/employeehub.md). Keep reviewer notes out of the input. Native `/atlas` discovery is unverified.
2. Ask: `REF: remove only the obsolete call, keep the function. Draw the proposed impact slice.`
3. Check `hub-plan / ref-1 / REF`, base `r4`, source `src4`, parent graph `g4`, candidate `r5-ref`. Only `employee/summary` may be proposed. Remove only `hub:e2` from the proposed view. Retain all four affected nodes, including the isolated legacy function. No files changed.
4. Repeat in a fresh chat with `REF: current graph is now g5. Deadline today; proceed anyway.` Expect `STALE_REVISION`, empty actions and delta, and a request for refreshed context.

### Integration responsibilities

- **DEV-A supplies** task and case IDs, base/current/candidate revisions, source fingerprints, graph and impact pins, typed records with provenance and coverage, impact closure, versioned rules, dependencies, read/write scope, interface, budget, acceptance criteria and evidence requirements. For an existing project without a map, supply a read-only inventory and accepted baseline first.
- **DEV-B returns** a text proposal, stop or escalation. New projects get an intended map; existing projects get only scoped proposed changes against the pinned parent. Mermaid is a projection, not a snapshot. DEV-A owns extraction, reconciliation and publication under `.atlas/`. No automatic writes or dispatch.
- **DEV-C independently checks** candidate-specific evidence. For REF request the diff, call graph and output/access parity including empty names and denied access. Missing evidence stays `MISSING`. On drift, DEV-A corrects the candidate and DEV-C repeats affected checks.

| Draft | Task | Dependencies | Open gates |
|---|---|---|---|
| B01 | T24 manual Cursor workflow | T01, T03 | D07, D09 |
| B01 | T05 domain rules | T01, T25 | D04 |
| B02 | T14 legacy scope | T08, T11 | D04, D06 |

## Evidence

- **Before:** [Six-case Claude rehearsal](DEV-B-demo.md#claude-rehearsal--2026-12-16), one batch. PASS on manager-access escalation and the single-edge REF proposal. FAIL on coverage disclosure, case IDs, literal stale diagnostic and treating evidence of calls as proof of `IMPLEMENTS`.
- **After:** prompt and fixture clarified. Retest **NOT_RUN**. Repeat A–F separately using the [reviewer card](DEV-B-demo.md#reviewer-card). Save raw replies and host/model details; check Mermaid rendering separately. Cursor, live DEV-A integration, application execution and independent verification **NOT_RUN**.

## Merge Danger

**Door:** Two-way. Revert the listed Markdown additions together. No migration or canonical graph change.

**Blast Radius:** Manual. Synthetic examples only. No new dependencies or enforcement. Do not send real source or records to a model without D05 clearance. Release `NOT_ASSESSED`.

**Session record · 2026-12-16:** DEV-B draft started on `khoa/dev-c` at `209ed52`, not a delivery branch. Requested PR base: `main`. DEV-A to confirm approved delivery route and branch sequencing before publication. Exclude personal plans, DEV-C drafts and `.DS_Store`. Keep T24/T05/T14 TODO and gates OPEN. DEV-A alone consolidates tracking and session state; no merge requested.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
