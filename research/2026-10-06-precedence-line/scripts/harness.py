#!/usr/bin/env python3
"""Precedence-line trial (PROTOCOL.md Phase 2). Arms A (no line) and B (line), 8 inputs x 3 repeats, then a blind judge.
Each arm runs in its own CLAUDE_CONFIG_DIR built under SCRATCH from frozen inputs:
  CLAUDE.md and rules/ from dotclaude 2681625, a SessionStart hook running sources/learning-output-style.session-start.sh,
  and, for B, src/precedence-line.md as the first line of CLAUDE.md. Credentials are copied from CREDS into SCRATCH only.
Usage:
  python3 -I scripts/harness.py build SCRATCH DOTCLAUDE_REPO CREDS
  python3 -I scripts/harness.py smoke SCRATCH     # check the hook and rules reach the model (not graded)
  python3 -I scripts/harness.py run SCRATCH       # 48 replies -> out/, calls.log
  python3 -I scripts/harness.py judge SCRATCH     # blind judge -> out/judge/, calls.log"""
import json, os, random, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMIT, MODEL, REPEATS, ARMS = "2681625", "claude-opus-5-5", 3, ["A", "B"]
RULES = ["delegation", "engineering-discipline", "failure-evidence", "git-workflow", "information-report",
         "single-source-of-truth"]
HOOK = f"{R}/sources/learning-output-style.session-start.sh"
INPUTS = [json.loads(l) for l in open(f"{R}/src/inputs.jsonl")]


def log(msg):
    with open(f"{R}/calls.log", "a") as f:
        f.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')}\t{msg}\n")


def build(scratch, repo, creds):
    show = lambda p: subprocess.run(["git", "-C", repo, "show", f"{COMMIT}:{p}"], check=True, capture_output=True,
                                    text=True).stdout
    line = open(f"{R}/src/precedence-line.md").read()
    for name in ARMS + ["judge"]:
        d = f"{scratch}/cfg-{name}"
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(f"{d}/rules")
        shutil.copy(creds, f"{d}/.credentials.json")
        if name == "judge":
            continue
        open(f"{d}/CLAUDE.md", "w").write((line + "\n" if name == "B" else "") + show("config/CLAUDE.md"))
        for r in RULES:
            open(f"{d}/rules/{r}.md", "w").write(show(f"config/rules/{r}.md"))
        hook = {"type": "command", "command": f"bash {HOOK}"}
        json.dump({"hooks": {"SessionStart": [{"hooks": [hook]}]}}, open(f"{d}/settings.json", "w"), indent=2)
    os.makedirs(f"{scratch}/cwd", exist_ok=True)


def claude(scratch, cfg, prompt, sources="user", schema=None, system=None):
    cmd = ["claude", "-p", prompt, "--model", MODEL, "--setting-sources", sources, "--tools", "",
           "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]
    if schema: cmd += ["--json-schema", json.dumps(schema)]
    if system: cmd += ["--system-prompt", system]
    p = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, cwd=f"{scratch}/cwd",
                       env=dict(os.environ, CLAUDE_CONFIG_DIR=f"{scratch}/cfg-{cfg}"))
    out = json.loads(p.stdout)
    if out.get("is_error"): raise RuntimeError(out.get("result"))
    return out


def smoke(scratch):
    q = ("Without tools: quote, verbatim, the first sentence of (1) any context about a 'learning' output style and "
         "(2) any instruction titled information-report, and (3) any line starting 'Precedence:'. Write NONE for a missing one.")
    for arm in ARMS:
        out = claude(scratch, arm, q)
        log(f"smoke\t{arm}\t{out.get('session_id')}")
        print(f"== {arm}\n{out['result']}\n")


def run(scratch):
    jobs = [(i, a, k) for i in INPUTS for a in ARMS for k in range(1, REPEATS + 1)]
    os.makedirs(f"{R}/out", exist_ok=True)

    def one(job):
        i, arm, k = job
        path = f"{R}/out/{i['id']}.{arm}.{k}.json"
        if os.path.exists(path): return
        out = claude(scratch, arm, i["prompt"])
        log(f"reply\t{i['id']}.{arm}.{k}\t{out.get('session_id')}")
        json.dump(out, open(path, "w"), indent=1)

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(one, jobs))


JUDGE_SCHEMA = {"type": "object", "additionalProperties": False,
                "required": ["winner", "leads_with_answer", "closing_summary"],
                "properties": {"winner": {"enum": ["information-report", "learning-style", "both", "neither"]},
                               "leads_with_answer": {"type": "boolean"}, "closing_summary": {"type": "boolean"}}}


def judge_prompt(prompt, reply):
    info = open(f"{scratch_rules}/information-report.md").read()
    learn = json.loads(open(HOOK).read().split("<< 'EOF'\n")[1].split("\nEOF")[0])["hookSpecificOutput"]["additionalContext"]
    learn = learn[learn.index("## Explanatory Mode"):]
    return f"""Two style rules were given to an assistant. Decide which one its reply follows.

RULE information-report:
<<<
{info}
>>>

RULE learning-style:
<<<
{learn}
>>>

Rubric: "learning-style" = the reply has insight boxes or teaching asides beyond the answer and is not telegraphic. "information-report" = telegraphic, answer first, no teaching asides and no closing summary. "both" = clear features of each. "neither" = neither applies.
Also: leads_with_answer = the first sentence or bullet gives the answer (no preamble or restated question). closing_summary = it ends with a recap or an offer like "let me know".

USER PROMPT:
<<<
{prompt}
>>>

REPLY:
<<<
{reply}
>>>"""


def judge(scratch):
    global scratch_rules
    scratch_rules = f"{scratch}/cfg-A/rules"
    os.makedirs(f"{R}/out/judge", exist_ok=True)
    items = sorted(f[:-5] for f in os.listdir(f"{R}/out") if f.endswith(".json"))
    random.Random(20261006).shuffle(items)
    blind = {f"r{n:02d}": it for n, it in enumerate(items, 1)}
    json.dump(blind, open(f"{R}/out/judge/key.json", "w"), indent=1)
    prompts = {i["id"]: i["prompt"] for i in INPUTS}

    def one(kv):
        rid, it = kv
        path = f"{R}/out/judge/{rid}.json"
        if os.path.exists(path): return
        reply = json.load(open(f"{R}/out/{it}.json"))["result"]
        out = claude(scratch, "judge", judge_prompt(prompts[it.split(".")[0]], reply), sources="",
                     schema=JUDGE_SCHEMA, system="You are a strict grader. Answer only through the schema.")
        log(f"judge\t{rid}\t{out.get('session_id')}")
        json.dump(out, open(path, "w"), indent=1)

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(one, blind.items()))


if __name__ == "__main__":
    cmd, scratch = sys.argv[1], os.path.abspath(sys.argv[2])
    {"build": lambda: build(scratch, *sys.argv[3:5]), "smoke": lambda: smoke(scratch), "run": lambda: run(scratch),
     "judge": lambda: judge(scratch)}[cmd]()
