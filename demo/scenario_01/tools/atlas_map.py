"""ATLAS map tool (demo, stdlib only, no network).

  python3 -I atlas_map.py render-revision ATLAS_DIR REVISION      -> writes revisions/<rev>/MAP.md
  python3 -I atlas_map.py render-proposal ATLAS_DIR PROPOSAL.json -> writes PROPOSAL.md next to it
  python3 -I atlas_map.py validate ATLAS_DIR PROPOSAL.json        -> prints a JSON report, exit 1 on errors

Canonical data is JSON/JSONL (docs/knowledge-base.md). The Markdown is generated for people and is
never edited by hand. Mermaid is a projection. Demo tool: not in the protected tool registry.
"""
import json, os, re, sys

NODE_TYPES = {"File", "Function", "CallSite", "Source", "Sink", "Repo", "Service", "Endpoint", "Event", "DataAsset",
              "PackageVersion", "Release", "Advisory", "Actor", "Role", "Permission", "Boundary", "Control", "Domain",
              "Capability", "Operation", "State", "Invariant", "ThreatCandidate", "CWE", "CVE", "Condition", "Impact",
              "Task", "Worker", "Rule", "Finding", "Evidence", "Change"}
RELATIONS = {"CONTAINS", "CALLS", "FLOWS_TO", "CONTROL_DEPENDS_ON", "EXPOSES", "HANDLED_BY", "INVOKES", "READS", "WRITES",
             "PUBLISHES", "CONSUMES", "USES", "DEPENDS_ON", "AFFECTED_BY", "REQUIRES", "ENFORCES", "CROSSES", "OWNS",
             "IMPLEMENTS", "TRANSITIONS_TO", "SUBJECT_TO", "HAS_PRECONDITION", "HAS_EFFECT", "VIOLATES", "MITIGATED_BY",
             "ASSIGNED_TO", "APPLIES", "CHANGES", "VERIFIES", "SUPPORTS"}
NODE_FIELDS = ["id", "type", "namespace", "attributes", "provenance", "certainty", "status"]
EDGE_FIELDS = ["id", "source", "target", "relation", "provenance", "certainty", "evidence_refs"]
CERTAINTY = {"declared", "extracted", "inferred", "verified"}
ID_RX = re.compile(r"^[a-z0-9][a-z0-9-]*:[a-z0-9-]+:.+$")
FOOTER = "`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`"


def jsonl(path):
    with open(path) as fh:
        return [json.loads(l) for l in fh if l.strip()]


def load_revision(atlas, rev):
    d = os.path.join(atlas, "revisions", rev)
    return (json.load(open(os.path.join(d, "manifest.json"))), jsonl(os.path.join(d, "graph", "nodes.jsonl")),
            jsonl(os.path.join(d, "graph", "edges.jsonl")))


def label(n):
    a = n.get("attributes") or {}
    t = a.get("name") or a.get("title") or a.get("text") or a.get("path") or n["id"].split(":", 2)[-1]
    t = re.sub(r"[\"<>{}\[\]|`#&;]", " ", str(t))
    t = re.sub(r"\s+", " ", t).strip()
    return (t[:46] + "…") if len(t) > 47 else t


def gaps(nodes_edges):
    edges = nodes_edges
    enf = {(e["source"], e["target"]) for e in edges if e["relation"] == "ENFORCES"}
    return [e for e in edges if e["relation"] == "REQUIRES" and (e["source"], e["target"]) not in enf]


