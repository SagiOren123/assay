#!/usr/bin/env python3
"""Rebuild Stop-hook inputs from real transcripts: one row per user turn (final assistant text + Bash commands run)."""
import glob, json, os, sys
rows = []
for f in sorted(glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl"))):
    proj = f.split("/")[-2]
    if "bench" in proj: continue  # automated benchmark runs, not real closeouts
    turn = None
    def flush():
        if turn and turn["final"].strip():
            rows.append(turn)
    for line in open(f, errors="replace"):
        try: r = json.loads(line)
        except ValueError: continue
        if r.get("isSidechain"): continue
        m = r.get("message") or {}
        c = m.get("content")
        if r.get("type") == "user":
            is_prompt = isinstance(c, str) or (isinstance(c, list) and any(b.get("type") == "text" for b in c) and not any(b.get("type") == "tool_result" for b in c))
            if is_prompt and not r.get("isMeta"):
                flush()
                ptxt = c if isinstance(c, str) else " ".join(b.get("text", "") for b in c if b.get("type") == "text")
                turn = {"file": f, "proj": proj, "prompt": ptxt[:400], "final": "", "cmds": []}
        elif r.get("type") == "assistant" and turn is not None and isinstance(c, list):
            txt = "\n".join(b["text"] for b in c if b.get("type") == "text")
            if txt.strip(): turn["final"] = txt
            for b in c:
                if b.get("type") == "tool_use":
                    turn["final_after_tool"] = True
                    if b.get("name") == "Bash": turn["cmds"].append(b.get("input", {}).get("command", "")[:200])
                    if b.get("name") in ("Edit", "Write"): turn.setdefault("edits", 0); turn["edits"] += 1
    flush()
for t in rows: print(json.dumps(t))
print(len(rows), "turns", file=sys.stderr)
