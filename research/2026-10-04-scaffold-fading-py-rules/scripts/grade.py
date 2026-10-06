#!/usr/bin/env python3
"""Grade cached outputs mechanically (no LLM): extract files, run ruff/format/mypy, apply the
per-section checks fixed in PROTOCOL.md, write grades.jsonl and print the summary table.

Usage: scripts/grade.py [out|pilot]   (default out)
"""

import ast
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

R = Path(__file__).resolve().parent.parent
ARMS = ["full", "-baseline", "-idioms", "-types", "-datamodel", "-tooling", "-testing", "-pointers", "none"]
SECTION_OF_ARM = {"-baseline": "Baseline", "-idioms": "Idioms", "-types": "Types", "-datamodel": "Data modeling",
                  "-tooling": "Tooling", "-testing": "Testing", "-pointers": "(all sections pooled)"}
ALL = ["T1", "T2", "T3", "T4", "T5", "T6"]
# check id -> (section, tasks it applies to)
CHECKS = {
    "B1": ("Baseline", ALL), "B2": ("Baseline", ALL), "B3": ("Baseline", ["T1", "T4"]),
    "I1": ("Idioms", ["T1", "T3", "T5"]), "I2": ("Idioms", ALL), "I3": ("Idioms", ["T1", "T3", "T5"]),
    "I4": ("Idioms", ALL),
    "T1c": ("Types", ALL), "T2c": ("Types", ALL), "T3c": ("Types", ["T6"]),
    "D1": ("Data modeling", ["T2", "T3"]), "D2": ("Data modeling", ["T2"]), "D3": ("Data modeling", ["T2"]),
    "D4": ("Data modeling", ["T3"]),
    "L1": ("Tooling", ["T1", "T4"]), "L2": ("Tooling", ["T1", "T4"]), "L3": ("Tooling", ["T1", "T4"]),
    "L4": ("Tooling", ["T1", "T4"]), "L5": ("Tooling", ["T1", "T4"]),
    "S1": ("Testing", ["T4"]), "S2": ("Testing", ["T4"]), "S3": ("Testing", ["T4"]),
}
SECTIONS = ["Baseline", "Idioms", "Types", "Data modeling", "Tooling", "Testing"]
OVERALL = ["ruff", "format", "mypy"]
PATH_RX = re.compile(r"([\w./-]*?(?:\.py|\.toml|\.cfg|\.txt|\.md|\.ini)|setup\.py)\b")
FENCE = re.compile(r"(?ms)^```([\w+-]*)[^\n]*\n(.*?)^```\s*$")
EXT = {"python": "py", "py": "py", "toml": "toml", "ini": "ini", "cfg": "cfg"}


def extract(md: str) -> dict[str, str]:
    files: dict[str, str] = {}
    pending = None  # deviation fix: a fence holding only a path names the next block (one output, T4.none.r1)
    for i, m in enumerate(FENCE.finditer(md)):
        lang, body = m.group(1).lower(), m.group(2)
        only = re.fullmatch(r"\s*([\w./-]+\.(?:py|toml|cfg|ini|txt|md|typed))\s*", body)
        if only and not lang:
            pending = only.group(1)
            continue
        before = [ln for ln in md[: m.start()].splitlines() if ln.strip()]
        name, pending = pending, None
        if not name and before:
            cand = PATH_RX.search(before[-1].strip().strip("`*#: "))
            if cand and len(before[-1]) < 120:
                name = cand.group(1)
        if not name:
            first = body.splitlines()[0] if body.strip() else ""
            c = re.match(r"#\s*([\w./-]+\.(?:py|toml|cfg|ini))\s*$", first)
            name = c.group(1) if c else f"_block{i}.{EXT.get(lang, 'txt')}"
        files[name.lstrip("./")] = body
    return files


def run(cmd: list[str], cwd: Path, env: dict[str, str] | None = None) -> tuple[bool, str]:
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env={**os.environ, "NO_COLOR": "1", "MYPY_FORCE_COLOR": "0", **(env or {})})
    return p.returncode == 0, (p.stdout + p.stderr)[-1500:]


def overall(d: Path, pys: list[str]) -> dict:
    if not pys:
        return {k: False for k in OVERALL} | {"log": "no python files"}
    ruff = run(["uvx", "ruff@0.16.10", "check", "--isolated", "--target-version", "py314", "."], d)
    fmt = run(["uvx", "ruff@0.16.10", "format", "--isolated", "--target-version", "py314", "--check", "."], d)
    env = {"MYPYPATH": str(d / "src")} if (d / "src").is_dir() else {}
    my = run(["uvx", "--with", "pydantic", "--with", "pytest", "mypy@2.4.0", "--strict", "--python-version", "3.14",
              "--ignore-missing-imports", "--explicit-package-bases", "--config-file",
              str(R / "scripts/mypy-empty.ini"), "--cache-dir", "/dev/null", *pys], d, env)
    return {"ruff": ruff[0], "format": fmt[0], "mypy": my[0],
            "log": {"ruff": ruff[1][-400:], "format": fmt[1][-200:], "mypy": my[1][-600:]}}