def mermaid(nodes, edges, new_ids=frozenset(), gap_ids=frozenset()):
    alias = {n["id"]: f"n{i}" for i, n in enumerate(nodes, 1)}
    out = ["```mermaid", "flowchart LR"]
    for n in nodes:
        out.append(f'  {alias[n["id"]]}["{n["type"]}: {label(n)}"]')
    styles = []
    for i, e in enumerate(edges):
        arrow = "-.->" if e["id"] in gap_ids else "-->"
        tail = e["id"].split(":")[-1]
        lab = f'{tail} {e["relation"]}' if len(tail) <= 14 and re.fullmatch(r"[\w.-]+", tail) else e["relation"]   # long IDs live in the edge key
        out.append(f'  {alias[e["source"]]} {arrow}|{lab}| {alias[e["target"]]}')
        if e["id"] in gap_ids:
            styles.append(f"  linkStyle {i} stroke:#B3261E,stroke-width:2px")
    out.append("  classDef new fill:#E3ECFA,stroke:#1559B7,color:#0F1B2D")
    out.append("  classDef ctx fill:#F1F2F4,stroke:#9AA3AE,color:#4A5361")
    out.append("  classDef threat fill:#FBE9E7,stroke:#B3261E,color:#0F1B2D")
    for n in nodes:
        cls = "threat" if n["type"] == "ThreatCandidate" else ("new" if n["id"] in new_ids or not new_ids else "ctx")
        out.append(f'  class {alias[n["id"]]} {cls}')
    out += styles + ["```"]
    return out, alias


def keys(nodes, edges, alias):
    out = ["", "**Node key** · `alias | stable ID | type | certainty | provenance`", ""]
    out += [f'- `{alias[n["id"]]} | {n["id"]} | {n["type"]} | {n["certainty"]} | {n["provenance"]}`' for n in nodes]
    out += ["", "**Edge key** · `edge ID | source | relation | target | certainty | evidence`", ""]
    out += [f'- `{e["id"]} | {e["source"]} | {e["relation"]} | {e["target"]} | {e["certainty"]} | '
            f'{", ".join(e.get("evidence_refs") or []) or "MISSING"}`' for e in edges]
    return out


def render_revision(atlas, rev):
    man, nodes, edges = load_revision(atlas, rev)
    g = {e["id"] for e in gaps(edges)}
    lines = [f"# ATLAS map · revision `{rev}`", "",
             f"> Generated from `graph/*.jsonl` by `atlas_map.py`. Do not edit. Canonical data is the JSONL.",
             f"> source `{man.get('source_fingerprint', {}).get('commit', 'UNKNOWN')}` · view `{man.get('view')}` · "
             f"parent `{man.get('parent')}` · status `{man.get('status', 'UNKNOWN')}` · {len(nodes)} nodes, {len(edges)} edges", ""]
    if len(nodes) > 40:   # too big for one flowchart: draw the entry slice, key the whole graph
        byid = {n["id"]: n for n in nodes}
        eps = {n["id"] for n in nodes if n["type"] == "Endpoint"}
        hs = {e["target"] for e in edges if e["relation"] == "HANDLED_BY" and e["source"] in eps}
        cs = {e["target"] for e in edges if e["relation"] == "CALLS" and e["source"] in hs}
        keep = eps | hs | cs
        se = [e for e in edges if e["source"] in keep and e["target"] in keep and e["relation"] in ("HANDLED_BY", "CALLS")]
        what = "endpoints, their handlers, functions the handlers call"
        if len(keep) + len(se) > 120:   # still too big: endpoints and handlers only
            keep = eps | hs; what = "endpoints and their handlers"
            se = [e for e in edges if e["source"] in keep and e["target"] in keep and e["relation"] == "HANDLED_BY"]
        lines += [f"Entry slice: {len(keep)} of {len(nodes)} nodes ({what}). "
                  "The whole graph is in `graph/*.jsonl`; agents read that.", ""]
        m, alias = mermaid([byid[i] for i in sorted(keep)], se, gap_ids=g)
        lines += m + keys([byid[i] for i in sorted(keep)], se, alias)
    else:
        m, alias = mermaid(nodes, edges, gap_ids=g)
        lines += m + keys(nodes, edges, alias)
    lines += ["", f"Coverage: {man.get('coverage', 'UNKNOWN')}", "", FOOTER, ""]
    path = os.path.join(atlas, "revisions", rev, "MAP.md")
    open(path, "w").write("\n".join(lines))
    return path


