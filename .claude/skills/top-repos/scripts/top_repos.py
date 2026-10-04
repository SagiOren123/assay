#!/usr/bin/env python3
"""Track every GitHub repo at or above a star floor, and the user's review verdict on each.

Data (all under stars/, relative to the project root):
  top.tsv      fetched list, overwritten by `fetch`
  reviews.tsv  verdicts, written only by `review`
  topics.txt   discovery topics, seeded by `seed-topics`, then hand-edited
  starred.tsv  the user's stars (owned by the update-stars skill; read here)
Render: TOP_REPOS.md (never hand-edit).
"""

import argparse
import csv
import json
import subprocess
import sys
import time
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from pathlib import Path

VERSION = "1.0.0"
ROOT = Path(__file__).resolve().parents[4]
STARS = ROOT / "stars"
TOP_TSV = STARS / "top.tsv"
REVIEWS_TSV = STARS / "reviews.tsv"
TOPICS_TXT = STARS / "topics.txt"
STARRED_TSV = STARS / "starred.tsv"
TOP_MD = ROOT / "TOP_REPOS.md"

SEARCH_CAP = 1000  # GitHub search returns at most this many results per query, silently.
SEARCH_PAUSE_S = 2.2  # Search API: 30 requests/min when authenticated.
DESC_MAX = 115
TOP_FIELDS = ["repo", "stars", "language", "topics", "description", "archived", "fetched"]
REVIEW_FIELDS = ["repo", "verdict", "date", "note"]


class Verdict(StrEnum):
    UNREVIEWED = "unreviewed"
    SKIP = "skip"
    REFERENCE = "reference"
    TRIAL = "trial"


@dataclass(frozen=True, slots=True)
class Repo:
    name: str
    stars: int
    language: str
    topics: tuple[str, ...]
    description: str
    archived: bool


@dataclass(frozen=True, slots=True)
class Review:
    verdict: Verdict
    date: str
    note: str


def today_iso() -> str:
    return datetime.now().astimezone().date().isoformat()


def log(msg: str) -> None:
    print(f"top_repos: {msg}", file=sys.stderr)


# ---------- GitHub boundary ----------


def gh_json(*args: str) -> object:
    proc = subprocess.run(["gh", "api", *args], capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise SystemExit(f"top_repos: gh api {' '.join(args)} failed:\n{proc.stderr.strip()}")
    result: object = json.loads(proc.stdout)
    return result


def as_dict(value: object, what: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise SystemExit(f"top_repos: expected object for {what}, got {type(value).__name__}")
    return {str(k): v for k, v in value.items()}


def clean_desc(raw: object) -> str:
    text = " ".join(raw.split()) if isinstance(raw, str) else ""
    return text if len(text) <= DESC_MAX else text[:DESC_MAX] + "…"


def parse_repo(item: object) -> Repo:
    d = as_dict(item, "search item")
    name, stars = d.get("full_name"), d.get("stargazers_count")
    if not isinstance(name, str) or not isinstance(stars, int):
        raise SystemExit(f"top_repos: malformed search item: {d.get('full_name')!r}")
    topics = d.get("topics")
    language = d.get("language")
    return Repo(
        name=name,
        stars=stars,
        language=language if isinstance(language, str) else "",
        topics=tuple(t for t in topics if isinstance(t, str)) if isinstance(topics, list) else (),
        description=clean_desc(d.get("description")),
        archived=d.get("archived") is True,
    )


def search(query: str, page: int, per_page: int) -> tuple[int, list[Repo]]:
    time.sleep(SEARCH_PAUSE_S)
    for attempt in range(3):
        body = as_dict(
            gh_json(
                "-X",
                "GET",
                "search/repositories",
                "-f",
                f"q={query}",
                "-f",
                "sort=stars",
                "-f",
                "order=desc",
                "-f",
                f"per_page={per_page}",
                "-f",
                f"page={page}",
            ),
            "search response",
        )
        if body.get("incomplete_results") is not True:
            total, items = body.get("total_count"), body.get("items")
            if not isinstance(total, int) or not isinstance(items, list):
                raise SystemExit(f"top_repos: malformed search response for {query!r}")
            return total, [parse_repo(i) for i in items]
        log(f"incomplete results for {query!r} page {page}, retry {attempt + 1}")
        time.sleep(5)
    raise SystemExit(f"top_repos: search kept returning incomplete results: {query!r}")


def slices(lo: int, hi: int, *, open_top: bool = True) -> Iterable[tuple[str, int]]:
    """Yield (query, total) star ranges, each small enough to page fully under SEARCH_CAP.

    The topmost slice is open-ended (`stars:>=lo`): the leaders gain stars between the
    probe and the page fetch, and a closed bound at the probed max would drop them.
    """
    query = f"stars:>={lo}" if open_top else f"stars:{lo}..{hi}"
    total, _ = search(query, 1, 1)
    if total <= SEARCH_CAP or lo == hi:
        if total > SEARCH_CAP:
            log(f"{query} has {total} repos at a single star count; only {SEARCH_CAP} reachable")
        yield query, total
        return
    mid = (lo + hi) // 2
    yield from slices(lo, mid, open_top=False)
    yield from slices(mid + 1, hi, open_top=open_top)


# ---------- TSV files ----------


def read_tsv(path: Path) -> list[dict[str, str]]:
    try:
        with path.open(newline="") as f:
            return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE, quotechar=None))
    except FileNotFoundError:
        return []


