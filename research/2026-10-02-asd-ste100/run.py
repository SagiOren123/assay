#!/usr/bin/env python3
"""ASD-STE100 trial 10-02: none vs one-line prompts (tweet) vs the asd-ste100 skill (repo).
Adapted from 2026-09-30-trial/slop/run.py: same isolated claude -p, sonnet writes, opus judges, cached outputs.
Per output: opus fact check, a sonnet reader answering fixed questions from the text alone (opus grades vs gold),
ste-lint counts, and a blind shuffled opus ranking of all four arms per item."""
import json, os, random, subprocess
from concurrent.futures import ThreadPoolExecutor

S = os.path.dirname(os.path.abspath(__file__))
CFG = os.path.join(S, "../2026-09-29-practicality-trial/cfg")
UP = os.path.join(S, "../../repos/asd-ste100-skill")
ARMS = ["none", "ste100", "ste80", "skill"]
items = [json.loads(l) for l in open(f"{S}/drafts.jsonl")]
os.makedirs(f"{S}/out", exist_ok=True)


def claude(prompt, model, system=None, schema=None):
    cmd = ["claude", "-p", prompt, "--model", model, "--tools", "", "--setting-sources", "", "--strict-mcp-config",
           "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]
    if system: cmd += ["--append-system-prompt", system]
    if schema: cmd += ["--json-schema", json.dumps(schema)]
    p = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, cwd=S,
                       env=dict(os.environ, CLAUDE_CONFIG_DIR=CFG))
    out = json.loads(p.stdout)
    if out.get("is_error"): raise RuntimeError(out.get("result"))
    res = (out.get("structured_output") or json.loads(out["result"])) if schema else out["result"].strip()
    return res, out.get("total_cost_usd", 0), out.get("usage", {}).get("input_tokens", 0) + \
        out.get("usage", {}).get("cache_creation_input_tokens", 0) + out.get("usage", {}).get("cache_read_input_tokens", 0)


def path(arm, iid): return f"{S}/out/{iid}.{arm}.md"


SYSTEMS = {
    "none": lambda: None,
    "ste100": lambda: "Write in ASD-STE100.",
    "ste80": lambda: "Write about 80% of the way to ASD-STE100.",
    "skill": lambda: "Apply the skill below to your answer.\n\n" + open(f"{UP}/SKILL.md").read()
                     + "\n\n# references/writing-rules.md\n\n" + open(f"{UP}/references/writing-rules.md").read(),
}


def write(arm, d):
    o = path(arm, d["id"])
    if os.path.exists(o): return json.load(open(o + ".meta"))
    text, cost, tok = claude(f"{d['task']} Keep every fact. Return only the text.\n\n---\n"
                             + open(f"{S}/src/{d['src']}").read(), "sonnet", system=SYSTEMS[arm]())
    open(o, "w").write(text)
    meta = {"arm": arm, "id": d["id"], "cost": cost, "input_tokens": tok}
    json.dump(meta, open(o + ".meta", "w"))
    return meta


FACT = {"type": "object", "properties": {
    "facts": {"type": "array", "items": {"type": "object", "properties": {
        "fact": {"type": "string"}, "status": {"type": "string", "enum": ["kept", "distorted", "missing"]}},
        "required": ["fact", "status"]}},
    "added_claims": {"type": "array", "items": {"type": "string"}}}, "required": ["facts", "added_claims"]}


def fact_check(arm, d):
    facts = "\n".join(f"{i+1}. {f}" for i, f in enumerate(d["facts"]))
    g = claude(f"""Check this {d['kind']} against its source facts.

SOURCE FACTS:
{facts}

TEXT:
<<<
{open(path(arm, d['id'])).read()}
>>>

For each source fact: kept (stated accurately), distorted (changed meaning, number, or certainty: a hedge or "within noise"
turned into a firm claim, or a condition dropped), or missing.
added_claims: factual claims in the text that the source facts do not support (not restatements). Return only JSON.""",
               "opus", schema=FACT)[0]
    return {"kept": sum(f["status"] == "kept" for f in g["facts"]),
            "distorted": sum(f["status"] == "distorted" for f in g["facts"]), "n_facts": len(d["facts"]),
            "added": len(g["added_claims"]), **g}


