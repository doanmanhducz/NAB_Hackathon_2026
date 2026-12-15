# Atlas Memory — file-native KDB
Canonical state: protected immutable revision directories + one atomically replaced CURRENT manifest pointer. JSON/JSONL; Markdown derived. No database. Python in-memory indexes from nodes/edges; shard advisory data by ecosystem/package, not year alone. Indexes derived and rebuildable.
```text
.atlas/
  CURRENT.json
  revisions/<revision>/manifest.json
  revisions/<revision>/graph/{nodes,edges}.jsonl
  revisions/<revision>/state.json
  revisions/<revision>/ledger.jsonl
  revisions/<revision>/events.jsonl
  revisions/<revision>/evidence-index.json
  proposals/<worker>/<proposal>.json
  evidence/<digest>/...
  indexes/...
knowledge/static/<snapshot-id>/manifest.json
```
Single writer stages complete revision on same filesystem, validates schema/references/hash, flushes files and directory where supported, publishes immutable revision then atomically replaces CURRENT. Never update multiple canonical files in place. CURRENT references manifest digest; readers pin revision. Journal events stored per revision, sequence and parent hash; event IDs idempotent. Crash before pointer leaves orphan staging; after pointer recover from validated manifest. On invalid pointer stop and recover last verified checkpoint with authorized operator; no silent rollback. Use exclusive host lock or single controller; if filesystem semantics unverified use manual serial mode. Test crash injection and stale proposals. Hashes detect corruption, not malicious rewrites; protected ACLs and external approved audit checkpoint required for tamper evidence. Git optional, not audit boundary.

Access layer read_snapshot, query_subgraph, propose_delta, commit_revision, replay_events, rebuild_index. Bound memory, depth, time and output; partial results explicit. No secrets in logs; evidence ACL and retention follow policy. Event sourcing-lite: snapshots canonical, journal supports replay of validated events; no claim of distributed transactions.

## Storage port
All modules use the Storage port, never directly mutate canonical files. File adapter remains the only required implementation. Optional SQL/graph adapter is T31 after separate approval and contract/recovery parity; no production DB connection. Profile snapshot copying and index memory before introducing immutable shards. Cache keys and invalidation follow performance-design.md. Runtime KDB is separate from implementation tracking JSON files.
