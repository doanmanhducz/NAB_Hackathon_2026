"""Map convention checker (demo, stdlib only).

  python3 -I check_convention.py LABEL NODES.jsonl EDGES.jsonl [--manifest M.json] [--md MAP.md]

Checks a graph (and optionally its Markdown projection) against the conventions the repository states:
docs/graph-schema.md (fields, node types, relations, certainty), skills/atlas/SKILL.md (namespace-qualified IDs,
Mermaid with literal -->, no HTML, node and edge keys, no fabricated evidence) and docs/knowledge-base.md (manifest).
Each result is PASS, FAIL or INFO. INFO means "allowed but worth knowing", never counted as a pass.
Prints one JSON object; exit code 0 always (this is a review aid, not a gate).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atlas_map import NODE_TYPES, RELATIONS, NODE_FIELDS, EDGE_FIELDS, CERTAINTY

LOC = re.compile(r"[\w./\-]+\.\w+:\d+")
QID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*:[A-Za-z0-9_-]+:\S+$")
MANIFEST = ["schema_version", "revision", "parent", "view", "source_fingerprint", "tool_versions", "coverage", "file_hashes"]


def jl(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def main():
    a = sys.argv[1:]
    label, npath, epath = a[0], a[1], a[2]
    man = md = None
    if "--manifest" in a: man = json.load(open(a[a.index("--manifest") + 1]))
    if "--md" in a: md = open(a[a.index("--md") + 1]).read()
    N, E = jl(npath), jl(epath)
    R = []

    def add(cid, ok, what, detail=""):
        R.append({"id": cid, "result": "PASS" if ok is True else ("FAIL" if ok is False else "INFO"), "check": what, "detail": detail})

    miss = [n.get("id") for n in N if any(f not in n for f in NODE_FIELDS)]
    add("C1", not miss, "every node has the 7 schema fields", f"{len(miss)} missing" if miss else "")
    miss = [e.get("id") for e in E if any(f not in e for f in EDGE_FIELDS)]
    add("C2", not miss, "every edge has the 7 schema fields", f"{len(miss)} missing" if miss else "")
    bad = sorted({n["type"] for n in N if n.get("type") not in NODE_TYPES})
    add("C3", not bad, "node types come from graph-schema layers", f"unknown: {bad}" if bad else "")
    bad = sorted({e["relation"] for e in E if e.get("relation") not in RELATIONS})
    add("C4", not bad, "relations come from graph-schema layers", f"unknown: {bad}" if bad else "")
    bad = [r.get("id") for r in N + E if r.get("certainty") not in CERTAINTY]
    ver = [r.get("id") for r in N + E if r.get("certainty") == "verified"]
    add("C5", not bad and not ver, "certainty in {declared, extracted, inferred}; nothing claims verified", f"bad {len(bad)}, verified {len(ver)}")
    nq = [n["id"] for n in N if not QID.match(n.get("id", ""))]
    add("C6", not nq, "node IDs are namespace:kind:name", f"{len(nq)} not qualified" if nq else "")
    nsm = [n["id"] for n in N if n.get("namespace") != n.get("id", "").split(":")[0]]
    add("C7", not nsm, "node.namespace equals the ID prefix", f"{len(nsm)} mismatched" if nsm else "")
    ids = [r["id"] for r in N + E]
    d = sorted({i for i in ids if ids.count(i) > 1})
    add("C8", not d, "IDs are unique", f"{len(d)} duplicated" if d else "")
    nid = {n["id"] for n in N}
    dang = [e["id"] for e in E if e["source"] not in nid or e["target"] not in nid]
    add("C9", not dang, "every edge endpoint exists", f"{len(dang)} dangling" if dang else "")
    hashed = [e["id"] for e in E if re.search(r":[0-9a-f]{16,}$", e["id"])]
    add("C10", False if hashed else True, "edge IDs are readable and stable under edits (not content hashes)",
        f"{len(hashed)} of {len(E)} edge IDs are opaque hashes; a hash changes with any renamed endpoint, so a rename map is needed" if hashed else "")
    ext = [r for r in N + E if r.get("certainty") == "extracted"]
    nol = [r["id"] for r in ext if not LOC.search(str(r.get("provenance", "")) + " ".join(r.get("evidence_refs", []) if isinstance(r.get("evidence_refs"), list) else []))]
    add("C11", not nol, "every extracted record cites path:line", f"{len(nol)} without" if nol else "")
    noev = sum(1 for e in E if not e.get("evidence_refs"))
    add("C12", None, "edges with empty evidence_refs (must be shown as MISSING, never invented)", f"{noev} of {len(E)}")
    types = {n["type"] for n in N}
    sec = {"Endpoint": "Endpoint" in types, "Control": "Control" in types, "Invariant": "Invariant" in types, "ThreatCandidate": "ThreatCandidate" in types}
    add("C13", all(sec.values()), "security layer present (Endpoint, Control, Invariant, ThreatCandidate)", "missing: " + ", ".join(k for k, v in sec.items() if not v) if not all(sec.values()) else "")
    rel = {e["relation"] for e in E}
    add("C14", {"HANDLED_BY", "REQUIRES", "ENFORCES"} <= rel, "route-to-handler and control (REQUIRES/ENFORCES) relations present", "missing: " + ", ".join(sorted({"HANDLED_BY", "REQUIRES", "ENFORCES"} - rel)))
    tests = [n["id"] for n in N if n["type"] == "File" and re.search(r"(^|/)(tests?|test_[^/]*)", n["id"].split(":", 2)[-1])]
    add("C15", None, "test files included as map nodes (noise for a security map)", f"{len(tests)} test files" if tests else "none")
    if man is not None:
        mm = [k for k in MANIFEST if k not in man]
        add("C16", not mm, "manifest has the documented fields", f"missing: {mm}" if mm else "")
    else:
        add("C16", False, "manifest has the documented fields", "no manifest supplied")
    if md is None:
        add("C17", False, "human projection (Markdown) supplied", "none")
    else:
        mer = re.search(r"```mermaid(.*?)```", md, re.S)
        add("C17", bool(mer), "projection contains a Mermaid flowchart", "" if mer else "no Mermaid block (plain text list only)")
        if mer:
            # Several diagrams may share one document; each is checked against the keys that follow it (up to the next diagram).
            parts = re.split(r"```mermaid", md)[1:]
            blocks = [(pp.split("```", 1)[0], pp.split("```", 1)[1] if "```" in pp else "") for pp in parts]
            m = "".join(b for b, _ in blocks)
            add("C18", "--&gt;" not in m and not re.search(r"<br|&[a-z]+;", m), "Mermaid uses literal --> and no HTML", f"{len(blocks)} diagram(s)")
            bad19, na, nk, keyed_e, drawn = [], 0, 0, 0, 0
            for i, (b, after) in enumerate(blocks):
                al = set(re.findall(r"^\s+(n\d+)\[", b, re.M))
                kd = set(re.findall(r"^(?:- `|\| ?`?)(n\d+)`? \|", after, re.M))
                na += len(al); nk += len(kd & al)
                if not al or al != kd: bad19.append(i + 1)
                keyed_e += len(set(re.findall(r"^(?:- `|\| ?`?)([\w:.\-/(),{}]+)`? \| `?[\w:.\-/{}(),]+`? \| `?[A-Z_]+`? \|", after, re.M)))
                drawn += len(re.findall(r"^\s+n\d+ -[.-]*->", b, re.M))   # edges actually drawn
            add("C19", not bad19, "node key `alias | stable ID | type` covers every alias", f"{na} aliases, {nk} keyed" + (f"; diagrams failing: {bad19}" if bad19 else ""))
            add("C20", keyed_e >= drawn * 0.9 if drawn else True, "edge key `edge ID | source | relation | target` covers the drawn edges", f"{keyed_e} keyed, {drawn} drawn ({len(E)} in graph)")
        else:
            add("C19", False, "node key `alias | stable ID | type`", "no Mermaid, so no aliases")
            add("C20", False, "edge key", "no Mermaid")
        if mer:   # size of the largest single diagram
            sizes = [(len(re.findall(r"^\s+n\d+\[", b, re.M)), len(re.findall(r"^\s+n\d+ -[.-]*->", b, re.M))) for b, _ in blocks]
            dn, de = max(sizes, key=lambda t: t[0] + t[1])
        else:
            dn, de = len(N), len(E)
        add("C21", dn + de <= 120, "projection is small enough to read (SKILL: a small flowchart per view)", f"{dn} nodes + {de} edges drawn ({len(N)} + {len(E)} in graph)")
    out = {"label": label, "nodes": len(N), "edges": len(E),
           "summary": {k: sum(1 for r in R if r["result"] == k) for k in ("PASS", "FAIL", "INFO")}, "checks": R}
    print(json.dumps(out, indent=1))


main()
