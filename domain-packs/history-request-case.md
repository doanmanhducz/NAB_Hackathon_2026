# B-G1 · New feature · public synthetic input

- Profile: Transaction history exports H v0.1, H1–H4. Proposed only; owner approval pending.
- Base and current: `demo-0`. Candidate: `demo-1`.
- Requirement: specify how a customer requests a report, checks its status and retrieves it. No implementation requested.
- Allowed and proposed path: `demo/history-request.md` (fictional). One specification edit. No new dependencies, migrations or public interface changes.
- Scenario: Customer C1 owns account A1 and requests the May report with key K1. Before processing finishes, the same request arrives again. Another request reuses K1 for June. The processor completes the May job. A1 now belongs to C2. Both C1 and C2 ask to retrieve the earlier report. An auditor asks to read the events and the report.
- Product question: who may query job status independently of downloading a report? No separate status-access rule has been supplied.
- Evidence: no candidate artifact, executed checks or independent review. Native dispatch unavailable for this rehearsal.
