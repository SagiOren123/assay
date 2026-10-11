#!/usr/bin/env python3
"""Amendment 1 (2026-10-06): none vs "Write 80% of the way to ASD-STE100." vs the skill, measured against
ASD-STE100 Issue 9 (sources/ASD-STE100_ISSUE9.txt, from bin/totext). Design: issue9-protocol.md.
Reuses run.py's writer call and graders unchanged; adds a dictionary check, an Issue 9 rule judge and a 3-way rank.
Usage: python3 -I issue9.py UPSTREAM_SKILL_DIR   (upstream asd-ste100-skill checked out at 7d4a135)"""
import json, os, random, re, subprocess, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
import run

run.UP = os.path.abspath(sys.argv[1])
OUT = f"{S}/out-issue9"
ARMS = ["none", "ste80x", "skill"]
run.SYSTEMS["ste80x"] = lambda: "Write 80% of the way to ASD-STE100."
run.path = lambda arm, iid: f"{OUT}/{iid}.{arm}.md"
os.makedirs(OUT, exist_ok=True)
MODELS = set()


def claude(prompt, model, system=None, schema=None):  # run.claude, plus the resolved model ids
    cmd = ["claude", "-p", prompt, "--model", model, "--tools", "", "--setting-sources", "", "--strict-mcp-config",
           "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]
    if system: cmd += ["--append-system-prompt", system]
    if schema: cmd += ["--json-schema", json.dumps(schema)]
    p = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, cwd=S,
                       env=dict(os.environ, CLAUDE_CONFIG_DIR=run.CFG))
    out = json.loads(p.stdout)
    if out.get("is_error"): raise RuntimeError(out.get("result"))
    MODELS.update(out.get("modelUsage", {}))
    res = (out.get("structured_output") or json.loads(out["result"])) if schema else out["result"].strip()
    return res, out.get("total_cost_usd", 0), out.get("usage", {}).get("input_tokens", 0) + \
        out.get("usage", {}).get("cache_creation_input_tokens", 0) + out.get("usage", {}).get("cache_read_input_tokens", 0)


run.claude = claude
SPEC = open(f"{S}/sources/ASD-STE100_ISSUE9.txt").read().splitlines()


def rules_text():
    """Part 1's nine 'Summary of the rules' blocks, each up to its page footer."""
    blocks, i = [], 0
    while i < len(SPEC):
        if "Summary of the rules" in SPEC[i]:
            j = i
            while j < len(SPEC) and not re.match(r"\s*(Issue 9|Page 1-)", SPEC[j]): j += 1
            blocks.append("\n".join(SPEC[i - 1:j]).strip())
            i = j
        i += 1
    assert len(blocks) == 9, len(blocks)
    return "\n\n".join(blocks)


def dictionary():
    """Single-word headwords of Part 2: UPPERCASE = approved, lowercase = not approved.
    The part of speech is on the same line ("AID (n)") or, for long words, wrapped to the next ("APPROXIMATELY" / "(adv)")."""
    start = next(i for i, l in enumerate(SPEC) if l.strip() == "Guide to the dictionary")
    pos = r"\((?:n|v|adj|adv|prep|conj|pron|art)\b[^)]*\)"
    same, word, wrapped = (re.compile(r"^([A-Za-z][A-Za-z'-]*) " + pos),
                           re.compile(r"^([A-Za-z][A-Za-z'-]*)(?:\s{2,}|,?$)"), re.compile("^" + pos))
    app, notapp = set(), set()
    for i in range(start, len(SPEC) - 1):
        m = same.match(SPEC[i]) or (wrapped.match(SPEC[i + 1]) and word.match(SPEC[i]))
        if m: (app if m[1].isupper() else notapp).add(m[1].lower())
    return app, notapp - app


RULES, (APP, NOTAPP) = rules_text(), dictionary()
CODE = re.compile(r"```.*?```|~~~.*?~~~|`[^`]*`", re.S)


def dict_hits(text):
    hits = []
    for w in re.findall(r"[A-Za-z][A-Za-z'-]*", CODE.sub(" ", text)):
        t = w.lower()
        if t in APP: continue
        if t in NOTAPP or any(t.endswith(s) and t[:-len(s)] in NOTAPP and t[:-len(s)] not in APP
                              for s in ("s", "es", "ed", "d", "ing")):
            hits.append(t)
    return hits


VIOL = {"type": "object", "properties": {"violations": {"type": "array", "items": {"type": "object", "properties": {
    "rule": {"type": "string"}, "quote": {"type": "string"}}, "required": ["rule", "quote"]}}}, "required": ["violations"]}


def judge(arm, d):
    g = claude(f"""Below are the writing rules of ASD-STE100 Simplified Technical English, Issue 9 (Part 1, rule summaries),
then a {d['kind']}. List every violation in the text of these rules: Sections 2 to 9, and Rules 1.2, 1.3, 1.4, 1.7, 1.13.
Do not judge whether a word is in the STE dictionary (Rule 1.1/1.6); that is checked elsewhere.
This is software text: names of files, commands, tools, models and software concepts are technical nouns or technical verbs.
Apply Section 5 only to instructions to the reader and Section 6 to descriptive text. Count words as Section 8 says.
One entry per violation: the rule number and a short exact quote. Return only JSON.

RULES:
{RULES}

TEXT:
<<<
{open(run.path(arm, d['id'])).read()}
>>>""", "opus", schema=VIOL)[0]["violations"]
    return {"arm": arm, "id": d["id"], "violations": g}


