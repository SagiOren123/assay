#!/usr/bin/env python3
"""Print only the ~/.claude/settings.json keys this run relies on (no secrets, no env, no permissions)."""
import json, os, sys

path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/.claude/settings.json")
s = json.load(open(path))
hooks = {ev: [h.get("command") for m in v for h in m.get("hooks", [])] for ev, v in s.get("hooks", {}).items()}
print(json.dumps({
    "cleanupPeriodDays": s.get("cleanupPeriodDays"),
    "autoMemoryEnabled": s.get("autoMemoryEnabled"),
    "hooks": hooks,
    "hookify_enabled": s.get("enabledPlugins", {}).get("hookify@claude-plugins-official"),
}, indent=1))
