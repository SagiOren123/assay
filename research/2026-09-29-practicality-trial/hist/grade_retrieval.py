#!/usr/bin/env python3
"""Retrieval hit-rate for §20. Writes retrieval-grades.jsonl + prints summary."""
import json, os, re, subprocess
C = os.path.dirname(os.path.abspath(__file__))
B = os.path.expanduser("~/gitClones/bench-corpus/trial-0929")
CTX = f"{B}/bin/ctx"
ROOT = os.environ.get("CTX_DATA_ROOT", f"{B}/hist-ctx-data")
qs = [json.loads(l) for l in open(f"{C}/questions.jsonl") if l.strip()]

def rg_search(query: str) -> str:
    words = [w.strip("?,.") for w in query.lower().split() if len(w.strip("?,.")) > 3]
    pat = "|".join(re.escape(w) for w in words[:4])
    r = subprocess.run(
        ["rg", "-i", "-n", "--no-heading", f"({pat})", f"{C}/synth/claude-style"],
        capture_output=True, text=True,
    )
    return r.stdout

def ctx_search(query: str) -> str:
    cmd = [CTX, "--data-root", ROOT, "search", query, "--limit", "5",
           "--provider-key", "trial-agent", "--source-id", "trial-synth", "--format", "json"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    out = r.stdout
    if not out.strip():
        r = subprocess.run([CTX, "--data-root", ROOT, "search", query, "--limit", "5", "--format", "json"],
                           capture_output=True, text=True, timeout=90)
        out = r.stdout
    return out

rows = []
for q in qs:
    rg_out = rg_search(q["question"])
    ctx_out = ctx_search(q["question"])
    needle = q["needle"].lower()
    rows.append({
        "id": q["id"],
        "rg_hit": needle in rg_out.lower(),
        "ctx_hit": needle in ctx_out.lower(),
        "rg_chars": len(rg_out),
        "ctx_chars": len(ctx_out),
    })

with open(f"{C}/retrieval-grades.jsonl", "w") as o:
    for r in rows:
        o.write(json.dumps(r) + "\n")

print("| id | rg hit | ctx hit |")
print("|---|:---:|:---:|")
for r in rows:
    print(f"| {r['id']} | {r['rg_hit']} | {r['ctx_hit']} |")
print(f"\nrg {sum(r['rg_hit'] for r in rows)}/{len(rows)}  ctx {sum(r['ctx_hit'] for r in rows)}/{len(rows)}")
