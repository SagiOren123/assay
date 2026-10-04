#!/usr/bin/env python3
"""Gold-fact grading for §1 and §3 runs, same rubric as the 09-03 judge (covered=1, partial=0.5).
usage: grade_facts.py QUESTIONS.jsonl RAW_ROOT OUT.jsonl
RAW_ROOT/<...>/<qid>/<rep>.jsonl; the path between RAW_ROOT and qid becomes the arm label (e.g. free/codegraph).
Resumable: runs already in OUT are skipped."""
import glob, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
T = os.path.dirname(os.path.abspath(__file__)); CFG = os.path.join(T, "cfg")
QF, ROOT, OUT = sys.argv[1:4]
qs = {q["id"]: q for q in map(json.loads, open(QF))}
SCHEMA = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "fact": {"type": "string"}, "status": {"type": "string", "enum": ["covered", "partial", "missing"]},
    "quote": {"type": "string"}}, "required": ["fact", "status", "quote"]}}}, "required": ["verdicts"]}

def answer(path):
    res = None
    for l in open(path):
        try: e = json.loads(l)
        except ValueError: continue
        if e.get("type") == "result": res = e
    return None if res is None or res.get("is_error") else res.get("result", "")

def grade(job):
    arm, qid, rep, path = job
    a = answer(path)
    if not a: return None
    q = qs[qid]; facts = "\n".join(f"{i+1}. {f}" for i, f in enumerate(q["gold_facts"]))
    prompt = f"""You are grading an answer about a codebase against a gold list of atomic facts.

QUESTION:
{q['question']}

GOLD FACTS (judge each independently):
{facts}

ANSWER TO GRADE:
{a}

For each gold fact decide: covered (the answer states it), partial (gestures at it but is vague or names the wrong object), or missing.
For every verdict include a VERBATIM quote from the answer justifying it (empty string if missing).
Do not reward fluent prose that lacks the specific named objects. Return only JSON."""
    r = subprocess.run(["claude", "-p", prompt, "--model", "sonnet", "--tools", "", "--setting-sources", "",
                        "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
                        "--output-format", "json", "--json-schema", json.dumps(SCHEMA)],
                       capture_output=True, text=True, env=dict(os.environ, CLAUDE_CONFIG_DIR=CFG),
                       stdin=subprocess.DEVNULL, cwd=T)
    try:
        out = json.loads(r.stdout)
        if out.get("is_error"): raise ValueError(out.get("result"))
        v = (out.get("structured_output") or json.loads(out["result"]))["verdicts"]
    except (ValueError, KeyError) as e:
        print(f"JUDGE_FAIL {arm}/{qid}/{rep}: {str(e)[:120]}", file=sys.stderr); return None
    c = sum(x["status"] == "covered" for x in v); p = sum(x["status"] == "partial" for x in v)
    n = len(q["gold_facts"])
    return {"arm": arm, "qid": qid, "rep": rep, "total": n, "covered": c, "partial": p,
            "score": round((c + 0.5 * p) / n, 3), "verdicts": v}

done = set()
if os.path.exists(OUT):
    done = {(g["arm"], g["qid"], g["rep"]) for g in map(json.loads, open(OUT))}
jobs = []
for f in sorted(glob.glob(os.path.join(ROOT, "**", "*.jsonl"), recursive=True)):
    if f.endswith(".meta.json") or f.endswith(".err"): continue
    rel = os.path.relpath(f, ROOT).split(os.sep)
    # Layout A: <arm>/<qid>/<rep>.jsonl  (code-intel / compression)
    # Layout B: <arm>/<qid>.jsonl         (deep research, single rep)
    stem = rel[-1][:-6]  # drop .jsonl
    if len(rel) >= 3 and stem.isdigit() and rel[-2] in qs:
        qid, rep, arm = rel[-2], int(stem), "/".join(rel[:-2])
    elif len(rel) >= 2 and stem in qs:
        qid, rep, arm = stem, 0, "/".join(rel[:-1])
    else:
        continue
    if (arm, qid, rep) not in done: jobs.append((arm, qid, rep, f))
print(f"{len(jobs)} to grade", file=sys.stderr)
with ThreadPoolExecutor(4) as ex, open(OUT, "a") as o:
    for g in ex.map(grade, jobs):
        if g: o.write(json.dumps(g) + "\n"); o.flush()