def write_tsv(path: Path, fields: list[str], rows: Iterable[dict[str, str]]) -> None:
    # Plain TSV: no quoting; fields are whitespace-collapsed so tabs/newlines never occur.
    tmp = path.with_suffix(".tmp")
    try:
        with tmp.open("w", newline="") as f:
            w = csv.DictWriter(f, fields, delimiter="\t", quoting=csv.QUOTE_NONE, quotechar=None, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    tmp.replace(path)


def load_top() -> list[Repo]:
    return [
        Repo(
            name=r["repo"],
            stars=int(r["stars"]),
            language=r["language"],
            topics=tuple(t for t in r["topics"].split(",") if t),
            description=r["description"],
            archived=r["archived"] == "yes",
        )
        for r in read_tsv(TOP_TSV)
    ]


def load_reviews() -> dict[str, Review]:
    return {r["repo"].lower(): Review(Verdict(r["verdict"]), r["date"], r["note"]) for r in read_tsv(REVIEWS_TSV)}


def load_starred() -> set[str]:
    return {r["repo"].lower() for r in read_tsv(STARRED_TSV)}


def load_topics() -> set[str]:
    try:
        lines = TOPICS_TXT.read_text().splitlines()
    except FileNotFoundError:
        return set()
    return {s for line in lines if (s := line.split("#", 1)[0].strip())}


# ---------- discovery rule ----------


def is_relevant(repo: Repo, topics: set[str]) -> bool:
    """Decide whether an unstarred repo belongs in the Discovery section.

    Any-topic match: one shared topic is enough. Tune breadth by editing stars/topics.txt.
    """
    return not topics.isdisjoint(repo.topics)


# ---------- commands ----------


def cmd_fetch(args: argparse.Namespace) -> None:
    floor: int = args.min_stars
    total, top = search(f"stars:>={floor}", 1, 1)
    if not top:
        raise SystemExit(f"top_repos: no repos with >= {floor} stars")
    log(f"{total} repos with >= {floor} stars (max {top[0].stars}); slicing to <= {SEARCH_CAP} each")
    plan = list(slices(floor, top[0].stars))
    log(f"{len(plan)} slices, sum {sum(t for _, t in plan)}")
    repos: dict[str, Repo] = {}
    for query, n in plan:
        pages = min(n, SEARCH_CAP) // 100 + (1 if min(n, SEARCH_CAP) % 100 else 0)
        for page in range(1, pages + 1):
            _, items = search(query, page, 100)
            repos.update((r.name.lower(), r) for r in items)
        log(f"{query}: {n} → collected {len(repos)} so far")
    if len(repos) != total:
        log(f"WARNING: collected {len(repos)} unique repos, search reported {total} (counts drift while paging)")
    today = today_iso()
    rows = sorted(repos.values(), key=lambda r: (-r.stars, r.name.lower()))
    write_tsv(
        TOP_TSV,
        TOP_FIELDS,
        (
            {
                "repo": r.name,
                "stars": str(r.stars),
                "language": r.language,
                "topics": ",".join(r.topics),
                "description": r.description,
                "archived": "yes" if r.archived else "no",
                "fetched": today,
            }
            for r in rows
        ),
    )
    log(f"wrote {len(rows)} rows to {TOP_TSV.relative_to(ROOT)}")


def cmd_seed_topics(args: argparse.Namespace) -> None:
    if TOPICS_TXT.exists() and not args.force:
        raise SystemExit(f"top_repos: {TOPICS_TXT.relative_to(ROOT)} exists; it is hand-edited now (use --force)")
    proc = subprocess.run(
        ["gh", "api", "user/starred", "--paginate", "--jq", ".[].topics[]"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise SystemExit(f"top_repos: gh api user/starred failed:\n{proc.stderr.strip()}")
    counts = Counter(proc.stdout.split())
    picked = [(t, n) for t, n in counts.most_common() if n >= args.min_count][: args.limit]
    TOPICS_TXT.write_text(
        "# Discovery topics: a repo's GitHub topics are matched against these.\n"
        "# Seeded from your stars' topics (count = how many stars carry it). Edit freely.\n"
        + "".join(f"{t}  # {n}\n" for t, n in picked)
    )
    log(f"wrote {len(picked)} topics to {TOPICS_TXT.relative_to(ROOT)}")


def row(r: Repo, starred: set[str], reviews: dict[str, Review]) -> str:
    rev = reviews.get(r.name.lower())
    verdict = rev.verdict if rev else Verdict.UNREVIEWED
    note = (rev.note if rev else "").replace("|", "\\|")
    desc = r.description.replace("|", "\\|")
    star = "⭐" if r.name.lower() in starred else ""
    arch = " (archived)" if r.archived else ""
    return (
        f"| {r.stars:,} | [{r.name}](https://github.com/{r.name}){arch} | {r.language} | {star} "
        f"| {verdict} | {note} | {desc} |"
    )


TABLE_HEAD = "| stars | repo | lang | starred | verdict | note | description |\n|--:|---|---|:-:|---|---|---|"


def render() -> None:
    top, reviews, starred, topics = load_top(), load_reviews(), load_starred(), load_topics()
    if not top:
        raise SystemExit(f"top_repos: {TOP_TSV.relative_to(ROOT)} is empty; run fetch first")
    discovery = sorted(
        (r for r in top if r.name.lower() not in starred and is_relevant(r, topics)),
        key=lambda r: (r.name.lower() in reviews, -r.stars),
    )
    n_starred = sum(r.name.lower() in starred for r in top)
    n_reviewed = sum(r.name.lower() in reviews for r in top)
    fetched = read_tsv(TOP_TSV)[0]["fetched"]
    lines = [
        "# Top GitHub repos",
        "",
        (
            "> Generated by `top_repos.py render` from `stars/top.tsv` + `stars/reviews.tsv`. Do not edit by hand;"
            " review with `top_repos.py review <repo> <verdict> [note]`."
        ),
        "",
        (
            f"**{len(top):,} repos ≥ {min(r.stars for r in top):,}★** · {n_starred} starred · {n_reviewed} reviewed"
            f" · fetched {fetched}. Star rank is a locator, not a ranking."
        ),
        "",
        f"## Discovery ({len(discovery)}, unstarred · matches `stars/topics.txt` · unreviewed first)",
        "",
        TABLE_HEAD,
        *(row(r, starred, reviews) for r in discovery),
        "",
        f"## All ({len(top):,})",
        "",
        TABLE_HEAD,
        *(row(r, starred, reviews) for r in top),
        "",
    ]
    TOP_MD.write_text("\n".join(lines))
    log(f"wrote {TOP_MD.relative_to(ROOT)}: {len(discovery)} discovery, {len(top)} total")


def cmd_render(_: argparse.Namespace) -> None:
    render()


def cmd_review(args: argparse.Namespace) -> None:
    verdict = Verdict(args.verdict)
    note: str = " ".join(args.note.split())
    known = {r.name.lower(): r.name for r in load_top()}
    name: str = known.get(args.repo.lower(), args.repo)
    if args.repo.lower() not in known:
        log(f"note: {args.repo} is not in {TOP_TSV.relative_to(ROOT)}; recording anyway")
    rows = [r for r in read_tsv(REVIEWS_TSV) if r["repo"].lower() != name.lower()]
    rows.append({"repo": name, "verdict": verdict, "date": today_iso(), "note": note})
    write_tsv(REVIEWS_TSV, REVIEW_FIELDS, sorted(rows, key=lambda r: r["repo"].lower()))
    log(f"{name} → {verdict}")
    render()


def main() -> None:
    p = argparse.ArgumentParser(
        prog="top_repos", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("-V", "--version", action="version", version=f"top_repos {VERSION}")
    sub = p.add_subparsers(required=True)

    f = sub.add_parser("fetch", help="fetch every repo with >= --min-stars into stars/top.tsv")
    f.add_argument("--min-stars", type=int, default=10_000)
    f.set_defaults(func=cmd_fetch)

    s = sub.add_parser("seed-topics", help="write stars/topics.txt from your starred repos' topics")
    s.add_argument("--limit", type=int, default=40)
    s.add_argument("--min-count", type=int, default=2)
    s.add_argument("--force", action="store_true", help="overwrite an existing topics.txt")
    s.set_defaults(func=cmd_seed_topics)

    r = sub.add_parser("render", help="write TOP_REPOS.md")
    r.set_defaults(func=cmd_render)

    v = sub.add_parser("review", help="record a verdict for a repo, then re-render")
    v.add_argument("repo", help="owner/name")
    v.add_argument("verdict", choices=[x.value for x in Verdict])
    v.add_argument("note", nargs="?", default="")
    v.set_defaults(func=cmd_review)

    args = p.parse_args()
    STARS.mkdir(exist_ok=True)
    args.func(args)


if __name__ == "__main__":
    main()
