"""ATLAS single writer for the demo (stdlib, deterministic, no model). Implements the layout of docs/knowledge-base.md:

  .atlas/CURRENT.json
  .atlas/revisions/<rev>/{manifest.json, graph/{nodes,edges}.jsonl, state.json, ledger.jsonl, events.jsonl,
                          evidence-index.json, MAP.md, THREAT-MODEL.md}
  .atlas/proposals/<worker>/<proposal>.json (+ generated .md)
  .atlas/evidence/<digest>/excerpt.json
  .atlas/indexes/<rev>/{endpoint-security.json, by-service.json, threats.json}
  knowledge/static/<snapshot>/manifest.json

Commands
  seal    ATLAS REV SRC_ROOT EVENT_JSON      finish a revision whose manifest and graph exist (state, ledger, events,
                                             evidence, indexes, Markdown, manifest file hashes), then move CURRENT
  promote ATLAS PROPOSAL NEW_REV SRC_ROOT EVENT_JSON
                                             validate the proposal against CURRENT, stage parent + delta as NEW_REV, seal
  snapshot KNOWLEDGE_DIR SNAPSHOT_ID         write knowledge/static/<id>/manifest.json

Rules kept: revisions are written once; CURRENT is replaced last and names the manifest digest; nothing becomes
`verified`; records a model wrote keep their certainty and get status `candidate` (graph-schema: no inferred edge
promoted by an LLM alone), and the owner approval stays UNAPPROVED until a person signs it. Excerpts from files that
hold secrets are withheld. Demo tool: not in the protected registry; Git is not the audit boundary.
"""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atlas_map

