"""Draw the baseline and delta maps as static SVG for the deck (stdlib only).
Usage: python3 -I make_slide_map.py LAYOUT.json VIEW(base|delta) > svg.html
Layout comes from the interactive viewer (positions and edge lists); node and edge facts come from the same JSONL."""
import json, sys, html
d = json.load(open(sys.argv[1])); v = sys.argv[2]
pos, ids, W, H = d["L"][v], (d["BE"] if v == "base" else d["DE"]), d["W"], d["H"]
COL = {"new": ("#E3EDFB", "#1559B7"), "gap": ("#FBE9E7", "#B3261E"), "old": ("#F1F2F4", "#6B7785"), "ctl": ("#E6F4EA", "#2E7D32"), "thr": ("#FFF3E0", "#EF6C00")}
def kind(i):
    n = d["nodes"][i]
    if n["type"] == "ThreatCandidate": return "thr"
    if v == "delta" and n["type"] == "Control": return "gap"
    if n["status"] == "proposed": return "new"
    return "ctl" if n["type"] == "Control" else "old"
def clip(x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    s = min((W / 2) / abs(dx or 1e-9), (H / 2) / abs(dy or 1e-9))
    return x1 + dx * s, y1 + dy * s
xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
x0, y0, x1, y1 = min(xs) - W / 2 - 14, min(ys) - H / 2 - 14, max(xs) + W / 2 + 14, max(ys) + H / 2 + 14
o = [f'<svg viewBox="{x0:.0f} {y0:.0f} {x1-x0:.0f} {y1-y0:.0f}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;font-family:Inter,Arial,sans-serif">',
     '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6B7785"/></marker>'
     '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#B3261E"/></marker></defs>']
labels = []
for k, eid in enumerate(ids):
    e = d["edges"][eid]; a, b = pos.get(e["s"]), pos.get(e["t"])
    if not a or not b: continue
    p1 = clip(a[0], a[1], b[0], b[1]); p2 = clip(b[0], b[1], a[0], a[1]); un = e["r"] == "REQUIRES"
    col = "#B3261E" if un else "#6B7785"; dash = ' stroke-dasharray="7 5"' if un or e["u"] else ""
    o.append(f'<path d="M{p1[0]:.0f} {p1[1]:.0f}L{p2[0]:.0f} {p2[1]:.0f}" stroke="{col}" stroke-width="{2.4 if un else 1.6}"{dash} fill="none" marker-end="url(#{"arr" if un else "ar"})"/>')
    length = ((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2) ** 0.5
    if length >= 120:   # short edges: label hidden (it would sit under a node); hover title is in the interactive viewer
        f = 0.35 + (k % 4) * 0.1; lx = p1[0] + (p2[0] - p1[0]) * f; ly = p1[1] + (p2[1] - p1[1]) * f - 4
        labels.append(f'<text x="{lx:.0f}" y="{ly:.0f}" font-size="12.5" fill="{col}" text-anchor="middle" paint-order="stroke" stroke="#F6F7F9" stroke-width="5">{"unbound" if un else e["r"]}</text>')
for i, (x, y, lab) in pos.items():
    fill, st = COL[kind(i)]
    o.append(f'<rect x="{x-W/2:.0f}" y="{y-H/2:.0f}" width="{W}" height="{H}" rx="8" fill="{fill}" stroke="{st}" stroke-width="2"/>')
    parts = [lab] if len(lab) <= 24 else [lab[:lab.rfind(" ", 0, 24)], lab[lab.rfind(" ", 0, 24) + 1:]]
    for j, t in enumerate(parts):
        yy = y + 4 + (j - (len(parts) - 1) / 2) * 15
        o.append(f'<text x="{x:.0f}" y="{yy:.0f}" font-size="13.5" font-weight="600" fill="#111827" text-anchor="middle">{html.escape(t)}</text>')
o += labels
o.append("</svg>")
print("\n".join(o))
