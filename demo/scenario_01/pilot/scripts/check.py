"""Machine checks for pilot runs: telemetry, isolation, citations. Usage: python3 -I check.py PILOT_DIR"""
import json, os, re, sys, glob
P = sys.argv[1]; SRC = os.path.join(P, "src")
EXT = r"(?:py|java|js|html|ya?ml|sql|md|txt|json|go|ts|sh|xml|properties|cfg|toml|tf|gradle|Dockerfile)"
CIT = re.compile(r"((?:(?:[\w.\-]+|\.\.\.)/)*[\w.\-]+\." + EXT + r")[:#]L?(\d+)(?:\s*[-–]\s*L?(\d+))?")
files = {}
for root, _, fs in os.walk(SRC):
    for f in fs:
        full = os.path.join(root, f); files.setdefault(f, []).append(full)
def nlines(path):
    try:
        with open(path, "rb") as fh: return fh.read().count(b"\n") + 1
    except OSError: return 0
def resolve(ref):
    """Return candidate files. Elided paths (a/.../b.java) and bare or ambiguous basenames match by suffix."""
    ref = ref.replace(SRC + "/", "")
    cand = os.path.join(SRC, ref)
    if os.path.isfile(cand): return [cand]
    head, _, tail = ref.rpartition(".../")
    tail = tail or ref; head = head.rstrip("/")
    hits = [h for h in files.get(os.path.basename(tail), []) if h.endswith("/" + tail) or os.path.basename(tail) == tail]
    if head:
        narrowed = [h for h in hits if "/" + head.split("/")[0] + "/" in h]
        hits = narrowed or hits   # unknown prefix (e.g. an alias like TH/): fall back to basename
    if not hits and "/" in tail:
        hits = files.get(os.path.basename(tail), [])
    return hits
out = {}
for s in sorted(glob.glob(os.path.join(P, "streams", "*.jsonl"))):
    rid = os.path.basename(s)[:-6]; rundir = os.path.join(P, "runs", rid)
    r = {"rid": rid, "tools": None, "mcp": None, "outside": [], "result": None}
    for line in open(s):
        try: e = json.loads(line)
        except ValueError: continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            r["tools"] = e.get("tools"); r["mcp"] = e.get("mcp_servers"); r["model"] = e.get("model")
        if e.get("type") == "assistant":
            for c in e.get("message", {}).get("content", []):
                if c.get("type") == "tool_use":
                    inp = c.get("input", {})
                    for k in ("file_path", "path"):
                        v = inp.get(k)
                        if v and not (os.path.realpath(v).startswith(os.path.realpath(SRC)) or os.path.realpath(v).startswith(os.path.realpath(rundir))):
                            r["outside"].append(v)
        if e.get("type") == "result": r["result"] = e
    res = r["result"] or {}
    text = res.get("result") or ""
    cites = CIT.findall(text); valid = 0; bad = []
    for ref, a, b in cites:
        ok = any(1 <= int(a) <= nlines(p) and (not b or int(b) <= nlines(p)) for p in resolve(ref))
        valid += ok
        if not ok: bad.append(f"{ref}:{a}")
    u = res.get("usage", {})
    out[rid] = {"ok": res.get("subtype") == "success" and not res.get("is_error"), "subtype": res.get("subtype"),
        "cost_usd": res.get("total_cost_usd"), "duration_s": round((res.get("duration_ms") or 0)/1000, 1), "turns": res.get("num_turns"),
        "in_tok": u.get("input_tokens"), "cache_read": u.get("cache_read_input_tokens"), "cache_write": u.get("cache_creation_input_tokens"), "out_tok": u.get("output_tokens"),
        "tools": r["tools"], "mcp": r["mcp"], "model": r.get("model"), "isolation_ok": not r["outside"], "outside": r["outside"][:5],
        "citations": len(cites), "citations_valid": valid, "bad_citations": bad[:10], "answer_words": len(text.split())}
    with open(os.path.join(P, "answers", rid + ".md"), "w") as fh: fh.write(text)
json.dump(out, open(os.path.join(P, "checks.json"), "w"), indent=1)
for k, v in out.items(): print(k, {x: v[x] for x in ("ok","subtype","cost_usd","duration_s","turns","isolation_ok","citations","citations_valid","answer_words")})