sha = lambda b: hashlib.sha256(b).hexdigest()
jl = lambda p: [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
LOC = re.compile(r"((?:src|extras|kubernetes-manifests|iac)/[\w./\-]+\.\w+):(\d+)(?:-(\d+))?")
SECRET_FILE = re.compile(r"(^extras/jwt/|secret|\.pem$|\.key$)", re.I)
SECRET_LINE = re.compile(r"(PRIVATE KEY|[A-Za-z0-9+/=]{60,}|password\s*[:=]|PASSWORD:\s*\S)", re.I)


def wjson(p, o):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as fh: json.dump(o, fh, indent=1, sort_keys=True); fh.write("\n")


def wjsonl(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as fh:
        for r in rows: fh.write(json.dumps(r, sort_keys=True) + "\n")


def revdir(atlas, rev): return os.path.join(atlas, "revisions", rev)


def load(atlas, rev):
    d = revdir(atlas, rev)
    return json.load(open(os.path.join(d, "manifest.json"))), jl(os.path.join(d, "graph", "nodes.jsonl")), jl(os.path.join(d, "graph", "edges.jsonl"))


def evidence(atlas, rev, src, nodes, edges):
    """evidence-index.json + .atlas/evidence/<digest>/excerpt.json for every path:line the graph cites."""
    refs = {}
    for r in nodes + edges:
        text = " ".join([str(r.get("provenance", ""))] + list(r.get("evidence_refs") or []))
        for path, a, b in LOC.findall(text):
            refs.setdefault((path, int(a), int(b or a)), set()).add(r["id"])
    index, missing, withheld = {}, 0, 0
    for (path, a, b), users in sorted(refs.items()):
        f = os.path.join(src, path)
        key = f"{path}:{a}" + (f"-{b}" if b != a else "")
        if not os.path.isfile(f):
            index[key] = {"status": "MISSING_FILE", "records": sorted(users)}; missing += 1; continue
        raw = open(f, "rb").read(); lines = raw.decode("utf-8", "replace").splitlines()
        if a > len(lines):
            index[key] = {"status": "MISSING_LINE", "records": sorted(users)}; missing += 1; continue
        lo, hi = max(1, a - 2), min(len(lines), max(a, b) + 2, a + 12)
        excerpt = lines[lo - 1:hi]
        held = bool(SECRET_FILE.search(path)) or any(SECRET_LINE.search(x) for x in excerpt)
        body = {"path": path, "lines": [lo, hi], "cited": [a, b], "file_sha256": sha(raw),
                "excerpt": None if held else excerpt, "withheld": "secret-bearing file or line" if held else None}
        dg = sha(json.dumps(body, sort_keys=True).encode())
        wjson(os.path.join(atlas, "evidence", dg, "excerpt.json"), body)
        withheld += held
        index[key] = {"status": "OK", "digest": dg, "file_sha256": body["file_sha256"], "records": sorted(users)}
    wjson(os.path.join(revdir(atlas, rev), "evidence-index.json"), {"revision": rev, "refs": index,
          "summary": {"refs": len(index), "missing": missing, "withheld_excerpts": withheld}})
    return {"refs": len(index), "missing": missing, "withheld": withheld}


def indexes(atlas, rev, nodes, edges):
    """Derived, rebuildable: what a developer or an agent asks first."""
    by = {n["id"]: n for n in nodes}
    gaps = atlas_map.gaps(edges)
    gap_pairs = {(e["source"], e["target"]) for e in gaps}
    out_e = {}
    for e in edges: out_e.setdefault(e["source"], []).append(e)
    threats = [n for n in nodes if n["type"] == "ThreatCandidate"]
    eps = []
    for n in sorted((n for n in nodes if n["type"] == "Endpoint"), key=lambda n: n["id"]):
        es = out_e.get(n["id"], [])
        eps.append({"endpoint": n["id"], "service": n["attributes"].get("service"), "where": n["provenance"],
                    "handler": [e["target"] for e in es if e["relation"] == "HANDLED_BY"],
                    "controls_enforced": sorted({e["target"] for e in es if e["relation"] == "ENFORCES"}),
                    "controls_required": sorted({e["target"] for e in es if e["relation"] == "REQUIRES"}),
                    "control_gaps": sorted({t for (s, t) in gap_pairs if s == n["id"]}),
                    "crosses": sorted({e["target"] for e in es if e["relation"] == "CROSSES"}),
                    "threats": sorted(t["id"] for t in threats if n["id"] in (t["attributes"].get("affects") or []))})
    svc = {}
    for x in eps:
        s = svc.setdefault(x["service"], {"endpoints": 0, "control_gaps": 0, "threats": set(), "controls": set()})
        s["endpoints"] += 1; s["control_gaps"] += len(x["control_gaps"]); s["threats"] |= set(x["threats"]); s["controls"] |= set(x["controls_enforced"])
    svc = {k: {"endpoints": v["endpoints"], "control_gaps": v["control_gaps"], "threats": sorted(v["threats"]),
               "controls_enforced": sorted(v["controls"])} for k, v in sorted(svc.items())}
    tl = [{"id": t["id"], **{k: t["attributes"].get(k) for k in ("title", "severity", "cwe", "affects", "action", "evidence_expected", "later_stage_hint")},
           "certainty": t["certainty"], "status": t["status"],
           "mitigated_by": sorted(e["target"] for e in out_e.get(t["id"], []) if e["relation"] == "MITIGATED_BY"),
           "violates": sorted(e["target"] for e in out_e.get(t["id"], []) if e["relation"] == "VIOLATES")} for t in threats]
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    tl.sort(key=lambda t: (order.get(t["severity"], 3), t["id"]))
    d = os.path.join(atlas, "indexes", rev)
    wjson(os.path.join(d, "endpoint-security.json"), {"revision": rev, "derived": True, "endpoints": eps})
    wjson(os.path.join(d, "by-service.json"), {"revision": rev, "derived": True, "services": svc})
    wjson(os.path.join(d, "threats.json"), {"revision": rev, "derived": True, "threats": tl})
    return eps, svc, tl, gaps


def esc(s): return re.sub(r"\s+", " ", str(s or "")).replace("|", "/").strip()


def threat_md(atlas, rev, man, state, eps, svc, tl, gaps, by):
    if not tl: return
    L = [f"# Threat model · revision `{rev}`", "",
         "> Generated from `graph/*.jsonl` by `atlas_writer.py`. Do not edit. Agents read the JSONL and `indexes/`.",
         f"> source `{man['source_fingerprint']['commit']}` · parent `{man.get('parent')}` · status `{man.get('status')}`", "",
         f"**{len(tl)} threat candidates** ({', '.join(f'{k} {v}' for k, v in state['threats_by_severity'].items())}) · "
         f"**{state['counts']['controls']} controls** ({state['counts']['controls_extracted']} read in code) · "
         f"**{len(gaps)} control gaps** · **{len(state['open_questions'])} open questions**. "
         "Model-written records are candidates until an owner approves them.", "",
         "## By service", "", "| Service | Endpoints | Controls enforced | Control gaps | Threats |", "|---|---|---|---|---|"]
    for k, v in svc.items():
        L.append(f"| {k} | {v['endpoints']} | {len(v['controls_enforced'])} | {v['control_gaps']} | {len(v['threats'])} |")
    edges_all = state.pop("_edges")
    gap_ids = {e["id"] for e in gaps}
    L += ["", "## Map per service: endpoints and their controls", "",
          "Solid arrow = ENFORCES (the control is applied on this request path today). Dashed red = REQUIRES with no ENFORCES: "
          "a control gap. Probes (version, ready, healthy, whereami) are left out. Keys below each diagram give the stable IDs.", ""]
    for k in svc:
        eids_ = {x["endpoint"] for x in eps if x["service"] == k and (x["controls_enforced"] or x["control_gaps"])}
        se = [e for e in edges_all if e["source"] in eids_ and (e["relation"] == "ENFORCES" or e["id"] in gap_ids)]
        if not se: continue
        ids_ = sorted(eids_) + sorted({e["target"] for e in se})
        nodes_ = [by[i] for i in ids_ if i in by]
        L += [f"### {k}", ""]
        m, alias = atlas_map.mermaid(nodes_, se, new_ids={n["id"] for n in nodes_ if n["type"] == "Control"}, gap_ids=gap_ids)
        L += m + atlas_map.keys(nodes_, se, alias) + [""]
    L += ["", "## Threats", "", "| Severity | Threat | CWE | Affects | Action | Evidence a reviewer should see |", "|---|---|---|---|---|---|"]
    for t in tl:
        aff = ", ".join(a.split(":", 3)[-1].replace(":", " ", 1) for a in (t["affects"] or []))
        L.append(f"| {esc(t['severity'])} | {esc(t['title'])} | {esc(t['cwe'])} | {esc(aff)} | {esc(t['action'])} | {esc(t['evidence_expected'])} |")
    L += ["", "## Endpoints: controls and gaps", "", "| Endpoint | Enforced | Required but not enforced | Threats |", "|---|---|---|---|"]
    lab = lambda i: esc((by.get(i, {}).get("attributes") or {}).get("name") or i.split(":")[-1])
    for x in eps:
        if not (x["controls_enforced"] or x["control_gaps"] or x["threats"]): continue
        L.append(f"| `{x['endpoint'].split(':', 2)[-1]}` | {', '.join(lab(c) for c in x['controls_enforced']) or '-'} | "
                 f"{', '.join(lab(c) for c in x['control_gaps']) or '-'} | {len(x['threats'])} |")
    L += ["", "## Open questions (UNKNOWN)", "", "| ID | Question | Owner |", "|---|---|---|"]
    L += [f"| {esc(q.get('id'))} | {esc(q.get('question'))} | {esc(q.get('owner'))} |" for q in state["open_questions"]]
    L += ["", atlas_map.FOOTER, ""]
    open(os.path.join(revdir(atlas, rev), "THREAT-MODEL.md"), "w").write("\n".join(L))


def seal(atlas, rev, src, event):
    d = revdir(atlas, rev)
    man, nodes, edges = load(atlas, rev)
    by = {n["id"]: n for n in nodes}
    parent = man.get("parent")
    pstate = json.load(open(os.path.join(revdir(atlas, parent), "state.json"))) if parent else {}
    pledger = jl(os.path.join(revdir(atlas, parent), "ledger.jsonl")) if parent else []
    pevents = jl(os.path.join(revdir(atlas, parent), "events.jsonl")) if parent else []
    ev = evidence(atlas, rev, src, nodes, edges)
    eps, svc, tl, gaps = indexes(atlas, rev, nodes, edges)
    sev = {}
    for t in tl: sev[t["severity"]] = sev.get(t["severity"], 0) + 1
    ctl = [n for n in nodes if n["type"] == "Control"]
    cand = [r for r in nodes if r.get("status") == "candidate"]
    state = {"revision": rev, "parent": parent, "status": "DRAFT", "execution": "NOT_RUN", "release": "NOT_ASSESSED",
             "owner_approval": "UNAPPROVED", "view": man.get("view"),
             "counts": {"nodes": len(nodes), "edges": len(edges), "endpoints": len(eps), "controls": len(ctl),
                        "controls_extracted": sum(1 for n in ctl if n["certainty"] == "extracted"),
                        "threat_candidates": len(tl), "control_gaps": len(gaps), "candidate_records": len(cand),
                        "inferred_records": sum(1 for r in nodes + edges if r.get("certainty") == "inferred"),
                        "verified_records": sum(1 for r in nodes + edges if r.get("certainty") == "verified")},
             "threats_by_severity": dict(sorted(sev.items(), key=lambda kv: {"HIGH": 0, "MEDIUM": 1, "LOW": 2}.get(kv[0], 3))),
             "open_questions": event.get("questions", pstate.get("open_questions", [])),
             "evidence": ev}
    wjson(os.path.join(d, "state.json"), state)
    gh = {"nodes": sha(open(os.path.join(d, "graph", "nodes.jsonl"), "rb").read()), "edges": sha(open(os.path.join(d, "graph", "edges.jsonl"), "rb").read())}
    entry = {"revision": rev, "parent": parent, "change": event["change"], "graph_sha256": gh,
             "approved_by": event.get("approved_by", "UNAPPROVED (demo single writer; owner decision D07 open)")}
    wjsonl(os.path.join(d, "ledger.jsonl"), pledger + [entry])
    prev = sha(json.dumps(pevents[-1], sort_keys=True).encode()) if pevents else None
    evs = []
    for i, e in enumerate(event["events"], 1):
        body = {"revision": rev, "seq": i, "type": e["type"], "detail": e.get("detail", {}), "parent_hash": prev}
        body["event_id"] = sha(json.dumps({k: body[k] for k in ("revision", "seq", "type", "detail")}, sort_keys=True).encode())[:24]
        evs.append(body); prev = sha(json.dumps(body, sort_keys=True).encode())
    wjsonl(os.path.join(d, "events.jsonl"), evs)
    atlas_map.render_revision(atlas, rev)
    threat_md(atlas, rev, man, dict(state, _edges=edges), eps, svc, tl, gaps, by)
    files = {}
    for root, _, fs in os.walk(d):
        for f in sorted(fs):
            rel = os.path.relpath(os.path.join(root, f), d)
            if rel != "manifest.json": files[rel] = sha(open(os.path.join(root, f), "rb").read())
    man["revision_files"] = dict(sorted(files.items()))
    man["graph_sha256"] = gh
    wjson(os.path.join(d, "manifest.json"), man)
    mh = sha(open(os.path.join(d, "manifest.json"), "rb").read())
    wjson(os.path.join(atlas, "CURRENT.json"), {"revision": rev, "manifest": f"revisions/{rev}/manifest.json", "manifest_sha256": mh,
                                                "published_by": "demo single writer (atlas_writer.py); D07 open"})
    return {"revision": rev, "nodes": len(nodes), "edges": len(edges), "threats": len(tl), "controls": len(ctl),
            "gaps": len(gaps), "evidence": ev, "manifest_sha256": mh}


def promote(atlas, ppath, new, src, event):
    cur = json.load(open(os.path.join(atlas, "CURRENT.json")))
    v = atlas_map.validate(atlas, ppath)
    if not v["ok"]: sys.exit("validation failed: " + json.dumps(v["errors"]))
    p = json.load(open(ppath))
    man, nodes, edges = load(atlas, cur["revision"])
    dl = p["graph_delta"]
    rm_n, rm_e = set(dl.get("remove_node_ids", [])), set(dl.get("remove_edge_ids", []))
    tmeta = {t["node_id"]: t for t in p.get("threats", [])}
    add = []
    for n in dl.get("add_nodes", []):
        n = json.loads(json.dumps(n))
        n["status"] = "candidate"
        n.setdefault("attributes", {})["proposal"] = p["proposal_id"]
        if n["id"] in tmeta:   # make the revision self-contained: threat facts live on the node
            t = tmeta[n["id"]]
            for k in ("title", "severity", "cwe", "affects", "action", "evidence_expected", "later_stage_hint"):
                if t.get(k) is not None: n["attributes"][k] = t[k]
        add.append(n)
    N = [n for n in nodes if n["id"] not in rm_n] + add
    E = [e for e in edges if e["id"] not in rm_e] + list(dl.get("add_edges", []))
    d = revdir(atlas, new)
    if os.path.exists(d): sys.exit(f"revision {new} exists; revisions are immutable")
    wjsonl(os.path.join(d, "graph", "nodes.jsonl"), sorted(N, key=lambda n: n["id"]))
    wjsonl(os.path.join(d, "graph", "edges.jsonl"), sorted(E, key=lambda e: e["id"]))
    man = {k: man[k] for k in ("schema_version", "source_fingerprint", "file_hashes", "omitted_for_demo") if k in man} | {
        "revision": new, "parent": cur["revision"], "view": "baseline",
        "status": "DRAFT: security layer from proposal " + p["proposal_id"] + " merged by the demo single writer without owner review",
        "tool_versions": dict(man.get("tool_versions", {}), security_layer=event.get("worker", "atlas")),
        "coverage": man.get("coverage", "") + " Security layer: " + str(p.get("coverage", {}).get("limits", ""))[:600]}
    wjson(os.path.join(d, "manifest.json"), man)
    event = dict(event, questions=p.get("questions", []))
    event["events"] = [{"type": "proposal_received", "detail": {"proposal": p["proposal_id"], "worker": p.get("worker"), **event.get("run", {})}},
                       {"type": "proposal_validated", "detail": {"validator": v["stats"], "warnings": v.get("warnings", []), **event.get("checks", {})}},
                       {"type": "owner_review", "detail": {"result": "NOT_RUN", "why": "demo; CODEOWNERS and D04/D07 owner decisions pending"}},
                       {"type": "revision_published", "detail": {"from": cur["revision"], "to": new}}]
    return seal(atlas, new, src, event)


def snapshot(kdir, sid):
    d = os.path.join(kdir, "static", sid)
    files = {f: sha(open(os.path.join(d, f), "rb").read()) for f in sorted(os.listdir(d)) if f != "manifest.json"}
    wjson(os.path.join(d, "manifest.json"), {"snapshot_id": sid, "files": files, "approval": "UNAPPROVED (synthetic stand-in, D04)",
                                             "scope": "history export feature rules H1-H4"})
    return files


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "seal": print(json.dumps(seal(sys.argv[2], sys.argv[3], sys.argv[4], json.load(open(sys.argv[5])))))
    elif c == "promote": print(json.dumps(promote(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], json.load(open(sys.argv[6])))))
    elif c == "snapshot": print(json.dumps(snapshot(sys.argv[2], sys.argv[3])))
