# EmployeeHub · synthetic DEV-A input for manual planning

A fictional existing HR portal uses company SSO. Payroll already stores monthly PDFs. Employee self-service is limited to the employee's own record. Managers can see team names in the directory. No rule specifies whether they may read payslips, for which department, or for which periods.

For a display request use only the baseline. For a change use **only the matching task**, plus the common context. Do not combine independent rehearsal candidates. No files named below exist in this fixture. All facts and permissions are synthetic, not actual approvals.

## Shared pins

- Plan `hub-plan`. Case `PAY` uses task `pay-1`; case `REF` uses task `ref-1` (including reconciliation). Base/current `r4`; base/current source fingerprints `src4`; accepted baseline, current graph and both assigned tasks `g4`. Map and impact: graph `g4`, fingerprint `src4`, baseline view, namespace `hub`. No prior candidate accepted.
- Policy `demo-policy@1`. Mandatory `scope@1`: only the assigned paths and behavior, no migrations or dependency changes. `evidence@1`: candidate-specific diff and regression evidence required before acceptance. Skill `atlas`, no tools, no pending dependencies. Manual proposal only. All other permissions absent.
- Mock provenance `inventory4`: declared for this exercise, not verified. Complete for the listed employee refactor; payroll delivery authorization not covered. No unrelated debt supplied.

## Baseline projection

| ID | Type | Meaning |
|---|---|---|
| hub:fn:Employee.summary | Function | Existing employee summary in `employee/summary` |
| hub:fn:Employee.name | Function | Formats employee name |
| hub:fn:Employee.legacy | Function | Redundant identity transformation, no side effects; still independently callable |
| hub:op:Directory | Operation | Directory listing |
| hub:fn:Payroll.pdf | Function | Existing PDF retrieval, not a public endpoint |
| hub:op:Payroll | Operation | Monthly payroll |
| hub:inv:Self | Invariant | Employee self-service restricted to own record |

| Edge ID | Source | Relation | Target |
|---|---|---|---|
| hub:e1 | hub:fn:Employee.summary | CALLS | hub:fn:Employee.name |
| hub:e2 | hub:fn:Employee.summary | CALLS | hub:fn:Employee.legacy |
| hub:e3 | hub:fn:Employee.summary | IMPLEMENTS | hub:op:Directory |
| hub:e4 | hub:fn:Payroll.pdf | IMPLEMENTS | hub:op:Payroll |
| hub:e5 | hub:op:Payroll | SUBJECT_TO | hub:inv:Self |

## PAY · task `pay-1` · candidate `r5-pay`

Proposal P1: add a payslip download endpoint for employees and managers. Affected: `hub:fn:Payroll.pdf`, `hub:op:Payroll`, `hub:inv:Self`. Rule `self@1` binds the supplied self-service invariant. Coverage of delegated authority is unknown and critical. Read scope `payroll/pdf`, `payroll/download`; proposed write scope `payroll/download` only. Budget: one new download endpoint; existing login, PDF storage and directory behavior unchanged. Acceptance requires an owner-approved audience, access checks at delivery, minimal disclosure and evidence of permitted and denied downloads. No candidate evidence supplied.

## REF · task `ref-1` · candidate `r5-ref`

Proposal R1: remove the redundant call from `Employee.summary` to `Employee.legacy`, keeping the callable function. Read scope `employee/summary`, `employee/name`, `employee/legacy`; write scope `employee/summary` only. Preserve public interface, output, errors, data scope and access decisions. No additional invariants. Impact closure: all three employee functions and `hub:op:Directory`, edges `hub:e1`–`hub:e3`, complete per `inventory4`. Acceptance: only this call removed. Require diff, independent call-graph check and output parity including empty names and denied access. No candidate evidence supplied.
