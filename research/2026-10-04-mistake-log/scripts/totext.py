#!/usr/bin/env python3
"""Make a plain-text extract (.txt) next to each sources/*.html. Cite the .html, not the extract."""
import html, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sources")
for p in sorted(root.glob("*.html")):
    t = p.read_text(errors="ignore")
    t = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", "", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", t))
    p.with_suffix(".txt").write_text(t)
    print(p, len(t))
