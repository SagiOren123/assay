#!/usr/bin/env python3
"""Measure section/contract consistency across research run READMEs.
Usage: measure.py RESEARCH_DIR  -> prints a Markdown table + totals. Read-only."""
import re, sys
from pathlib import Path

root = Path(sys.argv[1])
H = {  # column -> regex over level-2/3 heading text (case-insensitive)
    "Question": r"^#{2,3}\s+(the\s+)?question",
    "Method": r"^#{2,3}\s+(method|methodology)",
    "Verdict": r"^#{2,3}\s+(verdict|final verdict|decision|headline|summary)",
    "Comparison": r"^#{2,3}\s+comparison",
    "Body": r"^#{2,3}\s+body",
    "TopLessons": r"^#{2,3}\s+top (lessons|10)",
    "Caveats": r"^#{2,3}\s+(unverified|caveats)",
    "Amendments": r"^#{2,3}\s+(amendment|addendum)",
    "Reproduce": r"^#{2,3}\s+(reproduc(e|ing)\b|regenerat)",
}
BODY = {  # column -> regex over full text
    "Markers": r"\[(P|S|U)\]",
    "Date": r"(\*\*Date:\*\*|^Date:|^# .*20\d\d-\d\d-\d\d)",
    "Model": r"(?i)\*\*model:\*\*|\bmodel: |claude-(opus|sonnet|haiku)-\d",
    "Effort": r"(?i)effort( level)?[:=]? *(low|medium|high|max|\d)",
    "Queries": r"(?i)(search quer|queries:|query:)",
    "AccessDate": r"(?i)(accessed|access date|fetched 20\d\d|retrieved 20\d\d)",
}
rows, tot = [], {k: 0 for k in [*H, *BODY, "INDEX"]}
runs = sorted(p for p in root.iterdir() if p.is_dir() and re.match(r"20\d\d-", p.name))
for d in runs:
    f = d / "README.md"
    if not f.exists():
        rows.append(f"| {d.name} | no README | " + " | ".join("-" for _ in [*H, *BODY, 'INDEX']) + " |")
        continue
    t = f.read_text(errors="ignore")
    heads = [l for l in t.splitlines() if l.startswith("#")]
    cells = []
    for k, rx in H.items():
        hit = any(re.search(rx, h, re.I) for h in heads)
        tot[k] += hit; cells.append("y" if hit else ".")
    for k, rx in BODY.items():
        hit = bool(re.search(rx, t, re.M))
        tot[k] += hit; cells.append("y" if hit else ".")
    idx = (d / "sources" / "INDEX.md").exists(); tot["INDEX"] += idx; cells.append("y" if idx else ".")
    rows.append(f"| {d.name} | {len(t.splitlines())} | " + " | ".join(cells) + " |")
cols = [*H, *BODY, "INDEX"]
print("| run | lines | " + " | ".join(cols) + " |")
print("|---|---|" + "---|" * len(cols))
print("\n".join(rows))
n = sum(1 for d in runs if (d / "README.md").exists())
print(f"| **total (of {n} READMEs, {len(runs)} runs)** | | " + " | ".join(str(tot[c]) for c in cols) + " |")
