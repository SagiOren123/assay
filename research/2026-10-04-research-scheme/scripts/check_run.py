#!/usr/bin/env python3
"""Draft lint for the research run contract (TEMPLATE.md Part A). Checks presence, not truth.

Usage: check_run.py RUN_DIR...   Exit 0 if all pass, 1 if any check fails.
"""
import re
import sys
from pathlib import Path

HEADER = ["Status", "Date", "Run by", "Contract", "Type"]
# element -> regex matched against headings or bold labels ("## Verdict", "**Verdict.**")
ELEMENTS = {
    "Question": r"question",
    "Verdict": r"verdict|decision",
    "Method": r"method",
    "Caveats": r"unverified|caveat",
    "Reproduce": r"reproduc(e|ing)\b",
}
ISO = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d"


def check(run: Path) -> list[str]:
    errs: list[str] = []
    readme = run / "README.md"
    if not readme.exists():
        return ["no README.md"]
    t = readme.read_text(errors="ignore")
    head = "\n".join(t.splitlines()[:15])
    errs += [f"header field missing: {k}:" for k in HEADER if not re.search(rf"(?m)^\**{k}:?\**:? ", head)]
    labels = re.findall(r"(?m)^#{1,4}\s+(.*)$|^\*\*([^*]+)\*\*", t)
    labels = [a or b for a, b in labels]
    errs += [f"element not found: {k}" for k, rx in ELEMENTS.items()
             if not any(re.search(rx, lab, re.I) for lab in labels)]

    proto = run / "PROTOCOL.md"
    if not proto.exists():
        errs.append("no PROTOCOL.md")
    else:
        m = re.search(rf"Written:\**\s*({ISO})", proto.read_text(errors="ignore"))
        if not m:
            errs.append("PROTOCOL.md has no 'Written: <ISO timestamp>'")
        log = run / "fetch-log.md"
        if m and log.exists():
            stamps = re.findall(ISO, log.read_text(errors="ignore"))
            if stamps and min(stamps) < m.group(1):  # same TZ assumed
                errs.append(f"first fetch {min(stamps)} precedes protocol {m.group(1)}")
    if not (run / "fetch-log.md").exists():
        errs.append("no fetch-log.md")

    if "[P" in t:
        idx = run / "sources" / "INDEX.md"
        if not idx.exists():
            errs.append("[P] claims but no sources/INDEX.md")
        else:
            it = idx.read_text(errors="ignore")
            for f in sorted((run / "sources").iterdir()):
                if f.name == "INDEX.md" or f.suffix == ".txt":
                    continue  # .txt = derived text extract
                if f.name not in it:
                    errs.append(f"sources/{f.name} not listed in INDEX.md")
            if re.search(r"(?i)\|\s*unknown\s*\|", it):
                errs.append("INDEX.md has 'unknown' URL rows")
    if re.search(r"(?mi)^Type:.*trial", head):
        errs += [f"trial without '{w}'" for w in ("rubric", "repeat") if w not in t.lower()]
    return errs


def main() -> int:
    bad = 0
    for arg in sys.argv[1:]:
        errs = check(Path(arg))
        bad += bool(errs)
        print(f"{'FAIL' if errs else 'ok  '} {arg}" + "".join(f"\n     - {e}" for e in errs))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
