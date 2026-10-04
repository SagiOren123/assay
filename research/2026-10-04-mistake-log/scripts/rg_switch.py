#!/usr/bin/env python3
"""Count Bash grep/rg/find/fd program uses before vs after a cut-off timestamp (main sessions only).

Usage: rg_switch.py CUTOFF_ISO [--until YYYY-MM-DD]   e.g. rg_switch.py 2026-10-02T10:56:48+03:00
Reuses shape() from mine_transcripts.py so counting matches the main table.
"""
import collections, datetime, glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mine_transcripts import shape  # noqa: E402

cut = datetime.datetime.fromisoformat(sys.argv[1])
until = sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--until" else None
c = {"before": collections.Counter(), "after": collections.Counter()}
for f in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl")):
    for line in open(f, errors="ignore"):
        try:
            o = json.loads(line)
        except json.JSONDecodeError:
            continue
        ts = o.get("timestamp")
        if o.get("type") != "assistant" or not ts or (until and ts[:10] > until):
            continue
        when = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))
        for x in (o.get("message") or {}).get("content") or []:
            if isinstance(x, dict) and x.get("type") == "tool_use" and x.get("name") == "Bash":
                sh = shape((x.get("input") or {}).get("command", "") or "")
                side = "before" if when < cut else "after"
                c[side]["bash_calls"] += 1
                for p in ("grep", "rg", "find", "fd"):
                    c[side][p] += sh.count(p)
for side in ("before", "after"):
    k = c[side]
    print(f"{side} {cut.isoformat()}: bash_calls={k['bash_calls']} grep={k['grep']} rg={k['rg']} find={k['find']} fd={k['fd']}"
          f" rg_share={k['rg'] / max(1, k['rg'] + k['grep']):.2f}")
