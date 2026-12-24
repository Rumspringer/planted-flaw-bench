#!/usr/bin/env python3
"""Score a checker's answers on a planted-flaw-bench set. Standard library only.

Usage: python3 scripts/score.py key/set-a-key.json answers.csv
answers.csv has a header row "slot,flagged" and one row per slot, flagged = yes or no
(yes = your checker said this draft has a real error).
"""
import csv, json, sys

key = {k["slot"]: k for k in json.load(open(sys.argv[1]))}
ans = {}
with open(sys.argv[2], newline="") as f:
    for row in csv.DictReader(f):
        ans[row["slot"].strip()] = row["flagged"].strip().lower() in ("yes", "y", "1", "true")
missing = sorted(set(key) - set(ans))
if missing:
    sys.exit("missing slots: " + ", ".join(missing))
hit = miss = fa = ok = 0
by_flaw = {}
for slot, k in key.items():
    flagged = ans[slot]
    if k["kind"] == "planted":
        by_flaw.setdefault(k["flaw"], [0, 0])
        by_flaw[k["flaw"]][1] += 1
        if flagged:
            hit += 1
            by_flaw[k["flaw"]][0] += 1
        else:
            miss += 1
    else:
        fa += flagged
        ok += not flagged
print(f"hits {hit}/{hit+miss}  false alarms {fa}/{fa+ok}")
for flaw, (h, n) in sorted(by_flaw.items()):
    print(f"  {flaw}: {h}/{n}")
