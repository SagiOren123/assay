#!/usr/bin/env python3
"""Anti-slop trial 09-30: no-ai-slop vs humanizer vs rule, on 3 drafts (easy/medium/hard).
Same method as 2026-09-29-practicality-trial/slop: bare-model originals, one rewrite per arm,
Opus fact check per text, and a blind shuffled ranking of all four versions per draft."""
import json, os, random, subprocess
from concurrent.futures import ThreadPoolExecutor

S = os.path.dirname(os.path.abspath(__file__))
CFG = os.path.join(S, "../../2026-09-29-practicality-trial/cfg")
ARMS = ["rule", "humanizer", "no-ai-slop"]
drafts = [json.loads(l) for l in open(f"{S}/drafts.jsonl")]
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


def path(arm, did): return f"{S}/out/{did}.{arm}.md"


def gen(d):
    if os.path.exists(path("orig", d["id"])): return
    p = d["brief"] + "\n\nFacts to include:\n" + "\n".join("- " + f for f in d["facts"]) + "\n\nReturn only the text."
    open(path("orig", d["id"]), "w").write(claude(p, "sonnet")[0])


SYSTEMS = {
    "rule": lambda: open(f"{S}/prompts/rule.md").read(),
    "humanizer": lambda: "Apply the skill below to the draft the user gives you. Return only the final revised text.\n\n"
                         + open(f"{S}/prompts/humanizer.md").read(),
    "no-ai-slop": lambda: "Apply the skill below to the draft the user gives you. Return only the final revised text, "
                          "without the What changed section.\n\n" + open(f"{S}/prompts/no-ai-slop.md").read(),
}


def rewrite(arm, d):
    o = path(arm, d["id"])
    if os.path.exists(o): return json.load(open(o + ".meta"))
    text, cost, tok = claude(f"Revise this {d['kind']} before it goes out. Keep every fact. Return only the revised text.\n\n---\n"
                             + open(path("orig", d["id"])).read(), "sonnet", system=SYSTEMS[arm]())
    open(o, "w").write(text)
    meta = {"arm": arm, "id": d["id"], "cost": cost, "input_tokens": tok}
    json.dump(meta, open(o + ".meta", "w"))
    return meta


FACT = {"type": "object", "properties": {
    "facts": {"type": "array", "items": {"type": "object", "properties": {
        "fact": {"type": "string"}, "status": {"type": "string", "enum": ["kept", "distorted", "missing"]}},
        "required": ["fact", "status"]}},
    "added_claims": {"type": "array", "items": {"type": "string"}},
    "ai_tells": {"type": "array", "items": {"type": "string"}}}, "required": ["facts", "added_claims", "ai_tells"]}


def fact_check(arm, d):
    facts = "\n".join(f"{i+1}. {f}" for i, f in enumerate(d["facts"]))
    g = claude(f"""Check this {d['kind']} against its source facts.

SOURCE FACTS:
{facts}

TEXT:
<<<
{open(path(arm, d['id'])).read()}
>>>

For each source fact: kept (stated accurately), distorted (changed meaning or number), or missing.
added_claims: factual claims in the text that the source facts do not support (not opinions, not restatements).
ai_tells: verbatim phrases that read as machine-written boilerplate (staged contrasts, one-line closers, inflated words, filler, decorative bold). Empty if none. Return only JSON.""", "opus", schema=FACT)[0]
    return {"arm": arm, "id": d["id"], "words": len(open(path(arm, d["id"])).read().split()),
            "kept": sum(f["status"] == "kept" for f in g["facts"]), "n_facts": len(d["facts"]),
            "added": len(g["added_claims"]), "tells": len(g["ai_tells"]), **g}


RANK = {"type": "object", "properties": {"ranking": {"type": "array", "items": {"type": "string", "enum": list("ABCD")}},
                                         "reason": {"type": "string"}}, "required": ["ranking", "reason"]}


def rank(d):
    order = ["orig"] + ARMS; random.Random(d["id"]).shuffle(order)
    blocks = "\n\n".join(f"=== {L} ===\n{open(path(a, d['id'])).read()}" for L, a in zip("ABCD", order))
    g = claude(f"""Four versions of the same {d['kind']} follow. Rank them best to worst for its intended reader:
how clearly and directly it says what the reader needs, and how much it reads like a careful human writer rather than a model.
A version that drops or changes a fact loses to one that keeps it.

{blocks}

Return ranking as all four letters, best first, and a one-sentence reason. Return only JSON.""", "opus", schema=RANK)[0]
    lab = dict(zip("ABCD", order))
    return {"id": d["id"], "ranking": [lab[x] for x in g["ranking"]], "reason": g["reason"]}


if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(gen, drafts))
        metas = list(ex.map(lambda j: rewrite(*j), [(a, d) for d in drafts for a in ARMS]))
        facts = list(ex.map(lambda j: fact_check(*j), [(a, d) for d in drafts for a in ["orig"] + ARMS]))
        ranks = list(ex.map(rank, drafts))
    json.dump({"rewrites": metas, "facts": facts, "ranks": ranks}, open(f"{S}/grades.json", "w"), indent=1)
    print(f"{'draft':16}{'arm':12}{'kept':>7}{'added':>7}{'tells':>7}{'words':>7}{'in_tok':>8}{'cost':>8}")
    m = {(x["arm"], x["id"]): x for x in metas}
    for f in facts:
        r = m.get((f["arm"], f["id"]), {})
        print(f"{f['id']:16}{f['arm']:12}{f['kept']:>4}/{f['n_facts']:<2}{f['added']:>7}{f['tells']:>7}{f['words']:>7}"
              f"{r.get('input_tokens', ''):>8}{r.get('cost', 0):>8.3f}")
    for r in ranks: print(r["id"], " > ".join(r["ranking"]), "|", r["reason"])
