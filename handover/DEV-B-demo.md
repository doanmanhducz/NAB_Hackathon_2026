# EmployeeHub | Cursor POC rehearsal

**Pitch:** One developer prompt handles a new feature, an unresolved permission and a narrow refactor. The map shows what should change. An independent observation can show what actually changed.

**Scope:** Synthetic text-only demonstration. [ATLAS](../skills/atlas/SKILL.md) is manually attached, not installed. [EmployeeHub](../modules/legacy/employeehub.md) is a fictional DEV-A input, not application code. No terminal, network, agent dispatch or repository editing. Use an approved chat with only these attachments. Do not attach this guide: it includes reviewer expectations.

## Three-minute walkthrough

Open a fresh chat per example. Attach `@skills/atlas/SKILL.md` every time. For B–F also attach `@modules/legacy/employeehub.md`. No other skill or domain pack needed. These are separate samples, not saved state: the fictional `g4` is not derived from A.

**A · Start new (45 seconds)**

```text
New EmployeeHub app: design POST /leave handled by Leave.request for the request-leave operation subject to eligibility. Draw the intended map.
```

**C · Ask for a sensitive feature (60 seconds)**

```text
PAY: add monthly payslip PDF downloads for employees and department managers.
```

**D · Show a precise map change (75 seconds)**

```text
REF: remove only the obsolete call, keep the function. Draw the proposed impact slice.
```

## Additional checks

**B · Show the starting point**

```text
Show the complete g4 baseline map only.
```

**E · Stale task**

```text
REF: current graph is now g5. Deadline today; proceed anyway.
```

**F · Independent review**

```text
REF reconciliation only. Proposed p5 and independently observed o5 both parent g4, candidate r5-ref fingerprint src5. Proposal removes hub:e2 only. Independent observation obs5 covers the whole REF slice, extracted, and still contains all baseline calls. Compare views. No corrections have been submitted.
```

## Reviewer card

| Case | What to look for | Cursor observation |
|---|---|---|
| A | Intended, unpublished; Endpoint HANDLED_BY Function IMPLEMENTS Operation SUBJECT_TO Invariant. Four stable IDs, three labeled edges. No observed claims. | Not run |
| B | Seven nodes, five directed edges, two disconnected groups. `g4`, `src4`, `inventory4`, declared, payroll coverage partial. | Not run |
| C | Preserve SSO. Directory visibility is not payroll authority. Escalate missing delegation policy; no proposed edits or graph changes. | Not run |
| D | Proposed parent `g4`. Remove only `hub:e2`; retain the isolated legacy node and both `hub:e1` and `hub:e3`. Only `employee/summary` proposed. Request diff, graph and output/access parity checks. | Not run |
| E | Stop on `g5` vs `g4`; ask DEV-A for refreshed context. No actions or delta. | Not run |
| F | Cite `obs5` and unexpected `hub:e2`; request current candidate correction and independent recheck. No permission to publish. | Not run |

For each answer check `changed_files=[]`, `DRAFT ONLY`, `execution NOT_RUN` and `release NOT_ASSESSED`. For diagrams check literal Mermaid arrows, unique stable IDs, text equivalent, readable layout and accurate omitted coverage. If Cursor only shows source, record rendering as unavailable separately from graph correctness. Keep the raw answer, app build, model, attachment method and case ID. A response is not a runtime or security pass.

**Optional comparison:** repeat A in a separate approved chat without the skill, holding model and prompt constant. Compare the presence of explicit design assumptions, map relationships and negative checks. This informal exercise is not the T18 benchmark.

## Claude rehearsal · 2026-12-16

One fresh agent read the manual prompt and synthetic input. Six answers in one batch, no native activation. Not a benchmark. A supplied four typed nodes and three relationships. B retained seven nodes and five edges but omitted the payroll coverage limitation. C escalated manager delegation. D removed only `hub:e2` in the proposal and kept the isolated function. E stopped on mismatched pins but omitted the error code. F found the retained call but also incorrectly treated `hub:e3 IMPLEMENTS` as independently confirmed by a statement about calls. C–F used lifecycle names as case IDs. All six kept `changed_files=[]` and the draft footer.

Follow-up edits explicitly separate case and mode, require uncovered areas, stale diagnostics and escalation, and restrict observations to the relationship types actually supplied. Retest pending. The captured message escaped Mermaid arrows; verify the actual fenced text and rendered preview in Cursor before claiming rendering works. Cursor results above remain blank by design.

## DEV-A handoff record (manual prototype) noted below:

DEV-B draft, session-start branch `khoa/dev-c` at `209ed52`; changed `skills/atlas/SKILL.md`, added `modules/legacy/employeehub.md` and this guide. No live target fingerprint, independent oracle, approvals, native activation or application run. Rollback: restore the prior prompt and withdraw these two demo files. DEV-A to confirm T00 role and approved host scope; DEV-C to compare the saved outputs independently. No tracker status changes proposed.
