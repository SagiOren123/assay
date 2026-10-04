#!/usr/bin/env python3
"""Aggregate mistake/repetition signals from Claude Code transcripts.

Reads ~/.claude/projects/*/*.jsonl (main sessions) and, separately,
~/.claude/projects/*/*/subagents/*.jsonl (subagent sidechains).
Prints AGGREGATE COUNTS ONLY as Markdown. No transcript text is printed:
Bash commands are reduced to a redacted "shape" (program + subcommand,
paths and arguments dropped); user prompts are only regex-classified.

Usage: mine_transcripts.py [--root DIR] [--until ISO_DATE] [--top N]
"""
from __future__ import annotations

import argparse
import collections
import functools
import glob
import hashlib
import json
import os
import re
import shlex
import shutil
import sys

# A prompt counts as a correction if it STARTS with one of these (case-insensitive).
CORRECTION = re.compile(
    r"^\s*(no\b|nope\b|don'?t\b|do not\b|stop\b|wrong\b|that'?s (wrong|not)|not what|"
    r"why did you|undo\b|revert\b|you (forgot|missed|didn'?t)|again\b|i said\b|i told you)",
    re.I,
)
SEP = re.compile(r"\s*(?:&&|\|\||;|\|)\s*")
ENV = re.compile(r"^[A-Z_][A-Z0-9_]*=")
SUBCMD_TOOLS = {"git", "gh", "npm", "pnpm", "uv", "cargo", "docker", "systemctl", "pip", "pacman",
                "yay", "go", "kubectl", "codegraph", "claude", "bun", "npx", "make"}
WRAPPERS = {"sudo", "env", "time", "timeout", "nice", "xargs"}
# Read-only viewers: pipelines made only of these are not script candidates.
TRIVIAL = {"head", "tail", "ls", "cat", "echo", "wc", "sed", "grep", "rg", "sort", "uniq", "cut", "tr", "awk",
           "find", "fd", "printf", "true", "date", "stat", "file", "which", "pwd", "du", "tree", "jq", "column", "xargs"}
INLINE = re.compile(r"\b(python3?|node|bash|sh|ruby|perl)\s+(-c\s|-\s*<<|<<)|<<\s*['\"]?EOF")


KEYWORDS = {"for", "do", "done", "if", "then", "else", "elif", "fi", "while", "until", "case", "esac", "in", "{", "}", "(", ")", "!"}
OPS = {"&&", "||", ";", "|", "&", ";;", "|&", "(", ")"}
PROG = re.compile(r"^[A-Za-z0-9._+-]{1,40}$")


HEREDOC = re.compile(r"<<-?\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)['\"]?")


def strip_heredocs(cmd: str) -> str:
    """Drop heredoc bodies (script text), keep the command lines around them."""
    out, lines, i = [], cmd.split("\n"), 0
    while i < len(lines):
        out.append(lines[i])
        m = HEREDOC.search(lines[i])
        i += 1
        if m:
            while i < len(lines) and lines[i].strip() != m.group(1):
                i += 1
            i += 1
    return "\n".join(out)


BUILTINS = {"echo", "printf", "test", "export", "source", "read", "set", "unset", "exit", "return", "type",
            "command", "eval", "exec", "trap", "wait", "true", "false", "pwd", "alias", "local", "shift"}


@functools.lru_cache(maxsize=None)
def is_program(name: str) -> bool:
    """Keep only names that resolve to an executable or a shell builtin; drops leaked arguments."""
    return name in BUILTINS or shutil.which(name) is not None or name in {"fetch-url", "check-run", "run-index"}


