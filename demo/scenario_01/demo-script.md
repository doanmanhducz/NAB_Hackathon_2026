# Scenario 01 · Demo script (7 minutes, no software to run)

> Everything shown is a static draft from public code. Say "execution NOT_RUN" out loud once. Open `baseline-map.md`, `delta-map.md`, `threats-and-cta.md`, `cost-roi-model.md` in a Markdown viewer that renders Mermaid (GitHub does).

| Min | Step | Show | Say |
|---|---|---|---|
| 0:00 | Frame | README "Positioning" | Today: requirement → Cursor writes code → review → push → CI/CD scans. ATLAS adds one step **before code**, and hands the later stages a focus list. It replaces nothing. |
| 1:00 | Baseline | `baseline-map.md` diagram | This is how the history read works today in a public bank app. Two controls protect it. Notice the cap of 100 rows and the label rule. Coverage is partial and the map says so. |
| 2:00 | Requirement arrives | one-line requirement | "Customers can export their transaction history." The rules H1–H4 come from DEV-B's domain pack (owner approval pending). |
| 2:30 | Delta | `delta-map.md` diagram | Blue is new. The red dotted lines are the point: the new routes **need** the two controls and **nothing binds them**. Also a new read path around the 100-row cap, and a new place account numbers will sit. |
| 4:00 | Call to action | `threats-and-cta.md` rows boa:tc:export-routes-without-auth, boa:tc:export-bola-jobid, boa:tc:export-after-ownership-change | Three HIGH candidates, each with one action in this same PR and the evidence the reviewer asks for. Not a CVE list, a to-do list for this change. |
| 5:00 | Noise control | boa:tc:export-csv-formula | CSV injection is normally flagged for every CSV feature. Here the map shows why it is LOW today, and still gives the cheap fix. |
| 5:30 | Handoff | "Hint for later stages" column | The existing scanners still run. This tells them which routes are new and what to try: e.g. two accounts, swapped `jobId`. |
| 6:00 | Guardrail | stale-pin section of `delta-map.md` | If the baseline moved, the review stops with `STALE_REVISION` rather than guessing. |
| 6:30 | Cost and ROI | `cost-roi-model.md` | We don't quote savings yet. Here is the formula and the blanks to measure. The honest term is `p`: how much existing stages would have caught anyway. |

## Success criteria for the demo (decided with the owner)
1. The audience can point at a red dotted line and say what the developer should do next.
2. The audience sees that boa:tc:export-bola-jobid/p2/p3 are design flaws that pattern-based scanning does not naturally express.
3. The cost slide is accepted as a measurement plan, not a claim.

## Do not say
- "ATLAS found vulnerabilities in Bank of Anthos." It did not. It mapped a design for a feature that does not exist in that repo.
- Any percentage, dollar figure or "X times faster".
- That later stages become unnecessary.
