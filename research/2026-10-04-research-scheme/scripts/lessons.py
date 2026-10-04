#!/usr/bin/env python3
"""For each README with a 'Top lessons'/'Top 10' section: count numbered items, items carrying a marker
([P]/[S]/[U] or 'inference'), and items whose only marker is [U], items with any bracketed/parenthesised citation. Usage: lessons.py RESEARCH_DIR"""
import re, sys
from pathlib import Path
print("| run | lessons | with any marker | with [P] | [U]-only or 'inference' | with any [..] or (..) citation |")
print("|---|---|---|---|---|---|")
T=[0,0,0,0,0]
for f in sorted(Path(sys.argv[1]).glob("20*/README.md")):
    t = f.read_text(errors="ignore")
    m = re.search(r"(?ims)^##\s+top (lessons|10)[^\n]*\n(.*?)(?=^## )", t + "\n## END")
    if not m: continue
    items = re.split(r"(?m)^\s*\d+\.\s+", m.group(2))[1:]
    mk = sum(bool(re.search(r"\[(P|S|U)\b", i)) for i in items)
    pp = sum(bool(re.search(r"\[P\b", i)) for i in items)
    uo = sum(bool(re.search(r"\[U\b|inference", i, re.I)) and not re.search(r"\[P\b", i) for i in items)
    ci = sum(bool(re.search(r"\[[^\]]+\]|\([^)]*(\d|§|sec|p\.)[^)]*\)", i)) for i in items)
    for k,v in enumerate((len(items),mk,pp,uo,ci)): T[k]+=v
    print(f"| {f.parent.name} | {len(items)} | {mk} | {pp} | {uo} | {ci} |")
print(f"| **total** | {T[0]} | {T[1]} | {T[2]} | {T[3]} | {T[4]} |")
