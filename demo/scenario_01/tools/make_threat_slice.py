"""Draw the threat-model slice of a /atlas proposal as static SVG for a slide (stdlib only, deterministic layout).
  python3 -I make_threat_slice.py ATLAS_DIR PROPOSAL.json > slice.svg

Columns, left to right: existing map nodes the delta attaches to (grey) | new routes (blue) | controls | threats.
Controls: green when some ENFORCES edge reaches them in parent+delta, red when a REQUIRES edge to them has no ENFORCES
from the same subject (a control gap). Edges drawn: ENFORCES, REQUIRES (dashed red when it is a gap), and threat links
(VIOLATES, MITIGATED_BY, SUBJECT_TO) between drawn nodes. Everything else is in the JSON and the generated Markdown."""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atlas_map import load_revision, gaps

atlas, pp = sys.argv[1], sys.argv[2]
p = json.load(open(pp)); _, pn, pe = load_revision(atlas, p["parent_revision"])
d = p["graph_delta"]; an, ae = d.get("add_nodes", []), d.get("add_edges", [])
byid = {n["id"]: n for n in pn + an}; new = {n["id"] for n in an}
E = pe + ae
gap_ids = {e["id"] for e in gaps(E)}
routes = [n["id"] for n in an if n["type"] == "Endpoint"]
ctl = sorted({e["target"] for e in E if e["relation"] in ("REQUIRES", "ENFORCES") and byid.get(e["target"], {}).get("type") == "Control"
              and (e["source"] in routes or e["source"] in new or e["target"] in new)})
ctx = sorted({e["source"] for e in E if e["relation"] == "ENFORCES" and e["target"] in ctl and e["source"] not in new})
sev = {t.get("node_id"): t.get("severity") for t in p.get("threats", [])}
allthr = [n["id"] for n in an if n["type"] == "ThreatCandidate"]
thr = [t for t in allthr if sev.get(t) == "HIGH"]   # the slide shows HIGH threats; the rest are counted
enforced0 = {e["target"] for e in E if e["relation"] == "ENFORCES"}
ctl.sort(key=lambda c: (c not in enforced0, c))   # controls found in code first, next to the code that enforces them
cols = [ctx, routes, ctl, thr]
W, H, GX, GY, PAD = 280, 40, 80, 10, 20
X = [PAD + i * (W + GX) for i in range(4)]
pos = {}
for ci, col in enumerate(cols):
    for ri, nid in enumerate(col):
        pos[nid] = (X[ci], PAD + 40 + ri * (H + GY))
for nid in ctx:   # align each existing node with the first control it enforces
    tg = [pos[e["target"]][1] for e in E if e["source"] == nid and e["relation"] == "ENFORCES" and e["target"] in pos]
    if tg: pos[nid] = (X[0], min(tg))
height = max(len(c) for c in cols) * (H + GY) + PAD * 2 + 40
width = X[3] + W + PAD
enforced = {e["target"] for e in E if e["relation"] == "ENFORCES"}
gapctl = {c for c in ctl if c not in enforced}   # red: nothing in the code enforces it yet (design only)
def lab(n):
    a = n.get("attributes") or {}
    t = a.get("name") or a.get("title") or n["id"].split(":", 2)[-1]
    if n["type"] == "Endpoint":
        t = a.get("name") or n["id"].split(":", 3)[-1].replace(":", " ", 1)
    return str(t)
def colour(nid):
    n = byid[nid]
    if n["type"] == "ThreatCandidate": return "#FFF3E0", "#EF6C00"
    if n["type"] == "Control": return ("#FBE9E7", "#B3261E") if nid in gapctl else ("#E6F4EA", "#2E7D32")
    return ("#E3EDFB", "#1559B7") if nid in new else ("#F1F2F4", "#6B7785")
o = [f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;font-family:Inter,Arial,sans-serif">',
     '<defs><marker id="ta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6B7785"/></marker>'
     '<marker id="tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#B3261E"/></marker>'
     '<marker id="tg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2E7D32"/></marker></defs>']
for i, t in enumerate(["Existing, map from code", "New routes", "Controls", f"HIGH threats ({len(thr)} of {len(allthr)})"]):
    o.append(f'<text x="{X[i]}" y="{PAD + 18}" font-size="17" font-weight="700" fill="#4A5361">{t}</text>')
for e in E:
    if e["source"] not in pos or e["target"] not in pos or e["relation"] not in ("ENFORCES", "REQUIRES", "VIOLATES", "MITIGATED_BY", "SUBJECT_TO"):
        continue
    (x1, y1), (x2, y2) = pos[e["source"]], pos[e["target"]]
    if x1 == x2: continue
    a, b = (x1 + W, y1 + H / 2), (x2, y2 + H / 2)
    if x1 > x2: a, b = (x1, y1 + H / 2), (x2 + W, y2 + H / 2)
    gap = e["id"] in gap_ids
    col, mk, dash, sw = ("#B3261E", "tr", ' stroke-dasharray="8 5"', 2.2) if gap else (("#2E7D32", "tg", "", 2) if e["relation"] == "ENFORCES" else ("#6B7785", "ta", "", 1.4))
    mx = (a[0] + b[0]) / 2
    o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f}C{mx:.0f} {a[1]:.0f} {mx:.0f} {b[1]:.0f} {b[0]:.0f} {b[1]:.0f}" fill="none" stroke="{col}" stroke-width="{sw}"{dash} marker-end="url(#{mk})" opacity="0.85"/>')
for nid, (x, y) in pos.items():
    f, s = colour(nid); t = lab(byid[nid]); t = t if len(t) <= 30 else t[:29] + "…"
    o.append(f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="8" fill="{f}" stroke="{s}" stroke-width="2"/>')
    o.append(f'<text x="{x + W / 2}" y="{y + H / 2 + 5}" font-size="16.5" font-weight="600" fill="#111827" text-anchor="middle">{html.escape(t)}</text>')
o.append("</svg>")
print("\n".join(o))
sys.stderr.write(json.dumps({"ctx": len(ctx), "routes": len(routes), "controls": len(ctl), "design_only_controls": len(gapctl), "threats_high": len(thr), "threats": len(allthr), "gap_edges_drawn": sum(1 for e in E if e["id"] in gap_ids and e["source"] in pos and e["target"] in pos)}) + "\n")