ANS = {"type": "object", "properties": {"answers": {"type": "array", "items": {"type": "string"}}}, "required": ["answers"]}
GRADE = {"type": "object", "properties": {"correct": {"type": "array", "items": {"type": "boolean"}}}, "required": ["correct"]}


def reader(arm, d):
    qs = "\n".join(f"{i+1}. {q['q']}" for i, q in enumerate(d["questions"]))
    a = claude(f"""Answer each question using only the text below. If the text does not say, answer "not stated".

TEXT:
<<<
{open(path(arm, d['id'])).read()}
>>>

QUESTIONS:
{qs}

Return one short answer per question, in order. Return only JSON.""", "sonnet", schema=ANS)[0]["answers"]
    pairs = "\n".join(f"{i+1}. Q: {q['q']}\n   GOLD: {q['gold']}\n   ANSWER: {x}"
                      for i, (q, x) in enumerate(zip(d["questions"], a)))
    g = claude(f"""For each item, is ANSWER correct per GOLD (same meaning; extra correct detail is fine)?

{pairs}

Return one boolean per item, in order. Return only JSON.""", "opus", schema=GRADE)[0]["correct"]
    return {"answers": a, "correct": g, "score": sum(g) / len(d["questions"])}


def lint(arm, d):
    p = subprocess.run(["python3", f"{UP}/scripts/ste-lint.py", "--json", path(arm, d["id"])], capture_output=True, text=True)
    j = json.loads(p.stdout)
    return {"lint_hard": j["hard_count"], "lint_all": j["count"], "words": j["words"]}


def grade(arm, d):
    return {"arm": arm, "id": d["id"], "set": d["set"], **fact_check(arm, d), **reader(arm, d), **lint(arm, d)}


RANK = {"type": "object", "properties": {"ranking": {"type": "array", "items": {"type": "string", "enum": list("ABCD")}},
                                         "reason": {"type": "string"}}, "required": ["ranking", "reason"]}


def rank(d):
    order = ARMS[:]; random.Random(d["id"]).shuffle(order)
    blocks = "\n\n".join(f"=== {L} ===\n{open(path(a, d['id'])).read()}" for L, a in zip("ABCD", order))
    g = claude(f"""Four versions of the same {d['kind']} follow. The request was: "{d['task']}"
Rank them best to worst for its intended reader: how fast and unambiguously the reader understands what it says.
A version that drops or changes a fact, or changes how certain a claim is, loses to one that keeps it.

{blocks}

Return ranking as all four letters, best first, and a one-sentence reason. Return only JSON.""", "opus", schema=RANK)[0]
    lab = dict(zip("ABCD", order))
    return {"id": d["id"], "ranking": [lab[x] for x in g["ranking"]], "reason": g["reason"]}


if __name__ == "__main__":
    jobs = [(a, d) for d in items for a in ARMS]
    with ThreadPoolExecutor(8) as ex:
        metas = list(ex.map(lambda j: write(*j), jobs))
        grades = list(ex.map(lambda j: grade(*j), jobs))
        ranks = list(ex.map(rank, items))
    json.dump({"writes": metas, "grades": grades, "ranks": ranks}, open(f"{S}/grades.json", "w"), indent=1)
    m = {(x["arm"], x["id"]): x for x in metas}
    print(f"{'item':12}{'arm':8}{'kept':>7}{'dist':>5}{'add':>5}{'reader':>8}{'lint':>6}{'words':>7}{'in_tok':>8}{'cost':>7}")
    for g in grades:
        r = m[(g["arm"], g["id"])]
        print(f"{g['id']:12}{g['arm']:8}{g['kept']:>4}/{g['n_facts']:<2}{g['distorted']:>5}{g['added']:>5}{g['score']:>8.2f}"
              f"{g['lint_hard']:>6}{g['words']:>7}{r['input_tokens']:>8}{r['cost']:>7.3f}")
    for r in ranks: print(r["id"], " > ".join(r["ranking"]), "|", r["reason"])