def esc(s):
    return re.sub(r"\s+", " ", str(s or "")).replace("|", "/").strip()


def render_proposal(atlas, ppath):
    p = json.load(open(ppath))
    _, pnodes, pedges = load_revision(atlas, p["parent_revision"])
    d = p.get("graph_delta", {})
    an, ae = d.get("add_nodes", []), d.get("add_edges", [])
    new_ids = {n["id"] for n in an}
    byid = {n["id"]: n for n in pnodes}
    ctx_ids = {x for e in ae for x in (e["source"], e["target"]) if x not in new_ids and x in byid}
    nodes = [byid[i] for i in sorted(ctx_ids)] + an
    g = {e["id"] for e in gaps(pedges + ae) if e["id"] in {x["id"] for x in ae}}
    lines = [f"# ATLAS proposal · {esc(p.get('feature', {}).get('title'))}", "",
             f"> Generated from `{os.path.basename(ppath)}` by `atlas_map.py`. Do not edit. Agents read the JSON.",
             f"> proposal `{p.get('proposal_id')}` · status `{p.get('status')}` · parent `{p.get('parent_revision')}` · "
             f"source `{p.get('source_commit')}` · +{len(an)} nodes, +{len(ae)} edges, "
             f"-{len(d.get('remove_node_ids', []))} nodes, -{len(d.get('remove_edge_ids', []))} edges", "",
             esc(p.get("feature", {}).get("requirement")), "",
             "Grey = parent revision context · blue = proposed · red = threat candidate · dashed red edge = required control not enforced.", ""]
    m, alias = mermaid(nodes, ae, new_ids=new_ids, gap_ids=g)
    lines += m + keys(nodes, ae, alias)
    lines += ["", "## Threat candidates → actions in this PR", "",
              "| Severity | Threat | CWE | Action in this PR | Evidence a reviewer should see | Hint for later stages |", "|---|---|---|---|---|---|"]
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    for t in sorted(p.get("threats", []), key=lambda t: order.get(t.get("severity"), 3)):
        lines.append(f'| {esc(t.get("severity"))} | {esc(t.get("title"))} | {esc(t.get("cwe"))} | {esc(t.get("action"))} | '
                     f'{esc(t.get("evidence_expected"))} | {esc(t.get("later_stage_hint"))} |')
    lines += ["", "## Control gaps (REQUIRES without ENFORCES)", ""]
    lines += [f'- `{esc(c.get("requires_edge"))}`: `{esc(c.get("subject"))}` → `{esc(c.get("control"))}`. {esc(c.get("why"))}'
              for c in p.get("control_gaps", [])] or ["- none listed"]
    lines += ["", "## Open questions (UNKNOWN)", "", "| ID | Question | Why unknown | Owner |", "|---|---|---|---|"]
    lines += [f'| {esc(q.get("id"))} | {esc(q.get("question"))} | {esc(q.get("reason"))} | {esc(q.get("owner"))} |'
              for q in p.get("questions", [])]
    lines += ["", "## Domain rules applied", ""]
    lines += [f'- {esc(r.get("id"))} · {esc(r.get("pack"))} · approval: {esc(r.get("approval"))}' for r in p.get("domain_rules", [])] or ["- none"]
    cov = p.get("coverage", {})
    lines += ["", f'Coverage: read {len(cov.get("read", []))} paths. {esc(cov.get("limits"))}', "", FOOTER, ""]
    out = ppath[:-5] + ".md"
    open(out, "w").write("\n".join(lines))
    return out