RANK = {"type": "object", "properties": {"ranking": {"type": "array", "items": {"type": "string", "enum": list("ABC")}},
                                         "reason": {"type": "string"}}, "required": ["ranking", "reason"]}


def rank(d):
    order = ARMS[:]; random.Random(d["id"]).shuffle(order)
    blocks = "\n\n".join(f"=== {L} ===\n{open(run.path(a, d['id'])).read()}" for L, a in zip("ABC", order))
    g = claude(f"""Three versions of the same {d['kind']} follow. The request was: "{d['task']}"
Rank them best to worst for its intended reader: how fast and unambiguously the reader understands what it says.
A version that drops or changes a fact, or changes how certain a claim is, loses to one that keeps it.

{blocks}

Return ranking as all three letters, best first, and a one-sentence reason. Return only JSON.""", "opus", schema=RANK)[0]
    lab = dict(zip("ABC", order))
    return {"id": d["id"], "ranking": [lab[x] for x in g["ranking"]], "reason": g["reason"]}


def report():
    """Recompute dictionary hits (deterministic), save, print per-item rows, arm totals and the protocol's decision rule."""
    data = json.load(open(f"{S}/grades-issue9.json"))
    grades, metas, ranks = data["grades"], data["writes"], data["ranks"]
    for g in grades:
        h = dict_hits(open(run.path(g["arm"], g["id"])).read())
        g.update(dict_hits=len(h), dict_words=dict(Counter(h).most_common()))
    json.dump(data, open(f"{S}/grades-issue9.json", "w"), indent=1)
    print(f"dictionary: {len(APP)} approved, {len(NOTAPP)} not approved (single words); models: {data['models']}")
    print(f"{'item':12}{'arm':8}{'kept':>7}{'dist':>5}{'reader':>8}{'lint':>6}{'dict':>6}{'i9':>5}{'words':>7}{'cost':>7}")
    m = {(x["arm"], x["id"]): x for x in metas}
    for g in grades:
        print(f"{g['id']:12}{g['arm']:8}{g['kept']:>4}/{g['n_facts']:<2}{g['distorted']:>5}{g['score']:>8.2f}"
              f"{g['lint_hard']:>6}{g['dict_hits']:>6}{g['i9']:>5}{g['words']:>7}{m[(g['arm'], g['id'])]['cost']:>7.3f}")
    for r in ranks: print(r["id"], " > ".join(r["ranking"]), "|", r["reason"])
    by = {(g["arm"], g["id"]): g for g in grades}
    print(f"\n{'arm':8}{'kept':>7}{'dist':>5}{'reader':>8}{'rank':>6}{'firsts':>7}{'lint/it':>8}{'dict/100w':>10}"
          f"{'i9/100w':>8}{'words':>7}{'in_tok':>8}{'cost/it':>8}")
    for a in ARMS:
        gs = [g for g in grades if g["arm"] == a]; ws = [x for x in metas if x["arm"] == a]; w = sum(g["words"] for g in gs)
        print(f"{a:8}{sum(g['kept'] for g in gs):>4}/{sum(g['n_facts'] for g in gs):<3}{sum(g['distorted'] for g in gs):>4}"
              f"{sum(g['score'] for g in gs) / len(gs):>8.2f}{sum(r['ranking'].index(a) + 1 for r in ranks) / len(ranks):>6.2f}"
              f"{sum(r['ranking'][0] == a for r in ranks):>7}{sum(g['lint_hard'] for g in gs) / len(gs):>8.1f}"
              f"{100 * sum(g['dict_hits'] for g in gs) / w:>10.1f}{100 * sum(g['i9'] for g in gs) / w:>8.1f}"
              f"{w / len(gs):>7.0f}{sum(x['input_tokens'] for x in ws) / len(ws) / 1000:>7.1f}k"
              f"{sum(x['cost'] for x in ws) / len(ws):>8.3f}")
    rate = lambda g: (g["dict_hits"] + g["i9"]) / g["words"]
    wins = sum(rate(by[("skill", d["id"])]) < rate(by[("ste80x", d["id"])]) for d in run.items)
    print(f"\ndecision rule: skill has fewer Issue 9 violations per word than ste80x on {wins}/8 items (needs >= 6)")


if __name__ == "__main__":
    if sys.argv[2:] != ["--report"]:
        print(f"rules blocks ok; dictionary: {len(APP)} approved, {len(NOTAPP)} not approved (single words)")
        jobs = [(a, d) for d in run.items for a in ARMS]
        with ThreadPoolExecutor(8) as ex:
            metas = list(ex.map(lambda j: run.write(*j), jobs))
            grades = list(ex.map(lambda j: run.grade(*j), jobs))
            judged = list(ex.map(lambda j: judge(*j), jobs))
            ranks = list(ex.map(rank, run.items))
        for g, j in zip(grades, judged): g.update(i9=len(j["violations"]), i9_list=j["violations"])
        json.dump({"models": sorted(MODELS), "writes": metas, "grades": grades, "ranks": ranks},
                  open(f"{S}/grades-issue9.json", "w"), indent=1)
    report()
