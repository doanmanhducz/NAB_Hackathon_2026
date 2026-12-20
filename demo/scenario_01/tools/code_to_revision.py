"""Turn the teammate mapper's output (atlas.py, .atlas/poc/<rev>/graph) into an ATLAS revision that follows the repo
conventions (docs/graph-schema.md, skills/atlas/SKILL.md, docs/knowledge-base.md). Stdlib only, deterministic.

  python3 -I code_to_revision.py POC_REV_DIR SOURCE_ROOT OUT_ATLAS_DIR REVISION SOURCE_COMMIT MAPPER_COMMIT [PATH_PREFIX]

PATH_PREFIX (for example `src/`) makes every cited path relative to the target repository root, as the hand-built map does,
when the mapper ran on a subfolder.

What it changes, and only this:
- namespace `boa`; IDs `boa:<kind>:<service>:<name>` without whitespace (endpoint `boa:ep:<svc>:<VERB>:<path>`);
- readable edge IDs `boa:e:<relation>:<source tail>--<target tail>` instead of content hashes;
- test files and everything they contain are dropped (noise for a security map);
- adds Service nodes and EXPOSES/CONTAINS edges from the directory layout (certainty inferred, said so);
- keeps every provenance, certainty and evidence_ref the mapper gave. Nothing becomes `verified`.
"""
import hashlib, json, os, re, sys

poc, src, out, rev, commit, mapper = sys.argv[1:7]
PRE = sys.argv[7] if len(sys.argv) > 7 else ""
fixp = lambda v: PRE + v if v and not v.startswith(("inferred", "declared", PRE or "\0")) else v
jl = lambda p: [json.loads(l) for l in open(p) if l.strip()]
N, E = jl(os.path.join(poc, "graph", "nodes.jsonl")), jl(os.path.join(poc, "graph", "edges.jsonl"))

def path_of(rec):
    p = str(rec.get("provenance", "")).split(":")[0]
    return p

def is_test(p):
    b = os.path.basename(p)
    return "/test/" in p or "/tests/" in p or b.startswith("test_") or b.endswith("_test.py") or b.endswith("Test.java")

def service(p):
    parts = p[len(PRE):].split("/") if PRE and p.startswith(PRE) else p.split("/")
    return parts[1] if parts[0] in ("ledger", "accounts") and len(parts) > 1 else parts[0]

def tail_name(old, svc):
    name = old.split(":", 2)[2]
    name = re.sub(r"^anthos\.samples\.bankofanthos\.[a-z]+\.", "", name)
    name = re.sub(r"^(accounts\.|ledger\.)?" + re.escape(svc) + r"\.", "", name)
    return name

newid, nodes = {}, []
for n in N:
    p = path_of(n)
    if is_test(p):
        continue
    svc = service(p)
    t = n["type"]
    if t == "Endpoint":
        verb_path = n["id"].rsplit(":", 1)[1]
        verb, path = verb_path.split(" ", 1)
        nid = f"boa:ep:{svc}:{verb}:{path}"
        attrs = {"name": f"{verb} {path}", "service": svc, "handler_class": n["id"].split(":")[2].split(".")[-1]}
    elif t == "File":
        nid = f"boa:file:{PRE}{p}"; attrs = {"path": PRE + p, "service": svc}
    else:
        nm = tail_name(n["id"], svc)
        nid = f"boa:fn:{svc}:{nm}"; attrs = {"name": nm, "service": svc}
    nid = re.sub(r"\s+", "", nid)
    newid[n["id"]] = nid
    nodes.append({"id": nid, "type": t, "namespace": "boa", "attributes": attrs, "provenance": fixp(n["provenance"]),
                  "certainty": n["certainty"], "status": "baseline"})

svcs = sorted({n["attributes"]["service"] for n in nodes})
for s in svcs:
    nodes.append({"id": f"boa:svc:{s}", "type": "Service", "namespace": "boa", "attributes": {"name": s},
                  "provenance": "inferred: source directory layout", "certainty": "inferred", "status": "baseline"})

def tail(i):
    return i.split(":")[-1] if i.startswith("boa:file:") else i.split(":", 3)[-1].replace(":", "-")

edges, seen = [], set()
def add_edge(s, t, rel, prov, cert, ev):
    base = f"boa:e:{rel.lower()}:{tail(s)}--{tail(t)}"
    eid, k = base, 2
    while eid in seen:
        eid, k = f"{base}-{k}", k + 1
    seen.add(eid)
    edges.append({"id": eid, "source": s, "target": t, "relation": rel, "provenance": prov, "certainty": cert, "evidence_refs": ev})

for e in sorted(E, key=lambda e: (e["relation"], newid.get(e["source"], ""), newid.get(e["target"], ""))):
    s, t = newid.get(e["source"]), newid.get(e["target"])
    if not s or not t:
        continue
    add_edge(s, t, e["relation"], fixp(e["provenance"]), e["certainty"], [fixp(x) for x in e.get("evidence_refs", [])])
for n in nodes:
    if n["type"] == "File":
        add_edge(f"boa:svc:{n['attributes']['service']}", n["id"], "CONTAINS", "inferred: source directory layout", "inferred", [])
    if n["type"] == "Endpoint":
        add_edge(f"boa:svc:{n['attributes']['service']}", n["id"], "EXPOSES", n["provenance"], "extracted", [n["provenance"]])

files = sorted({n["attributes"]["path"] for n in nodes if n["type"] == "File"})
hashes = {f: hashlib.sha256(open(os.path.join(src, f[len(PRE):]), "rb").read()).hexdigest() for f in files}
d = os.path.join(out, "revisions", rev)
os.makedirs(os.path.join(d, "graph"), exist_ok=True)
with open(os.path.join(d, "graph", "nodes.jsonl"), "w") as fh:
    for n in sorted(nodes, key=lambda n: n["id"]): fh.write(json.dumps(n, sort_keys=True) + "\n")
with open(os.path.join(d, "graph", "edges.jsonl"), "w") as fh:
    for e in sorted(edges, key=lambda e: e["id"]): fh.write(json.dumps(e, sort_keys=True) + "\n")
man = {"schema_version": "atlas-manifest/0.1", "revision": rev, "parent": None, "view": "baseline",
       "status": "demo baseline built by code; treated as accepted for the demo; no DEV-A publication (D07 open)",
       "source_fingerprint": {"repo": "GoogleCloudPlatform/bank-of-anthos", "commit": commit},
       "tool_versions": {"map": f"atlas.py at {mapper} (Python ast, Java via SpringMap.java), then code_to_revision.py"},
       "coverage": ("code structure only: Java controller routes (literal path and verb), top-level functions, simple calls; "
                    "Python functions and calls. Not covered: Flask @app.route routes, library calls such as JWT verification, "
                    "configuration, controls, threats. Services: " + ", ".join(svcs) + ". Test files excluded."),
       "omitted_for_demo": ["state.json", "ledger.jsonl", "events.jsonl", "evidence-index.json"],
       "file_hashes": hashes, "counts": {"nodes": len(nodes), "edges": len(edges)}}
json.dump(man, open(os.path.join(d, "manifest.json"), "w"), indent=1)
mh = hashlib.sha256(open(os.path.join(d, "manifest.json"), "rb").read()).hexdigest()
json.dump({"revision": rev, "manifest": f"revisions/{rev}/manifest.json", "manifest_sha256": mh,
           "published_by": "demo (single writer not yet approved, D07)"}, open(os.path.join(out, "CURRENT.json"), "w"), indent=1)
print(json.dumps({"revision": rev, "nodes": len(nodes), "edges": len(edges), "services": svcs, "files": len(files)}))
