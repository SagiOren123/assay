#!/usr/bin/env python3
"""List user-typed prompts (PROTOCOL Phase 2 Inputs): interactive CLI sessions, 2026-09-20..2026-10-06,
8-80 words, not slash commands / tool results / system text / pasted blocks. Newest first, TSV to stdout.
Usage: python3 -I scripts/candidates.py [PROJECTS_DIR]"""
import glob, json, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/.claude/projects")
rows = []
for f in glob.glob(f"{ROOT}/*/*.jsonl"):
    proj = os.path.basename(os.path.dirname(f))
    for line in open(f, errors="replace"):
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if e.get("type") != "user" or e.get("isMeta") or e.get("isSidechain") or e.get("entrypoint") != "cli":
            continue
        ts = e.get("timestamp", "")
        if not ("2026-09-20" <= ts[:10] <= "2026-10-06"):
            continue
        c = e.get("message", {}).get("content")
        if not isinstance(c, str):
            continue
        t = c.strip()
        if t.startswith(("<", "/", "!")) or "<pasted_content" in t or "[Request interrupted" in t:
            continue
        n = len(t.split())
        if 8 <= n <= 80:
            rows.append((ts, proj, n, " ".join(t.split())))
for ts, proj, n, t in sorted(set(rows), reverse=True):
    print(f"{ts}\t{proj}\t{n}\t{t}")
