# Small core and plugin contracts
Use a modular monolith with static registry, not arbitrary dynamic imports. Core depends on ports; modules never import Cursor internals or open canonical KDB files directly. Keep one implementation per port until a second real use case exists. Prefer existing approved scripts over new analyzers.

| Port | Contract | Required failure behavior |
|---|---|---|
| Storage | read_snapshot, query, propose_delta, commit(expected_revision), recover | stale/conflict/corrupt; no partial publication |
| Extractor | inventory, extract(scope, fingerprint) -> observations + coverage | partial/unsupported; no invented edges |
| Advisory | import_snapshot, match(resolved_package) | stale/unknown; no lexical version compare |
| Agent | present_contract, accept_result | denied/unavailable; manual fallback |
| Tool | validate_request, invoke_approved, validate_result | denied/timeout/invalid; no shell fallback |
| Verifier | evaluate(obligations, evidence, revision) | blocked/unknown; no release approval |
| Context | compile(task, revision, budget) | truncation/critical omission explicit |


Manifest fields: id, version, contract_version, kind, capabilities, supported ecosystems, input/output schema IDs, approved entrypoint/digest, permissions, owner, resource limits, fixture IDs and compatibility range. Manifest is data; no automatic execution or discovery of arbitrary executable files. Registry updates require review and protected write. Reject incompatible versions and duplicate IDs. Use typed result envelopes with trace_id, status, coverage, warnings, evidence refs and error code. Add contract tests for each adapter and one fake adapter to prove core independence. No mandatory third-party dependency. Use JSON, not YAML at runtime.

Extension recipe: define problem and expected measurable benefit; reuse existing port; add fixture and adapter; validate compatibility and security; independent approval; update registry and docs; run authorized regressions; retain rollback. New port requires ADR and evidence that existing contracts cannot express the need.
