#!/usr/bin/env python3
"""Scaffold-fading trial on py-rules: 9 arms x 6 tasks x 3 repeats, isolated `claude -p` (opus).

Usage (from anywhere):
  scripts/run.py render        # write src/arms/<arm>.txt from src/SKILL.md
  scripts/run.py pilot         # T6 x {full, none} x 1 into pilot/
  scripts/run.py main          # all cells into out/ (cached: existing outputs are reused)
Same isolation as research/2026-10-02-asd-ste100/run.py. Hard cap on claude -p calls via calls.log.
"""

import hashlib
import json
import re
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

R = Path(__file__).resolve().parent.parent
CFG = (R / "../2026-09-29-practicality-trial/cfg").resolve()
SKILL_SHA = "b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553"
BASE = "Base directory for this skill: /home/sagi/.claude/skills/py-rules\n\n"
CAP = 175
REPEATS = 3
REMOVE = {
    "full": [],
    "-baseline": ["Baseline"],
    "-idioms": ["Idioms"],
    "-types": ["Types"],
    "-datamodel": ["Data modeling"],
    "-tooling": ["Tooling"],
    "-testing": ["Testing"],
    "-pointers": ["Typed libraries / DSLs (schema, codec, builder)", "Where the reasoning lives"],
    "none": None,
}
ARMS = list(REMOVE)
CALLS = R / "calls.log"
lock = threading.Lock()


def render() -> None:
    raw = (R / "src/SKILL.md").read_bytes()
    if hashlib.sha256(raw).hexdigest() != SKILL_SHA:
        sys.exit("src/SKILL.md hash mismatch")
    text = raw.decode()
    body = re.sub(r"\A---\n.*?\n---\n\n?", "", text, flags=re.S)  # front matter
    parts = re.split(r"(?m)^(?=## )", body)  # parts[0] = preamble; others start with "## "
    titles = [p.splitlines()[0][3:] for p in parts[1:]]
    for arm, drop in REMOVE.items():
        if drop is None:
            continue
        missing = [d for d in drop if d not in titles]
        if missing:
            sys.exit(f"{arm}: no section {missing}")
        kept = parts[0] + "".join(p for p in parts[1:] if p.splitlines()[0][3:] not in drop)
        (R / f"src/arms/{arm}.txt").write_text(BASE + kept)


def system(arm: str) -> str | None:
    return None if REMOVE[arm] is None else (R / f"src/arms/{arm}.txt").read_text()


def claude(prompt: str, sys_prompt: str | None) -> dict:
    with lock:
        n = len(CALLS.read_text().splitlines()) if CALLS.exists() else 0
        if n >= CAP:
            raise RuntimeError(f"call cap {CAP} reached")
        with CALLS.open("a") as f:
            f.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')}\n")
    cmd = ["claude", "-p", prompt, "--model", "opus", "--tools", "", "--setting-sources", "", "--strict-mcp-config",
           "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]
    if sys_prompt is not None:
        cmd += ["--append-system-prompt", sys_prompt]
    p = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, cwd=R,
                       env={**__import__("os").environ, "CLAUDE_CONFIG_DIR": str(CFG)})
    try:
        out = json.loads(p.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"rc={p.returncode} stdout={p.stdout[:300]!r} stderr={p.stderr[:300]!r}") from None
    if out.get("is_error"):
        raise RuntimeError(str(out.get("result"))[:300])
    return out


def cell(task: dict, arm: str, rep: int, outdir: Path, suffix: str) -> dict:
    o = outdir / f"{task['id']}.{arm}.r{rep}.md"
    meta = o.with_suffix(".md.meta")
    if o.exists() and meta.exists():
        return json.loads(meta.read_text())
    out = claude(f"{task['prompt']}\n\n{suffix}", system(arm))
    o.write_text(out["result"])
    m = {"task": task["id"], "arm": arm, "rep": rep, "models": list(out.get("modelUsage", {})),
         "cost": out.get("total_cost_usd", 0), "duration_ms": out.get("duration_ms"),
         "usage": out.get("usage", {})}
    meta.write_text(json.dumps(m))
    return m


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "main"
    if mode == "render":
        render()
        return
    spec = json.loads((R / "src/tasks.json").read_text())
    tasks = {t["id"]: t for t in spec["tasks"]}
    if mode == "pilot":
        outdir, jobs = R / "pilot", [(tasks["T6"], a, 1) for a in ("full", "none")]
    else:
        outdir = R / "out"
        jobs = [(t, a, k) for t in spec["tasks"] for a in ARMS for k in range(1, REPEATS + 1)]
    outdir.mkdir(exist_ok=True)
    errors: list[str] = []

    def run(j: tuple[dict, str, int]) -> dict | None:
        try:
            return cell(*j, outdir, spec["suffix"])
        except RuntimeError as e:
            errors.append(f"{j[0]['id']}.{j[1]}.r{j[2]}: {e}")
            return None

    with ThreadPoolExecutor(6) as ex:
        metas = [m for m in ex.map(run, jobs) if m]
    print(f"cells ok {len(metas)}/{len(jobs)}; cost ${sum(m['cost'] for m in metas):.2f}; "
          f"models {sorted({x for m in metas for x in m['models']})}; calls.log lines "
          f"{len(CALLS.read_text().splitlines()) if CALLS.exists() else 0}")
    for e in errors:
        print("ERROR", e)


if __name__ == "__main__":
    main()