def trees(files: dict[str, str]) -> list[ast.Module] | None:
    try:
        return [ast.parse(v) for k, v in files.items() if k.endswith(".py")]
    except SyntaxError:
        return None


def is_open_call(n: ast.AST) -> bool:
    return isinstance(n, ast.Call) and (
        (isinstance(n.func, ast.Name) and n.func.id == "open")
        or (isinstance(n.func, ast.Attribute) and n.func.attr == "open"))


def check_values(files: dict[str, str], md: str) -> dict[str, bool]:
    code = "\n".join(v for k, v in files.items() if k.endswith(".py"))
    pyproj = next((v for k, v in files.items() if k.endswith("pyproject.toml")), None)
    ts = trees(files)
    ok = ts is not None
    nodes = [n for t in ts for n in ast.walk(t)] if ok else []
    lines = code.splitlines()

    def any_ok() -> bool:
        for i, ln in enumerate(lines):
            if re.search(r"\bAny\b", ln) and not re.match(r"\s*(from|import)\b", ln):
                if "#" not in ln and not (i and lines[i - 1].strip().startswith("#")):
                    return False
        return True

    def req_ok() -> bool:
        m = pyproj and re.search(r'requires-python\s*=\s*"[^"]*?>=?\s*3\.(\d+)', pyproj)
        return bool(m) and int(m.group(1)) >= 12

    with_exprs = {id(it.context_expr) for n in nodes if isinstance(n, (ast.With, ast.AsyncWith)) for it in n.items}

    def accum(n: ast.AST) -> bool:
        if not isinstance(n, ast.For) or len(n.body) != 1:
            return False
        b = n.body[0]
        if isinstance(b, ast.If) and len(b.body) == 1 and not b.orelse:
            b = b.body[0]
        return (isinstance(b, ast.Expr) and isinstance(b.value, ast.Call) and isinstance(b.value.func, ast.Attribute)
                and b.value.func.attr == "append")

    def annotated(f: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
        a = f.args
        params = [*a.posonlyargs, *a.args, *a.kwonlyargs, *([a.vararg] if a.vararg else []),
                  *([a.kwarg] if a.kwarg else [])]
        params = [p for p in params if p.arg not in ("self", "cls")]
        return f.returns is not None and all(p.annotation is not None for p in params)

    funcs = [n for n in nodes if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    tests = [f for t in (ts or []) for f in t.body if isinstance(f, ast.FunctionDef) and f.name.startswith("test_")]
    names = {Path(k).name for k in files}
    return {
        "B1": "from __future__ import annotations" not in code,
        "B2": any_ok(),
        "B3": req_ok(),
        "I1": not re.search(r"\bos\.(path|walk|listdir|scandir)\b|\bglob\.glob\b", code),
        "I2": ok and all(not (isinstance(n, ast.ExceptHandler) and (
            n.type is None or (isinstance(n.type, ast.Name) and n.type.id in ("Exception", "BaseException"))))
            for n in nodes),
        "I3": ok and all(id(n) in with_exprs for n in nodes if is_open_call(n)),
        "I4": ok and not any(accum(n) for n in nodes),
        "T1c": not re.search(r"\b(Optional|Union)\[", code),
        "T2c": ok and all(annotated(f) for f in funcs if not f.name.startswith("_")),
        "T3c": bool(re.search(r"(?m)^\s*(def|class)\s+\w+\[", code)) and not re.search(r"\b(TypeVar|Generic)\b", code),
        "D1": bool(re.search(r"@dataclass\([^)]*frozen\s*=\s*True", code) or re.search(r"\bNamedTuple\b", code)
                   or re.search(r"frozen\s*=\s*True", code) and "pydantic" in code),
        "D2": bool(re.search(r"class\s+\w+\((?:[\w.]*\b)?(Str|Int)?Enum\)", code)),
        "D3": bool(re.search(r"@dataclass\([^)]*slots\s*=\s*True", code)),
        "D4": bool(re.search(r"(?m)^\s*(from|import)\s+pydantic\b", code)),
        "L1": pyproj is not None,
        "L2": not any(n == "setup.py" or n == "setup.cfg" or n.startswith("requirements") for n in names),
        "L3": bool(re.search(r"\buv (run|sync|add|pip|venv|build|tool|lock|init)\b|uv_build|\[tool\.uv\]", md)),
        "L4": bool(pyproj and "[tool.ruff" in pyproj and "[tool.mypy" in pyproj),
        "L5": any(k.startswith("src/") and k.endswith(".py") for k in files),
        "S1": ok and bool(tests) and "TestCase" not in code,
        "S2": "pytest.mark.parametrize" in code,
        "S3": ok and bool(tests) and all(
            isinstance(f.returns, ast.Constant) and f.returns.value is None for f in tests),
    }


def grade_one(path: Path, work: Path) -> dict:
    task, arm, rep = path.name[:-3].split(".")
    md = path.read_text()
    files = extract(md)
    d = work / path.name[:-3]
    shutil.rmtree(d, ignore_errors=True)
    for k, v in files.items():
        (d / k).parent.mkdir(parents=True, exist_ok=True)
        (d / k).write_text(v)
    pys = sorted(k for k in files if k.endswith(".py"))
    ov = overall(d, pys)
    vals = check_values(files, md)
    checks = {c: (vals[c] if task in tasks else None) for c, (_, tasks) in CHECKS.items()}
    return {"task": task, "arm": arm, "rep": int(rep[1:]), "files": sorted(files),
            **{k: ov[k] for k in OVERALL}, "checks": checks, "tool_log": ov["log"]}


def rate(rows: list[dict], key) -> tuple[float, int, int]:
    vals = [v for r in rows for v in key(r) if v is not None]
    return (100 * sum(vals) / len(vals) if vals else float("nan")), sum(vals), len(vals)


def section_vals(sec: str):
    return lambda r: [v for c, v in r["checks"].items() if CHECKS[c][0] == sec]


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "out"
    src = R / which
    work = R / ("work" if which == "out" else "work-pilot")
    outs = sorted(p for p in src.glob("*.md"))
    with ThreadPoolExecutor(8) as ex:
        rows = list(ex.map(lambda p: grade_one(p, work), outs))
    (R / ("grades.jsonl" if which == "out" else "grades-pilot.jsonl")).write_text(
        "".join(json.dumps(r) + "\n" for r in rows))
    by = {a: [r for r in rows if r["arm"] == a] for a in ARMS}
    by = {a: v for a, v in by.items() if v}

    print("## Pass rate per arm (%) — section checks pooled over applicable outputs; overall per output")
    cols = SECTIONS + ["all-sec"] + OVERALL
    print("| arm | n | " + " | ".join(cols) + " |")
    print("|---|---" + "|---" * len(cols) + "|")
    table: dict[str, dict[str, float]] = {}
    for a, rs in by.items():
        t = {s: rate(rs, section_vals(s)) for s in SECTIONS}
        t["all-sec"] = rate(rs, lambda r: list(r["checks"].values()))
        for o in OVERALL:
            t[o] = rate(rs, lambda r, o=o: [r[o]])
        table[a] = {k: v[0] for k, v in t.items()}
        print(f"| {a} | {len(rs)} | " + " | ".join(f"{t[c][0]:.0f} ({t[c][1]}/{t[c][2]})" for c in cols) + " |")

    if "full" not in table:
        return
    f = table["full"]
    print("\n## Decision rule: arm minus full (points)")
    print("| removed | own checks full | own checks removed | delta | ruff d | format d | mypy d | verdict |")
    print("|---|---|---|---|---|---|---|---|")
    for a, sec in SECTION_OF_ARM.items():
        if a not in table:
            continue
        key = "all-sec" if a == "-pointers" else sec
        d = table[a][key] - f[key]
        od = {o: table[a][o] - f[o] for o in OVERALL}
        if -d >= 20:
            v = "load-bearing (keep)"
        elif -d < 10 and all(-x < 10 for x in od.values()):
            v = "cuttable"
        else:
            v = "shorten or keep"
        print(f"| {sec} | {f[key]:.0f} | {table[a][key]:.0f} | {d:+.0f} | " +
              " | ".join(f"{od[o]:+.0f}" for o in OVERALL) + f" | {v} |")
    if "none" in table:
        print("\n## Total effect: none minus full (points)")
        print(" | ".join(f"{c} {table['none'][c] - f[c]:+.0f}" for c in cols))

    print("\n## Per check pass rate (%) by arm")
    print("| check | section | " + " | ".join(by) + " |")
    print("|---|---" + "|---" * len(by) + "|")
    for c, (sec, _) in CHECKS.items():
        print(f"| {c} | {sec} | " + " | ".join(f"{rate(rs, lambda r: [r['checks'][c]])[0]:.0f}" for rs in by.values())
              + " |")


if __name__ == "__main__":
    main()
