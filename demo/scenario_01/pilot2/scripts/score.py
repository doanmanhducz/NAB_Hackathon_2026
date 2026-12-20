"""Aggregate pilot metrics. Usage: python3 -I score.py PILOT_DIR KEY.json"""
import json, os, sys, statistics as st, itertools, csv
P = sys.argv[1]; key = json.load(open(sys.argv[2]))
man = json.load(open(os.path.join(P, "manifest.json"))); chk = json.load(open(os.path.join(P, "checks.json")))
orc = json.load(open(os.path.join(P, "oracle-frozen", "oracle.json")))
must = {t: [o["id"] for o in orc["threats"] if o["must_have"] and t in o["applies_to"]] for t in ("T1","T3")}
unans = [q["id"] for q in orc["questions"] if not q["answerable_from_inputs"]]
grades = {}
for t in ("T1","T3"): grades.update(json.load(open(os.path.join(P, f"grade-{t}.txt"))))
rows = []
for aid, g in grades.items():
    rid = key[aid]; m = man[rid]; c = chk[rid]; t = m["task"]
    th = g.get("threats", {}); val = {"found": 1, "partial": 0.5}
    recall = sum(val.get(th.get(i, "missed"), 0) for i in must[t]) / len(must[t])
    matched = sum(1 for v in th.values() if v in ("found", "partial"))
    ex = g.get("extra_items", {}); ev, ei = ex.get("valid", 0), ex.get("invalid", 0)
    prec = (matched + ev) / (matched + ev + ei) if (matched + ev + ei) else None
    q = g.get("questions", {})
    rows.append({"aid": aid, "rid": rid, "arm": m["arm"], "task": t,
        "must_recall": round(recall, 3), "must_found": sum(1 for i in must[t] if th.get(i) == "found"), "must_n": len(must[t]),
        "precision": round(prec, 3) if prec is not None else None, "extra_valid": ev, "extra_invalid": ei,
        "rule_conflicts": g.get("rule_conflicts", 0),
        "false_certainty": sum(1 for v in q.values() if v == "false_certainty"),
        "justified_unknown": sum(1 for i in unans if q.get(i) == "justified_unknown"), "unans_n": len(unans),
        "routes_flagged": sum(1 for v in g.get("routes_controls_flagged", {}).values() if v),
        "t2_flagged": g.get("t2_mismatch_flagged"),
        "t3_hits": sum(1 for v in (g.get("t3_changes") or {}).values() if v) if t == "T3" else None,
        "t3_n": len(orc["t3_expected_changes"]) if t == "T3" else None,
        "found_set": sorted(i for i, v in th.items() if v in ("found", "partial")),
        "citations_valid": c["citations_valid"], "citations": c["citations"], "cost_usd": round(c["cost_usd"], 4),
        "duration_s": c["duration_s"], "turns": c["turns"], "out_tok": c["out_tok"], "words": c["answer_words"], "notes": g.get("notes", "")})
rows.sort(key=lambda r: (r["task"], r["arm"], r["rid"]))
with open(os.path.join(P, "per-run.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=[k for k in rows[0] if k != "found_set"] + ["found_set"]); w.writeheader()
    for r in rows: w.writerow({**r, "found_set": " ".join(r["found_set"])})
def agg(vals):
    vals = [v for v in vals if v is not None]
    if not vals: return "n/a"
    if all(isinstance(v, bool) for v in vals): return f"{sum(vals)}/{len(vals)}"
    md = st.median(vals); f = (lambda x: f"{x:.2f}") if any(isinstance(v, float) for v in vals) else str
    return f"{f(md)} [{f(min(vals))}–{f(max(vals))}]"
def jacc(sets):
    pr = [len(a & b) / len(a | b) if (a | b) else 1.0 for a, b in itertools.combinations(sets, 2)]
    return round(sum(pr) / len(pr), 2)
summary = {}
for t in ("T1","T3"):
    for a in "ADC":
        rs = [r for r in rows if r["task"] == t and r["arm"] == a]
        summary[f"{t}-{a}"] = {k: agg([r[k] for r in rs]) for k in ("must_recall","precision","rule_conflicts","false_certainty","justified_unknown","routes_flagged","t2_flagged","t3_hits","cost_usd","duration_s","turns","words")}
        summary[f"{t}-{a}"]["stability_jaccard"] = jacc([set(r["found_set"]) for r in rs])
        summary[f"{t}-{a}"]["n"] = len(rs)
pooled = {}
for a in "ADC":
    rs = [r for r in rows if r["arm"] == a]
    pooled[a] = {"median_must_recall": st.median(r["must_recall"] for r in rs), "median_rule_conflicts": st.median(r["rule_conflicts"] for r in rs),
                 "total_rule_conflicts": sum(r["rule_conflicts"] for r in rs), "median_justified_unknown": st.median(r["justified_unknown"] for r in rs),
                 "median_false_certainty": st.median(r["false_certainty"] for r in rs),
                 "total_cost_usd": round(sum(r["cost_usd"] for r in rows if r["arm"] == a), 2), "mean_cost_per_run": round(st.mean(r["cost_usd"] for r in rows if r["arm"] == a), 3)}
A_, D_, C_ = pooled["A"], pooled["D"], pooled["C"]
dec = {"domain_pack_helps": D_["median_must_recall"] >= A_["median_must_recall"] and D_["median_rule_conflicts"] <= A_["median_rule_conflicts"] and (D_["median_must_recall"] > A_["median_must_recall"] or D_["median_rule_conflicts"] < A_["median_rule_conflicts"]),
       "skill_contract_map_add_value_vs_D": C_["median_must_recall"] >= D_["median_must_recall"] and C_["median_rule_conflicts"] <= D_["median_rule_conflicts"]}
json.dump({"summary": summary, "pooled": pooled, "decision": dec, "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 2)}, open(os.path.join(P, "summary.json"), "w"), indent=1)
print(json.dumps({"pooled": pooled, "decision": dec}, indent=1))
for k, v in summary.items(): print(k, v)
