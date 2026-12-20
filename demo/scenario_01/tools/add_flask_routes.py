"""Deterministic Flask extraction (stdlib `ast`, no model) that fills the gap in the teammate's mapper, which maps only
top-level Python functions and so misses every Flask route defined inside `create_app()`.

  python3 -I add_flask_routes.py ATLAS_DIR SOURCE_ROOT FROM_REV TO_REV

Reads revisions/FROM_REV, writes revisions/TO_REV (parent FROM_REV) and moves CURRENT.json. Adds, per Python service:
- a Function node for every function nested in `create_app` (route handlers and helpers), CONTAINS from create_app;
- an Endpoint per `@app.route(path, methods=[...])` (one per method; default GET), HANDLED_BY the handler, EXPOSES from the
  service; Flask `<name>` / `<type:name>` path parameters become `{name}`;
- CALLS from a nested function to another nested function called by bare name, and to `db.<Class>.<method>` when the
  attribute call's method name is unique among that service's map functions.
All added records are `extracted` with `path:line`. Nothing is inferred; what it cannot resolve it leaves out.
"""
import ast, hashlib, json, os, re, sys

atlas, src, frm, to = sys.argv[1:5]
R = lambda r: os.path.join(atlas, "revisions", r)
jl = lambda p: [json.loads(l) for l in open(p) if l.strip()]
N = jl(os.path.join(R(frm), "graph", "nodes.jsonl")); E = jl(os.path.join(R(frm), "graph", "edges.jsonl"))
man = json.load(open(os.path.join(R(frm), "manifest.json")))
ids = {n["id"] for n in N}; eids = {e["id"] for e in E}
add_n, add_e = [], []

def node(nid, typ, attrs, prov):
    if nid in ids: return
    ids.add(nid); add_n.append({"id": nid, "type": typ, "namespace": "boa", "attributes": attrs, "provenance": prov,
                                "certainty": "extracted", "status": "baseline"})

def edge(s, t, rel, prov):
    tail = lambda i: i.split(":", 3)[-1].replace(":", "-") if not i.startswith("boa:file:") else i.split(":")[-1]
    eid = f"boa:e:{rel.lower()}:{tail(s)}--{tail(t)}"
    if eid in eids: return
    eids.add(eid); add_e.append({"id": eid, "source": s, "target": t, "relation": rel, "provenance": prov,
                                 "certainty": "extracted", "evidence_refs": [prov]})

for f in sorted(n["attributes"]["path"] for n in N if n["type"] == "File" and n["attributes"]["path"].endswith(".py")):
    tree = ast.parse(open(os.path.join(src, f)).read())
    svc = next(n["attributes"]["service"] for n in N if n["type"] == "File" and n["attributes"]["path"] == f)
    mod = os.path.basename(f)[:-3]
    ca = next((x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == "create_app"), None)
    if not ca: continue
    parent = f"boa:fn:{svc}:{mod}.create_app"
    if parent not in ids: continue
    nested = {x.name: x for x in ast.walk(ca) if isinstance(x, ast.FunctionDef) and x is not ca}
    fid = lambda name: f"boa:fn:{svc}:{mod}.create_app.{name}"
    methods = {}
    for n in N:   # map functions of this service, by method name, for unique attribute-call resolution
        if n["type"] == "Function" and n["attributes"].get("service") == svc:
            methods.setdefault(n["attributes"]["name"].split(".")[-1], []).append(n["id"])
    for name, fn in sorted(nested.items()):
        prov = f"{f}:{fn.lineno}"
        node(fid(name), "Function", {"name": f"{mod}.create_app.{name}", "service": svc, "nested_in": "create_app"}, prov)
        edge(parent, fid(name), "CONTAINS", prov)
        for d in fn.decorator_list:
            if isinstance(d, ast.Call) and isinstance(d.func, ast.Attribute) and d.func.attr == "route" and d.args and isinstance(d.args[0], ast.Constant):
                path = re.sub(r"<(?:[a-z]+:)?(\w+)>", r"{\1}", d.args[0].value)
                verbs = ["GET"]
                for k in d.keywords:
                    if k.arg == "methods" and isinstance(k.value, (ast.List, ast.Tuple)):
                        verbs = [v.value for v in k.value.elts if isinstance(v, ast.Constant)]
                for v in verbs:
                    ep = f"boa:ep:{svc}:{v}:{path}"; dp = f"{f}:{d.lineno}"
                    node(ep, "Endpoint", {"name": f"{v} {path}", "service": svc, "framework": "flask"}, dp)
                    edge(ep, fid(name), "HANDLED_BY", dp)
                    edge(f"boa:svc:{svc}", ep, "EXPOSES", dp)
    for name, fn in sorted(nested.items()):
        for c in ast.walk(fn):
            if not isinstance(c, ast.Call): continue
            cp = f"{f}:{c.lineno}"
            if isinstance(c.func, ast.Name) and c.func.id in nested and c.func.id != name:
                edge(fid(name), fid(c.func.id), "CALLS", cp)
            elif isinstance(c.func, ast.Attribute):
                cands = [m for m in methods.get(c.func.attr, []) if ":db." in m]
                if len(cands) == 1:
                    edge(fid(name), cands[0], "CALLS", cp)

d = R(to); os.makedirs(os.path.join(d, "graph"), exist_ok=True)
with open(os.path.join(d, "graph", "nodes.jsonl"), "w") as fh:
    for n in sorted(N + add_n, key=lambda n: n["id"]): fh.write(json.dumps(n, sort_keys=True) + "\n")
with open(os.path.join(d, "graph", "edges.jsonl"), "w") as fh:
    for e in sorted(E + add_e, key=lambda e: e["id"]): fh.write(json.dumps(e, sort_keys=True) + "\n")
man.update({"revision": to, "parent": frm,
            "tool_versions": dict(man["tool_versions"], flask="add_flask_routes.py (Python ast, deterministic)"),
            "coverage": man["coverage"].replace("Not covered: Flask @app.route routes, ", "Flask @app.route routes and functions nested in create_app. Not covered: "),
            "counts": {"nodes": len(N) + len(add_n), "edges": len(E) + len(add_e)}})
json.dump(man, open(os.path.join(d, "manifest.json"), "w"), indent=1)
mh = hashlib.sha256(open(os.path.join(d, "manifest.json"), "rb").read()).hexdigest()
json.dump({"revision": to, "manifest": f"revisions/{to}/manifest.json", "manifest_sha256": mh,
           "published_by": "demo (single writer not yet approved, D07)"}, open(os.path.join(atlas, "CURRENT.json"), "w"), indent=1)
print(json.dumps({"revision": to, "parent": frm, "added_nodes": len(add_n), "added_edges": len(add_e),
                  "endpoints_added": sum(1 for n in add_n if n["type"] == "Endpoint"),
                  "total": [len(N) + len(add_n), len(E) + len(add_e)]}))