def shape(cmd: str) -> list[str]:
    """Redacted shape of each segment of a command: program [+ subcommand]. Quoted args never split."""
    lex = shlex.shlex(strip_heredocs(cmd).replace("\n", " ; "), posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    try:
        toks = list(lex)
    except ValueError:
        return ["<unparsed>"]
    segs, cur, skip_next = [], [], False
    for tok in toks:
        if skip_next:
            skip_next = False  # redirect target or heredoc delimiter
        elif set(tok) <= set("<>&") and ("<" in tok or ">" in tok):
            skip_next = not tok.endswith("&")  # skip the target of > file / < file; ">&" dups an fd, no target
        elif tok in OPS or set(tok) <= set("&|;()"):
            segs.append(cur)
            cur = []
        else:
            cur.append(tok)
    segs.append(cur)
    out = []
    for seg in segs:
        if seg and seg[0] == "for":
            seg = []  # "for VAR in LIST" header carries no program
        while seg and (ENV.match(seg[0]) or seg[0] in WRAPPERS or seg[0] in KEYWORDS):
            seg = seg[1:]
        if not seg:
            continue
        prog = os.path.basename(seg[0])
        if prog == "cd" or not PROG.match(prog) or not is_program(prog):
            continue  # cd <path> is navigation; non-name tokens are heredoc bodies or redirect targets
        sub = seg[1] if len(seg) > 1 and prog in SUBCMD_TOOLS and PROG.match(seg[1]) and not seg[1].startswith("-") else ""
        out.append(f"{prog} {sub}".strip())
    return out


def norm_script(body: str) -> frozenset[str]:
    """Token set of an inline script, for near-duplicate detection (identifiers only)."""
    return frozenset(re.findall(r"[A-Za-z_][A-Za-z0-9_.]{2,}", body))


def jaccard(a: frozenset[str], b: frozenset[str]) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def load(path: str):
    with open(path, errors="ignore") as fh:
        for line in fh:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def human_text(o: dict) -> str | None:
    """Text of a human-typed prompt, or None for tool results / injected / meta entries."""
    if o.get("type") != "user" or o.get("isMeta") or o.get("isCompactSummary") or "toolUseResult" in o:
        return None
    c = (o.get("message") or {}).get("content")
    if isinstance(c, list):
        if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
            return None
        c = " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
    if not isinstance(c, str) or not c.strip() or c.lstrip().startswith("<"):
        return None
    return c


def scan(files: list[str], until: str | None) -> dict:
    s = collections.Counter()
    tool_calls = collections.Counter()
    tool_errors = collections.Counter()
    denial = collections.Counter()
    shape_sessions: dict[str, set[str]] = collections.defaultdict(set)
    shape_calls = collections.Counter()
    err_shapes = collections.Counter()
    retry_shapes = collections.Counter()
    projects = collections.Counter()
    pipe_sessions: dict[str, set[str]] = collections.defaultdict(set)
    weekly = collections.defaultdict(collections.Counter)  # day -> grep/rg/find/fd calls
    scripts: list[tuple[str, frozenset[str]]] = []
    dates: list[str] = []
    for f in files:
        sess = os.path.basename(f)
        proj = f.split(os.sep)[-2] if "/subagents/" not in f else f.split(os.sep)[-4]
        pending: dict[str, tuple[str, list[str]]] = {}  # tool_use_id -> (tool, shape)
        recent_err: list[tuple[int, list[str]]] = []  # (bash call index, shape) of failed calls
        bash_idx = 0
        had = False
        for o in load(f):
            ts = o.get("timestamp")
            if ts and until and ts[:10] > until:
                continue
            if ts:
                dates.append(ts[:10])
                had = True
            t = o.get("type")
            if o.get("toolDenialKind"):
                denial[o["toolDenialKind"]] += 1
            ht = human_text(o)
            if ht is not None:
                if ht.startswith("[Request interrupted"):
                    s["interruptions"] += 1
                else:
                    s["human_prompts"] += 1
                    if CORRECTION.search(ht):
                        s["correction_prompts"] += 1
            msg = o.get("message") or {}
            content = msg.get("content") if isinstance(msg, dict) else None
            if not isinstance(content, list):
                continue
            for c in content:
                if not isinstance(c, dict):
                    continue
                if t == "assistant" and c.get("type") == "tool_use":
                    name = c.get("name", "?")
                    name = "mcp__*" if name.startswith("mcp__") else name
                    tool_calls[name] += 1
                    sh: list[str] = []
                    if name == "Bash":
                        cmd = (c.get("input") or {}).get("command", "") or ""
                        sh = shape(cmd)
                        bash_idx += 1
                        for x in set(sh):
                            shape_sessions[x].add(sess)
                            shape_calls[x] += 1
                        if len(sh) >= 2 and not set(sh) <= TRIVIAL:
                            pipe_sessions[" | ".join(sh)].add(sess)
                        if ts:
                            for prog in ("grep", "rg", "find", "fd"):
                                weekly[ts[:10]][prog] += sh.count(prog)
                        # Retry = a failed Bash shape reappears within the next 3 Bash calls.
                        for i, esh in recent_err:
                            if bash_idx - i <= 3 and sh and sh == esh:
                                s["bash_retry_same_shape"] += 1
                                retry_shapes[" | ".join(sh)] += 1
                                recent_err = [(j, e) for j, e in recent_err if j != i]
                                break
                        if INLINE.search(cmd):
                            s["bash_inline_scripts"] += 1
                            body = cmd.split("\n", 1)[1] if "\n" in cmd else cmd
                            scripts.append((sess, norm_script(body)))
                    if name == "Write":
                        p = (c.get("input") or {}).get("file_path", "")
                        if re.search(r"\.(py|sh|js|ts)$", p):
                            s["write_script_files"] += 1
                            if p.startswith("/tmp") or "scratchpad" in p:
                                s["write_throwaway_scripts"] += 1
                            scripts.append((sess, norm_script((c.get("input") or {}).get("content", ""))))
                    pending[c.get("id", "")] = (name, sh)
                if t == "user" and c.get("type") == "tool_result":
                    name, sh = pending.pop(c.get("tool_use_id", ""), ("?", []))
                    if c.get("is_error"):
                        tool_errors[name] += 1
                        if name == "Bash" and sh:
                            err_shapes[" | ".join(sh)] += 1
                            recent_err.append((bash_idx, sh))
        if had:
            s["sessions"] += 1
            projects[proj] += 1
    # Near-duplicate inline/throwaway scripts across DIFFERENT sessions (Jaccard >= 0.6, >= 15 tokens).
    big = [(se, toks) for se, toks in scripts if len(toks) >= 15]
    clusters: list[tuple[frozenset[str], set[str], int]] = []
    for se, toks in big:
        for k, (rep, sessions, n) in enumerate(clusters):
            if jaccard(rep, toks) >= 0.6:
                sessions.add(se)
                clusters[k] = (rep, sessions, n + 1)
                break
        else:
            clusters.append((toks, {se}, 1))
    s["scripts_considered"] = len(big)
    s["script_clusters_multi_session"] = sum(1 for _, ss, _ in clusters if len(ss) >= 2)
    s["script_clusters_3plus_sessions"] = sum(1 for _, ss, _ in clusters if len(ss) >= 3)
    s["scripts_in_multi_session_clusters"] = sum(n for _, ss, n in clusters if len(ss) >= 2)
    return {
        "s": s, "tool_calls": tool_calls, "tool_errors": tool_errors, "denial": denial,
        "shape_sessions": shape_sessions, "shape_calls": shape_calls, "err_shapes": err_shapes,
        "retry_shapes": retry_shapes, "projects": projects, "pipe_sessions": pipe_sessions, "weekly": weekly,
        "top_clusters": sorted((len(ss) for _, ss, _ in clusters), reverse=True)[:10],
        "date_range": (min(dates), max(dates)) if dates else ("-", "-"),
    }


def report(label: str, r: dict, top: int) -> None:
    s = r["s"]
    print(f"\n## {label}\n")
    print(f"- sessions: {s['sessions']}; projects: {len(r['projects'])}; dates: {r['date_range'][0]} .. {r['date_range'][1]}")
    print(f"- human prompts: {s['human_prompts']}; prompts starting with a correction marker: {s['correction_prompts']}"
          f" ({100 * s['correction_prompts'] / max(1, s['human_prompts']):.1f}%); interruptions: {s['interruptions']}")
    tc, te = sum(r["tool_calls"].values()), sum(r["tool_errors"].values())
    print(f"- tool calls: {tc}; tool results with is_error: {te} ({100 * te / max(1, tc):.1f}%)")
    print(f"- permission denials by kind: {dict(r['denial'])}")
    print(f"- Bash: failed-then-retried with identical shape within 3 calls: {s['bash_retry_same_shape']}")
    print(f"- inline scripts in Bash (python -c / heredoc etc.): {s['bash_inline_scripts']}; script files written: "
          f"{s['write_script_files']} (to /tmp or scratchpad: {s['write_throwaway_scripts']})")
    print(f"- near-duplicate scripts (Jaccard>=0.6 on identifier sets, >=15 tokens): {s['scripts_considered']} considered; "
          f"clusters spanning >=2 sessions: {s['script_clusters_multi_session']} ({s['scripts_in_multi_session_clusters']} scripts); "
          f">=3 sessions: {s['script_clusters_3plus_sessions']}")
    print(f"- largest near-duplicate script clusters (distinct sessions): {r['top_clusters']}")
    print("\n| Day | grep | rg | find | fd |\n|---|---|---|---|---|")
    for wk in sorted(r["weekly"]):
        c = r["weekly"][wk]
        if not any(c.values()):
            continue
        print(f"| {wk} | {c['grep']} | {c['rg']} | {c['find']} | {c['fd']} |")
    print("\n| Non-trivial pipeline shape (redacted) | distinct sessions |\n|---|---|")
    for sh, ss in sorted(r["pipe_sessions"].items(), key=lambda kv: -len(kv[1]))[:top]:
        print(f"| `{sh}` | {len(ss)} |")
    print("\n| Tool | calls | is_error | error % |\n|---|---|---|---|")
    for name, n in r["tool_calls"].most_common(top):
        e = r["tool_errors"][name]
        print(f"| {name} | {n} | {e} | {100 * e / n:.1f} |")
    print("\n| Bash command shape (redacted) | calls | distinct sessions |\n|---|---|---|")
    for sh, ss in sorted(r["shape_sessions"].items(), key=lambda kv: -len(kv[1]))[:top]:
        print(f"| `{sh}` | {r['shape_calls'][sh]} | {len(ss)} |")
    print("\n| Failing Bash shape | is_error count | retried same shape |\n|---|---|---|")
    for sh, n in [(k, v) for k, v in r["err_shapes"].most_common(top) if v >= 2]:
        print(f"| `{sh}` | {n} | {r['retry_shapes'][sh]} |")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
    ap.add_argument("--until", help="ignore entries with timestamp date after this (YYYY-MM-DD)")
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    main_files = sorted(glob.glob(os.path.join(a.root, "*", "*.jsonl")))
    sub_files = sorted(glob.glob(os.path.join(a.root, "*", "*", "subagents", "*.jsonl")))
    if not main_files:
        print(f"no transcripts under {a.root}", file=sys.stderr)
        return 66
    digest = hashlib.sha256("\n".join(main_files + sub_files).encode()).hexdigest()[:16]
    print(f"# Transcript mining (aggregate only)\n\nroot: `{a.root}`; main files: {len(main_files)}; "
          f"subagent files: {len(sub_files)}; until: {a.until or 'none'}; file-list sha256[:16]: {digest}")
    report("Main sessions", scan(main_files, a.until), a.top)
    report("Subagent sidechains", scan(sub_files, a.until), a.top)
    return 0


if __name__ == "__main__":
    sys.exit(main())