def validate(atlas, ppath):
    errs, warns = [], []
    try:
        cur = json.load(open(os.path.join(atlas, "CURRENT.json")))
    except Exception as e:
        return {"ok": False, "errors": [f"CURRENT.json unreadable: {e}"]}
    try:
        p = json.load(open(ppath))
    except Exception as e:
        return {"ok": False, "errors": [f"proposal is not valid JSON: {e}"]}
    for k in ("schema", "proposal_id", "worker", "status", "parent_revision", "graph_delta", "threats", "control_gaps", "questions"):
        if k not in p:
            errs.append(f"missing field {k}")
    if p.get("parent_revision") != cur.get("revision"):
        errs.append(f"STALE_REVISION: parent {p.get('parent_revision')} != CURRENT {cur.get('revision')}")
        return {"ok": False, "errors": errs}
    _, pn, pe = load_revision(atlas, cur["revision"])
    d = p.get("graph_delta", {})
    an, ae = d.get("add_nodes", []), d.get("add_edges", [])
    ids = [n.get("id") for n in pn + an] + [e.get("id") for e in pe + ae]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        errs.append(f"duplicate ids: {dup[:5]}")
    for n in an:
        miss = [f for f in NODE_FIELDS if f not in n]
        if miss: errs.append(f"node {n.get('id')} missing {miss}")
        if n.get("type") not in NODE_TYPES: errs.append(f"node {n.get('id')} unknown type {n.get('type')}")
        if n.get("certainty") not in CERTAINTY: errs.append(f"node {n.get('id')} bad certainty {n.get('certainty')}")
        if n.get("certainty") == "verified": errs.append(f"node {n.get('id')} claims verified")
        if not ID_RX.match(str(n.get("id", ""))): warns.append(f"node id not namespace-qualified: {n.get('id')}")
    allnodes = {n.get("id") for n in pn + an}
    for e in ae:
        miss = [f for f in EDGE_FIELDS if f not in e]
        if miss: errs.append(f"edge {e.get('id')} missing {miss}")
        if e.get("relation") not in RELATIONS: errs.append(f"edge {e.get('id')} unknown relation {e.get('relation')}")
        for end in ("source", "target"):
            if e.get(end) not in allnodes: errs.append(f"edge {e.get('id')} dangling {end} {e.get(end)}")
        if e.get("certainty") == "verified": errs.append(f"edge {e.get('id')} claims verified")
    for t in p.get("threats", []):
        if t.get("node_id") not in {n.get("id") for n in an if n.get("type") == "ThreatCandidate"}:
            errs.append(f"threat {t.get('title')} has no ThreatCandidate node in add_nodes")
    gap_edges = {e["id"] for e in gaps(pe + ae)} & {e.get("id") for e in ae}
    listed = {c.get("requires_edge") for c in p.get("control_gaps", [])}
    if gap_edges - listed: warns.append(f"control gaps not listed: {sorted(gap_edges - listed)}")
    blob = json.dumps(p)
    if re.search(r"<[a-zA-Z/][^>]*>|&[a-z]+;", blob): errs.append("HTML or entities in strings")
    stats = {"add_nodes": len(an), "add_edges": len(ae), "new_endpoints": sum(1 for n in an if n.get("type") == "Endpoint"),
             "threats": len(p.get("threats", [])), "control_gaps_computed": len(gap_edges), "control_gaps_listed": len(listed),
             "questions": len(p.get("questions", []))}
    if not errs:
        md = render_proposal(atlas, ppath)
        txt = open(md).read()
        mer = txt.split("```mermaid", 1)[1].split("```", 1)[0]
        if "--&gt;" in mer or re.search(r"<br|&[a-z]+;", mer): errs.append("Mermaid contains HTML")
        aliases = set(re.findall(r"^\s+(n\d+)\[", mer, re.M))
        keyed = set(re.findall(r"^- `(n\d+) \|", txt, re.M))
        if aliases != keyed: errs.append("node key does not cover every alias")
        stats["rendered"] = os.path.basename(md)
    return {"ok": not errs, "errors": errs, "warnings": warns, "stats": stats}


if __name__ == "__main__":
    cmd, atlas, arg = sys.argv[1], sys.argv[2], sys.argv[3]
    if cmd == "render-revision":
        print(render_revision(atlas, arg))
    elif cmd == "render-proposal":
        print(render_proposal(atlas, arg))
    elif cmd == "validate":
        r = validate(atlas, arg); print(json.dumps(r, indent=1)); sys.exit(0 if r["ok"] else 1)
