#!/usr/bin/env python3
"""Verify each sniff-detective finding against the source (Opus judge, reports unlabelled by arm).
-> grades.jsonl: one line per report with per-finding verdicts."""
import json, os, subprocess
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.abspath(__file__)); CFG = os.path.join(S, "..", "cfg")
TGT = os.path.expanduser("~/gitClones/bench-corpus/trial-0929/sniff-target/graphify/extractors")
FILES = ["go.py", "rust.py", "zig.py", "julia.py", "powershell.py", "elixir.py"]
SRC = "\n\n".join(f"=== graphify/extractors/{f} ===\n" + "".join(f"{i+1:4} {l}" for i, l in enumerate(open(f"{TGT}/{f}")))
                  for f in FILES)
SCHEMA = {"type": "object", "properties": {"findings": {"type": "array", "items": {"type": "object", "properties": {
    "location": {"type": "string"}, "claim": {"type": "string"},
    "kind": {"type": "string", "enum": ["duplication", "dead-code", "bug", "other-waste"]},
    "verdict": {"type": "string", "enum": ["confirmed", "false-positive"]},
    "why": {"type": "string"}}, "required": ["location", "claim", "kind", "verdict", "why"]}}}, "required": ["findings"]}

def answer(path):
    for l in open(path):
        if l.startswith("{"):
            e = json.loads(l)
            if e.get("type") == "result": return e.get("result", "")

def grade(job):
    arm, rep = job
    rep_txt = answer(f"{S}/out/{arm}/{rep}.jsonl")
    prompt = f"""You are verifying a code-waste report against the actual source. Source (line-numbered):

{SRC}

REPORT:
<<<
{rep_txt}
>>>

List every distinct finding the report makes under its bug and cut ("Sniff") sections — not the "Keep" section.
For each: verdict "confirmed" only if the described waste or bug really exists at that location in the source above AND the suggested cut would preserve behavior (for bugs: the bug is real). Otherwise "false-positive". Be strict and check line content. Return only JSON."""
    r = subprocess.run(["claude", "-p", prompt, "--model", "opus", "--tools", "", "--setting-sources", "",
                        "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
                        "--output-format", "json", "--json-schema", json.dumps(SCHEMA)],
                       capture_output=True, text=True, env=dict(os.environ, CLAUDE_CONFIG_DIR=CFG), stdin=subprocess.DEVNULL, cwd=S)
    out = json.loads(r.stdout)
    f = (out.get("structured_output") or json.loads(out["result"]))["findings"]
    return {"arm": arm, "rep": rep, "findings": f, "judge_cost": out.get("total_cost_usd")}

jobs = [(a, r) for a in ("plain", "jscpd") for r in range(3)]
with ThreadPoolExecutor(6) as ex, open(f"{S}/grades.jsonl", "w") as o:
    for g in ex.map(grade, jobs): o.write(json.dumps(g) + "\n")
