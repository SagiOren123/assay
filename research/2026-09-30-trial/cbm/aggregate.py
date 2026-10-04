#!/usr/bin/env python3
"""Per-arm means from raw stream-json runs + grades.  usage: aggregate.py RAW_ROOT GRADES.jsonl
Adoption = share of runs that called the arm's own tool at all / as the first call."""
import glob, json, os, statistics as st, sys
from collections import defaultdict
ROOT, GR = sys.argv[1:3]
grades = {(g["arm"], g["qid"], g["rep"]): g["score"] for g in map(json.loads, open(GR))}
OWN = {"cbm": "mcp__cbm__", "codegraph": "codegraph", "grepai": "grepai", "ripwire": "ripwire", "socraticode": "socraticode"}

def calls(ev):
    for b in (ev.get("message") or {}).get("content") or []:
        if b.get("type") == "tool_use":
            i = b.get("input", {}); yield b["name"] + " " + str(i.get("command", ""))

rows = defaultdict(list)
for f in sorted(glob.glob(os.path.join(ROOT, "**", "[0-9].jsonl"), recursive=True)):
    rel = os.path.relpath(f, ROOT).split(os.sep); arm, qid, rep = "/".join(rel[:-2]), rel[-2], int(rel[-1][0])
    evs = [json.loads(l) for l in open(f) if l.startswith("{")]
    res = next((e for e in reversed(evs) if e.get("type") == "result"), None)
    if not res or res.get("is_error"): continue
    cs = [c for e in evs if e.get("type") == "assistant" for c in calls(e)]
    own = next((v for k, v in OWN.items() if k in arm), None)
    u = res["usage"]
    rows[arm].append({"score": grades.get((arm, qid, rep)), "cost": res["total_cost_usd"], "turns": res["num_turns"],
        "calls": len(cs), "in": u["input_tokens"] + u["cache_read_input_tokens"] + u["cache_creation_input_tokens"],
        "cread": u["cache_read_input_tokens"], "cwrite": u["cache_creation_input_tokens"], "out": u["output_tokens"],
        "wall": res["duration_ms"] / 1000,
        "used": own is not None and any(own in c.lower() for c in cs),
        "first": own is not None and bool(cs) and own in cs[0].lower()})

def m(xs): xs = [x for x in xs if x is not None]; return st.mean(xs) if xs else float("nan")
print("| arm | n | score | cost $ | input tok | cache-write tok | output tok | turns | tool calls | wall s | used own tool | own tool first |")
print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for arm, rs in sorted(rows.items()):
    k = lambda f: m([r[f] for r in rs])
    ad = f"{sum(r['used'] for r in rs)}/{len(rs)}" if any(x in arm for x in OWN) else "–"
    fi = f"{sum(r['first'] for r in rs)}/{len(rs)}" if any(x in arm for x in OWN) else "–"
    print(f"| {arm} | {len(rs)} | {k('score'):.3f} | {k('cost'):.4f} | {k('in'):,.0f} | {k('cwrite'):,.0f} | {k('out'):,.0f} | "
          f"{k('turns'):.1f} | {k('calls'):.1f} | {k('wall'):.0f} | {ad} | {fi} |")
