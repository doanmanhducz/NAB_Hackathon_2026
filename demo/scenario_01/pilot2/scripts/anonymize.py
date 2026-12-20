"""Anonymize final answers for blind grading. Prints the arm key to stdout; it is saved only after grading.
Usage: python3 -I anonymize.py PILOT_DIR MANIFEST.json"""
import json, os, re, sys, random, secrets
P, M = sys.argv[1], json.load(open(sys.argv[2]))   # manifest: {rid: {"arm":..,"task":..}}
rng = random.Random(secrets.randbits(64))
RED = [(re.compile(r"changed_files=\[\][^\n]*"), ""), (re.compile(r"\bATLAS\b", re.I), "[TOOL]"),
       (re.compile(r"\bboa:[\w:./{}\-]+"), "[ID]"), (re.compile(r"DRAFT ONLY|execution NOT_RUN|release NOT_ASSESSED"), ""),
       (re.compile(r"\bDEV-[ABC]\b"), "[ROLE]"),
       (re.compile(r"\.atlas/[\w./\-]*"), "[PATH]"), (re.compile(r"atlas-proposal/[\d.]+"), "[SCHEMA]"),
       (re.compile(r"\b[\w\-]+-p1\b"), "[PROPOSAL]"), (re.compile(r"\b(?:proposal|CURRENT\.json|OUTPUT-CONTRACT)\b", re.I), "[X]")]
key = {}
for task in ("T1", "T2", "T3"):
    rids = [r for r, v in M.items() if v["task"] == task]; rng.shuffle(rids)
    d = os.path.join(P, "graded", task); os.makedirs(d, exist_ok=True)
    for i, rid in enumerate(rids, 1):
        aid = f"{task}-R{i:02d}"; key[aid] = rid
        t = open(os.path.join(P, "answers", rid + ".md")).read()
        for rx, rep in RED: t = rx.sub(rep, t)
        open(os.path.join(d, aid + ".md"), "w").write(t)
print(json.dumps(key))
