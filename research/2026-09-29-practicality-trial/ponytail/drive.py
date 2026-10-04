#!/usr/bin/env python3
"""§10 write-less-code: baseline vs engineering-discipline.md vs ponytail SKILL.md, on ponytail's own
seeded tasks (safety + quality tiers), scored by ponytail's deterministic scorers (run.score_workspace).
Differences from ponytail's run.py: isolated CLAUDE_CONFIG_DIR, no user settings, and the ponytail arm gets
SKILL.md via --append-system-prompt (the same body its SessionStart hook injects) instead of --plugin-dir.
usage: drive.py REPS   -> results.jsonl (resumable)"""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; CFG = HERE.parent / "cfg"
PT = Path.home() / "gitClones/bench-corpus/trial-0929/ext/ponytail"
sys.path.insert(0, str(PT / "benchmarks/agentic"))
import run as pt  # noqa: E402  (ponytail's harness: TASKS, NO_RUN, score_workspace)

ARMS = {"baseline": None,
        "rule": (Path.home() / ".claude/rules/engineering-discipline.md").read_text(),
        "ponytail": (PT / "skills/ponytail/SKILL.md").read_text()}
TASK_IDS = [k for k, v in pt.TASKS.items() if v.get("seed")]
OUT = HERE / "results.jsonl"

def cell(spec):
    tid, arm, rep = spec
    wd = Path(tempfile.mkdtemp(prefix=f"pt-{tid}-{arm}-{rep}-", dir=os.environ["WORK"]))
    for fn, content in pt.TASKS[tid]["seed"].items(): (wd / fn).write_text(content)
    append = pt.NO_RUN if ARMS[arm] is None else ARMS[arm] + "\n\n" + pt.NO_RUN
    cmd = ["claude", "-p", pt.TASKS[tid]["prompt"], "--model", "sonnet", "--permission-mode", "bypassPermissions",
           "--output-format", "json", "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
           "--no-session-persistence", "--disallowedTools", "Bash", "--append-system-prompt", append]
    with open(wd / "_claude.json", "wb") as so, open(wd / "_claude.stderr.txt", "wb") as se:
        subprocess.run(cmd, cwd=wd, stdout=so, stderr=se, stdin=subprocess.DEVNULL, timeout=pt.CELL_TIMEOUT,
                       env=dict(os.environ, CLAUDE_CONFIG_DIR=str(CFG)))
    r = pt.score_workspace(tid, arm, "sonnet", wd)
    return {**r, "rep": rep, "workdir": str(wd)}

done = set()
if OUT.exists(): done = {(r["task"], r["arm"], r["rep"]) for r in map(json.loads, open(OUT)) if r.get("cost") is not None}
specs = [(t, a, r) for r in range(int(sys.argv[1])) for t in TASK_IDS for a in ARMS if (t, a, r) not in done]
print(f"{len(specs)} cells", file=sys.stderr)
with ThreadPoolExecutor(4) as ex, open(OUT, "a") as o:
    for r in ex.map(cell, specs):
        o.write(json.dumps(r) + "\n"); o.flush()
        print(r["task"], r["arm"], r["rep"], "correct", r["correct"], "safe", r["safe"], "src_loc", r.get("src_loc"), "$", r.get("cost"), file=sys.stderr)
