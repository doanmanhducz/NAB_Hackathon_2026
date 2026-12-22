"""Static SVG of a revision's security layer for chosen services (stdlib, deterministic): endpoints (left) to controls
(right). Solid green = ENFORCES; dashed red = REQUIRES with no ENFORCES (a control gap). Probes are left out.
  python3 -I make_service_slice.py ATLAS_DIR REVISION svc1,svc2 > slice.svg"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atlas_map import load_revision, gaps
atlas, rev, svcs = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
_, N, E = load_revision(atlas, rev); by = {n["id"]: n for n in N}
probe = re.compile(r":GET:/(version|ready|healthy|whereami)$")
gap = {e["id"] for e in gaps(E)}
eps = [n["id"] for n in N if n["type"] == "Endpoint" and n["attributes"].get("service") in svcs and not probe.search(n["id"])]
se = [e for e in E if e["source"] in eps and (e["relation"] == "ENFORCES" or e["id"] in gap) and by.get(e["target"], {}).get("type") == "Control"]
enforced = {e["target"] for e in E if e["relation"] == "ENFORCES"}
ctl = sorted({e["target"] for e in se}, key=lambda c: (c not in enforced, by[c]["attributes"].get("name", c)))
eps = sorted({e["source"] for e in se}, key=lambda i: (by[i]["attributes"].get("service"), i))
W1, W2, H, GY, GX, PAD = 330, 400, 40, 12, 300, 20
pos = {}
for i, c in enumerate(ctl): pos[c] = (PAD + W1 + GX, PAD + 40 + i * (H + GY))
span = len(ctl) * (H + GY); step = span / max(len(eps), 1)
for i, e in enumerate(eps): pos[e] = (PAD, PAD + 40 + i * step + (step - H - GY) / 2)
w, h = PAD * 2 + W1 + GX + W2, PAD * 2 + 40 + max(len(ctl), len(eps)) * (H + GY)
o = [f'<svg viewBox="0 0 {w:.0f} {h:.0f}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;font-family:Inter,Arial,sans-serif">',
     '<defs><marker id="sg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2E7D32"/></marker>'
     '<marker id="sr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#B3261E"/></marker></defs>',
     f'<text x="{PAD}" y="{PAD + 18}" font-size="18" font-weight="700" fill="#4A5361">Endpoints ({", ".join(svcs)})</text>',
     f'<text x="{PAD + W1 + GX}" y="{PAD + 18}" font-size="18" font-weight="700" fill="#4A5361">Controls</text>']
for e in se:
    (x1, y1), (x2, y2) = pos[e["source"]], pos[e["target"]]
    a, b = (x1 + W1, y1 + H / 2), (x2, y2 + H / 2); mx = (a[0] + b[0]) / 2
    g = e["id"] in gap
    col, mk, dash = ("#B3261E", "sr", ' stroke-dasharray="8 5"') if g else ("#2E7D32", "sg", "")
    o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f}C{mx:.0f} {a[1]:.0f} {mx:.0f} {b[1]:.0f} {b[0]:.0f} {b[1]:.0f}" fill="none" stroke="{col}" stroke-width="2"{dash} marker-end="url(#{mk})" opacity="0.85"/>')
def box(i, x, y, wd, fill, st, t):
    t = t if len(t) <= int(wd / 9.4) else t[:int(wd / 9.4) - 1] + "…"
    o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{wd}" height="{H}" rx="8" fill="{fill}" stroke="{st}" stroke-width="2"/>'
             f'<text x="{x + wd / 2:.0f}" y="{y + H / 2 + 6:.0f}" font-size="16.5" font-weight="600" fill="#111827" text-anchor="middle">{html.escape(t)}</text>')
for i in eps:
    a = by[i]["attributes"]; box(i, *pos[i], W1, "#F1F2F4", "#6B7785", f'{a.get("service")}  {a.get("name") or i.split(":", 3)[-1]}')
for c in ctl:
    box(c, *pos[c], W2, *(("#E6F4EA", "#2E7D32") if c in enforced else ("#FBE9E7", "#B3261E")), by[c]["attributes"].get("name") or c.split(":")[-1])
o.append("</svg>"); print("\n".join(o))
sys.stderr.write(json.dumps({"endpoints": len(eps), "controls": len(ctl), "in_code": sum(c in enforced for c in ctl), "gap_edges": sum(e["id"] in gap for e in se)}) + "\n")
