"""Coverage of a whole-application threat model (stdlib, deterministic). Form and reach only, never correctness.
  python3 -I check_coverage.py ATLAS_DIR PROPOSAL.json

Per endpoint of the parent revision: is it touched by the security layer (any added edge from or to it), does it
REQUIRE or ENFORCE controls, is it named in some threat's `affects`, or is it listed as a low-risk probe in
coverage.limits? Also: services reached, threats with no link to a control or invariant, controls with no evidence
line, boundaries and data assets with nothing crossing or reading them, and the control gaps per service."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atlas_map import load_revision, gaps

atlas, pp = sys.argv[1], sys.argv[2]
p = json.load(open(pp)); _, pn, pe = load_revision(atlas, p["parent_revision"])
d = p["graph_delta"]; an, ae = d.get("add_nodes", []), d.get("add_edges", [])
byid = {n["id"]: n for n in pn + an}
eps = sorted(n["id"] for n in pn if n["type"] == "Endpoint")
probe = re.compile(r":GET:/(version|ready|healthy|whereami)$")
limits = json.dumps(p.get("coverage", {}))
affects = {a for t in p.get("threats", []) for a in (t.get("affects") or [])}
touch = {x for e in ae for x in (e["source"], e["target"])}
req = {e["source"] for e in ae if e["relation"] == "REQUIRES"}
enf = {e["source"] for e in ae if e["relation"] == "ENFORCES"}
rows, un = [], []
for ep in eps:
    tail = ep.split(":", 3)[-1]
    r = {"endpoint": ep, "probe": bool(probe.search(ep)), "touched": ep in touch, "requires": ep in req, "enforces": ep in enf,
         "in_threat": ep in affects, "listed_low_risk": tail.split(":", 1)[-1] in limits or ep in limits}
    r["assessed"] = r["touched"] or r["in_threat"] or (r["probe"] and r["listed_low_risk"])
    rows.append(r)
    if not r["assessed"]: un.append(ep)
nonprobe = [r for r in rows if not r["probe"]]
G = gaps(pe + ae)
gap_by_svc = {}
for e in G:
    s = byid.get(e["source"], {}).get("attributes", {}).get("service") or e["source"].split(":")[2]
    gap_by_svc[s] = gap_by_svc.get(s, 0) + 1
tn = {n["id"] for n in an if n["type"] == "ThreatCandidate"}
linked = {e["source"] for e in ae if e["relation"] in ("MITIGATED_BY", "VIOLATES") and e["source"] in tn} | \
         {e["target"] for e in ae if e["relation"] in ("MITIGATED_BY", "VIOLATES") and e["target"] in tn}
ctl = [n for n in an if n["type"] == "Control"]
LOC = re.compile(r"[\w./\-]+\.\w+:\d+")
ctl_noline = [n["id"] for n in ctl if n["certainty"] == "extracted" and not LOC.search(n.get("provenance", ""))]
reached = {e for e in touch if e in byid}
svcs = sorted({n["attributes"].get("service") for n in pn if n["type"] == "Endpoint"})
svc_reached = sorted({byid[x]["attributes"].get("service") for x in reached if byid[x]["type"] == "Endpoint"})
types = {}
for n in an: types[n["type"]] = types.get(n["type"], 0) + 1
sev = {}
for t in p.get("threats", []): sev[t.get("severity")] = sev.get(t.get("severity"), 0) + 1
out = {"endpoints": len(eps), "non_probe_endpoints": len(nonprobe),
       "non_probe_assessed": sum(1 for r in nonprobe if r["assessed"]),
       "non_probe_with_requires": sum(1 for r in nonprobe if r["requires"]),
       "non_probe_in_a_threat": sum(1 for r in nonprobe if r["in_threat"]),
       "probes_assessed_or_listed": sum(1 for r in rows if r["probe"] and r["assessed"]), "probes": sum(1 for r in rows if r["probe"]),
       "unassessed": un, "services_with_endpoints": svcs, "services_reached": svc_reached,
       "added_types": types, "threats_by_severity": sev, "threats_unlinked": sorted(tn - linked),
       "controls": len(ctl), "controls_extracted": sum(1 for n in ctl if n["certainty"] == "extracted"),
       "controls_extracted_without_line": ctl_noline, "control_gaps_total": len(G), "control_gaps_by_service": gap_by_svc,
       "questions": len(p.get("questions", []))}
print(json.dumps(out, indent=1))
