#!/usr/bin/env python3
"""Blind grading for the anti-slop arms. Fact check per text; shuffled A-D ranking per draft x rep."""
import json, os, random, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.abspath(__file__)); CFG = os.path.join(S, "..", "cfg")
ARMS = ["orig", "rule", "sharpening", "humanizer"]
drafts = [json.loads(l) for l in open(os.path.join(S, "drafts.jsonl"))]

def claude(prompt, schema):
    env = dict(os.environ, CLAUDE_CONFIG_DIR=CFG)
    r = subprocess.run(["claude", "-p", prompt, "--model", "opus", "--tools", "", "--setting-sources", "",
                        "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
                        "--output-format", "json", "--json-schema", json.dumps(schema)],
                       capture_output=True, text=True, env=env, stdin=subprocess.DEVNULL, cwd=S)
    out = json.loads(r.stdout)
    if out.get("is_error"): raise RuntimeError(out.get("result"))
    return out.get("structured_output") or json.loads(out["result"])

def text(arm, did, rep):
    p = f"{S}/out/orig/{did}.md" if arm == "orig" else f"{S}/out/{arm}/{did}.{rep}.md"
    return open(p).read().strip()

FACT_SCHEMA = {"type": "object", "properties": {
    "facts": {"type": "array", "items": {"type": "object", "properties": {
        "fact": {"type": "string"}, "status": {"type": "string", "enum": ["kept", "distorted", "missing"]}},
        "required": ["fact", "status"]}},
    "added_claims": {"type": "array", "items": {"type": "string"}},
    "ai_tells": {"type": "array", "items": {"type": "string"}}},
    "required": ["facts", "added_claims", "ai_tells"]}

def fact_check(arm, d, rep):
    facts = "\n".join(f"{i+1}. {f}" for i, f in enumerate(d["facts"]))
    g = claude(f"""Check this {d['kind']} against its source facts.

SOURCE FACTS:
{facts}

TEXT:
<<<
{text(arm, d['id'], rep)}
>>>

For each source fact: kept (stated accurately), distorted (changed meaning or number), or missing.
added_claims: factual claims in the text that the source facts do not support (not opinions, not restatements).
ai_tells: verbatim phrases that read as machine-written boilerplate (staged contrasts, one-line closers, inflated words, filler, decorative bold). Empty if none. Return only JSON.""", FACT_SCHEMA)
    return {"arm": arm, "id": d["id"], "rep": rep, **g}

RANK_SCHEMA = {"type": "object", "properties": {
    "ranking": {"type": "array", "items": {"type": "string", "enum": list("ABCD")}},
    "reason": {"type": "string"}}, "required": ["ranking", "reason"]}

def rank(d, rep):
    rnd = random.Random(f"{d['id']}-{rep}"); order = ARMS[:]; rnd.shuffle(order)
    blocks = "\n\n".join(f"=== {L} ===\n{text(a, d['id'], rep)}" for L, a in zip("ABCD", order))
    g = claude(f"""Four versions of the same {d['kind']} follow. Rank them best to worst for a busy engineer reading it:
how clearly and directly it says what the reader needs, and how much it reads like a careful human writer rather than a model.
A version that drops or changes a fact loses to one that keeps it.

{blocks}

Return ranking as all four letters, best first, and a one-sentence reason. Return only JSON.""", RANK_SCHEMA)
    lab = dict(zip("ABCD", order))
    return {"id": d["id"], "rep": rep, "ranking": [lab[x] for x in g["ranking"]], "reason": g["reason"]}

if __name__ == "__main__":
    jobs_f = [(a, d, r) for d in drafts for r in (0, 1) for a in ARMS if not (a == "orig" and r == 1)]
    with ThreadPoolExecutor(8) as ex:
        facts = list(ex.map(lambda j: fact_check(*j), jobs_f))
        ranks = list(ex.map(lambda j: rank(*j), [(d, r) for d in drafts for r in (0, 1)]))
    json.dump({"facts": facts, "ranks": ranks}, open(f"{S}/grades.json", "w"), indent=1)
    print("graded", len(facts), "texts,", len(ranks), "rankings")
