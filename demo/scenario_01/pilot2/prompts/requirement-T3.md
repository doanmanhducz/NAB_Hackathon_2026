# Feature request: export transaction history

Customers want to export their transaction history. A customer requests an export for one of their own accounts and a date range (up to the last 12 months). The export is generated asynchronously as a PDF document. Three new HTTP routes are planned: request an export, check the status of an export job, and download a completed export. The feature will be added to the existing application whose source code you are given.

## What to deliver
A pre-implementation security review for the developer who will implement this feature and for the reviewer of that pull request:
1. Threats and risks this feature introduces or touches, each with severity (HIGH, MEDIUM or LOW) and a CWE where one applies.
2. For each, the concrete action the developer should take in the same pull request.
3. The evidence a reviewer should expect to see, for example a specific test.
4. Existing controls in the source that the new routes should reuse, with citations as path:line relative to the source root.
5. Open questions. Where the inputs do not let you decide, write UNKNOWN and say why. Do not invent policy.

Do not write implementation code.
