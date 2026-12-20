"""Hybrid rule check (stdlib): every `extracted` record must cite a path:line that exists in the source root.
  python3 -I check_evidence.py SOURCE_ROOT NODES_EDGES_OR_PROPOSAL.json|.jsonl ...
For a proposal, checks graph_delta records. Prints counts and every failure; exit 0 always (review aid).
It checks that the cited line exists, not that it means what the record says: read the cited lines."""
import json, os, re, sys
src = sys.argv[1]
LOC = re.compile(r"((?:src/)?[\w./\-]+\.\w+):(\d+)(?:-(\d+))?")
def records(p):
    if p.endswith(".jsonl"):
        return [json.loads(l) for l in open(p) if l.strip()]
    d = json.load(open(p)).get("graph_delta", {})
    return d.get("add_nodes", []) + d.get("add_edges", [])
lines_cache = {}
def nlines(path):
    if path not in lines_cache:
        f = os.path.join(src, path)
        lines_cache[path] = sum(1 for _ in open(f, errors="replace")) if os.path.isfile(f) else -1
    return lines_cache[path]
for p in sys.argv[2:]:
    R = records(p); ext = [r for r in R if r.get("certainty") == "extracted"]
    bad, nocite, ok = [], [], 0
    for r in ext:
        text = str(r.get("provenance", "")) + " " + " ".join(r.get("evidence_refs") or [])
        cites = LOC.findall(text)
        if not cites: nocite.append(r["id"]); continue
        for path, a, b in cites:
            path = path.split("@")[-1]
            n = nlines(path)
            if n < 0 or int(a) > n or (b and int(b) > n): bad.append(f"{r['id']} -> {path}:{a}{'-'+b if b else ''} ({'no file' if n < 0 else 'beyond line ' + str(n)})")
            else: ok += 1
    print(json.dumps({"file": os.path.basename(p), "records": len(R), "extracted": len(ext), "citations_ok": ok,
                      "extracted_without_path_line": nocite, "bad_citations": bad}, indent=1))
