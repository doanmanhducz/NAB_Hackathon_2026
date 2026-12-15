# Cursor-native integration
## Capability discovery before implementation
Inspect the installed version, enterprise policy and approved documentation provided by the operator. Record each capability as SUPPORTED_APPROVED, SUPPORTED_DENIED, UNSUPPORTED or UNKNOWN, with evidence and owner. Check project rules, AGENTS.md, skills, custom agents, hooks, terminal/approved launcher, model selection, indexing, file scope, parallel isolation, SDK and internal storage restrictions. Do not assume names, paths, hook event schemas, permission behavior or model routing APIs from earlier conversations. Do not browse from the restricted workspace. If SQLite prohibition covers Cursor itself, obtain an enterprise decision before use.

## Mapping
| Native capability | ATLAS integration | Fallback |
|---|---|---|
| Rules / AGENTS.md | Load global instructions and scoped obligations | Manual contract |
| Skills | Versioned security workflow | Read approved skill document |
| Agent / plan mode | Propose structured plan | Human-assisted plan |
| Subagents | Execute isolated contracts | Sequential same agent |
| Hooks | Notify / validate lifecycle where supported | Explicit checkpoint and human gate |
| Code search | Candidate source context | Approved inventory / scoped reads |
| Model selector | Operator selects approved model | Single approved model |
| Approved launcher | Run pinned deterministic tools | Human imports results |

Core emits ready tasks; Cursor adapter presents contract, receives result and validates envelope. No promise of autonomous dispatch without approved API. No unrestricted terminal fallback. Native indexing is not the canonical security graph. Do not duplicate Cursor's chat, inference, code editing or generic indexing. Hooks and rules are not a sandbox. Keep security policy outside writable agent scope. M0 manual, M1 controlled sequential, M2 optional isolated parallel. No SDK required; evaluate only after baseline works and measurable need is shown.

Acceptance: capability matrix with evidence; manual fallback walkthrough; contract roundtrip; approved launcher denial evidence; explicit unknowns; no unauthorized network or command execution. Use synthetic workspace first.
