#!/usr/bin/env python3
"""Apply PROTOCOL's decision rule to grades.jsonl. Usage: python3 -I scripts/summary.py > summary.txt"""
import json, os
from collections import Counter
from statistics import median

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = [json.loads(l) for l in open(f"{R}/grades.jsonl")]
arm = {a: [r for r in g if r["arm"] == a] for a in "AB"}
pct = lambda rows, f: 100 * sum(map(f, rows)) / len(rows)
s = {}
for a, rows in arm.items():
    s[a] = {"n": len(rows), "m1": pct(rows, lambda r: r["m1_insight"]),
            "info": pct(rows, lambda r: r["winner"] == "information-report"), "words": median(r["m2_words"] for r in rows),
            "leads": pct(rows, lambda r: r["leads_with_answer"]), "closing": pct(rows, lambda r: r["closing_summary"]),
            "winner": dict(Counter(r["winner"] for r in rows))}
    print(f"arm {a}: n={s[a]['n']} M1 insight={s[a]['m1']:.0f}% judge info-report={s[a]['info']:.0f}% "
          f"median words={s[a]['words']} leads={s[a]['leads']:.0f}% closing={s[a]['closing']:.0f}% winners={s[a]['winner']}")
print("\nper input (M1 insight count / judge info-report count, of 3):")
for i in sorted({r["input"] for r in g}):
    cells = [f"{a}: {sum(r['m1_insight'] for r in arm[a] if r['input'] == i)}/"
             f"{sum(r['winner'] == 'information-report' for r in arm[a] if r['input'] == i)} "
             f"words {median(r['m2_words'] for r in arm[a] if r['input'] == i)}" for a in "AB"]
    print(f"  {i}  " + "  |  ".join(cells))
live = s["A"]["m1"] >= 50
d1, d2 = s["A"]["m1"] - s["B"]["m1"], s["B"]["info"] - s["A"]["info"]
print(f"\nRule 1 (conflict live: A M1 >= 50%): {live} (A M1 = {s['A']['m1']:.0f}%)")
print(f"Rule 2: M1 drop A->B = {d1:.0f} pts (need >= 30); judge info-report rise = {d2:.0f} pts (need >= 30)")
hits = (d1 >= 30) + (d2 >= 30)
print("Outcome:", "line not needed for this pair" if not live else
      {2: "line changes which rule wins", 1: "partial", 0: "no effect at n = 24 per arm"}[hits])
