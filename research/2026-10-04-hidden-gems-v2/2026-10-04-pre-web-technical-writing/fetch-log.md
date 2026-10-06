# Fetch log

Protocol written 2026-10-04T22:20:01+03:00. Log opened with the copy below. Times from `date -Iseconds` in the same command as the action. Search-call times were not captured one by one; they are listed under Web searches.

## Local copies (reuse of the 2026-10-03 run)

Copied 2026-10-04T22:20:07+03:00 from `research/2026-10-03-hidden-gems/2026-10-03-pre-web-technical-writing/sources/` into this run's `sources/`. The old `INDEX.md` was copied and then removed from `sources/` the same minute (it is the old index, not a source). Its sha256 is the local-input row below.

| Time | Path | sha256 |
|---|---|---|
| 2026-10-04T22:20:07+03:00 | `bstj62-6-1891-macdonald-wwb-rationale.txt` | `0d12917019df81f7d8385e42ae4d3f79fabc8da67244d3fb4367dd883370969d` |
| 2026-10-04T22:20:07+03:00 | `bstj62-6-1909-gingrich-wwb-field-study.txt` | `b5c35908e1f0eb7e421bfd4ebc16b4dc503708629ddee303dc4cd7d1382b3ac6` |
| 2026-10-04T22:20:07+03:00 | `kincaid-1975-ucf.pdf` | `1ec0257cf793ac98db7af7d5ea8d658ec1e212c51a47977faee8d6c87c40c553` |
| 2026-10-04T22:20:07+03:00 | `Williams-Farkas-MinimalismReconsidered.pdf` | `0679e871eae034ca2976ce356899514d43efbd70e3a3797c2cc81f3e5b004151` |
| 2026-10-04T22:20:07+03:00 | `man-pages.7.html` | `8f7ee17bc8b6eb8fd22070e1e8d9b9589f7eb7d96c47fba973381cf2e5caae6f` |
| 2026-10-04T22:20:07+03:00 | `mdoc.7.html` | `a5b06d927f15215763ab1d592b442008442e9857854497419fe68b0ecb4232fb` |
| 2026-10-04T22:20:07+03:00 | `unix-1st-cat.1.html` | `d1f2b34d8e0ad29a7c7264c1ee170bd1d61ee9bfb3dfaae1cef7b62f2cacf5f7` |
| 2026-10-04T22:20:07+03:00 | `wwb.1.html` | `0e09a68205b0392c754ce347ecf6c3b5f7f1b7ed1208711632992122f7518a3d` |

## Web searches (tool: WebSearch)

Exact call times were not captured with `date -Iseconds`. Logged together at 2026-10-04T22:29:11+03:00. Every call was after the protocol timestamp. The first four returned before fetch start 2026-10-04T22:21:08+03:00. The rest returned before fetch end 2026-10-04T22:22:13+03:00.

| Query | Useful hits |
|---|---|
| `Carroll 1990 The Nurnberg Funnel Designing minimalist instruction PDF` | MIT Press catalog page (later 403). No legal full-text URL. A shadow-library page was in the results and was not fetched. |
| `Carroll Smith-Kerker Ford Mazur-Rimetz The Minimal Manual 1987 PDF Human-Computer Interaction` | `https://swcarpentry.github.io/swc-releases/2017.02/instructor-training/files/papers/carroll-minimal-manual-1987.pdf` |
| `IBM Developing Quality Technical Information task orientation completeness retrievability Hargis PDF` | InformIT store page for the 2004 IBM Press edition. A full-book URL whose path contained `z-liborg` was not fetched. |
| `van der Meij Carroll principles heuristics designing minimalist instruction PDF` | Ingenta and ERIC records (paywalled / abstract). No open PDF in the hits. |
| `"Principles and Heuristics for Designing Minimalist Instruction" van der Meij filetype:pdf` | MIT Press *Minimalism Beyond the Nurnberg Funnel* chapter-PDF links on the book page. A Virginia Tech thesis quotes the 1995 table; that thesis was not fetched. |
| `site:ibm.com/docs ibm style task-oriented writing completeness` | `https://www.ibm.com/docs/en/zos/3.1.0?topic=ins-developing-panel-help` |
| `"Nurnberg Funnel" Carroll archive.org OR site:psu.edu filetype:pdf` | PSU biography pages naming the 1990 book. No PDF. |
| `IBM Research Report 11637 Minimal Manual Carroll PDF site:ibm.com OR site:dominoweb.draco.res.ibm.com` | `https://research.ibm.com/publications/overview-of-minimalist-instruction` (HICSS 1990 abstract only; `linkPdf` null) |
| `Carroll "An overview of minimalist instruction" HICSS 1990 PDF` | IEEE record `10.1109/HICSS.1990.205259`. No open PDF in the hits. |
| `"IBM Style" "task-oriented" site:ibm.com/docs/en/ibm-style` | No results. |
| `"Developing panel help" OR "task topic" "brief imperative" IBM documentation writing guidelines` | Same z/OS topic as above. Slide decks were not fetched. |

## Web fetches

Command 2026-10-04T22:21:08+03:00 → 2026-10-04T22:22:13+03:00, `bin/fetch-url -o sources`.

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T22:21:08+03:00 | `https://swcarpentry.github.io/swc-releases/2017.02/instructor-training/files/papers/carroll-minimal-manual-1987.pdf` | fetch-url | saved `carroll-minimal-manual-1987.pdf` |
| 2 | 2026-10-04T22:21:08+03:00 | `https://mitpress.mit.edu/9780262031639/the-nurnberg-funnel/` | fetch-url | failed: direct 403, browser UA 403, Wayback 403 |
| 3 | 2026-10-04T22:21:08+03:00 | `https://www.ibm.com/docs/en/zos/3.1.0?topic=ins-developing-panel-help` | fetch-url | saved as `3.1.0` (basename of the path, query dropped). Renamed 2026-10-04T22:23:49+03:00 to `ibm-zos-developing-panel-help.html` |
| 4 | 2026-10-04T22:21:08+03:00 | `https://research.ibm.com/publications/overview-of-minimalist-instruction` | fetch-url | saved `overview-of-minimalist-instruction.html` |
| 5 | 2026-10-04T22:21:08+03:00 | `https://ieeexplore.ieee.org/document/205259` | fetch-url | failed: direct and browser UA empty; Wayback 418 |
| 6 | 2026-10-04T22:21:08+03:00 | `https://direct.mit.edu/books/edited-volume/2438/Minimalism-Beyond-the-Nurnberg-Funnel` | fetch-url | direct and browser UA 403; Wayback saved `Minimalism-Beyond-the-Nurnberg-Funnel.html` |
| 7 | 2026-10-04T22:21:08+03:00 | `https://www.informit.com/store/developing-quality-technical-information-a-handbook-9780131477490` | fetch-url | saved `developing-quality-technical-information-a-handbook-9780131477490.html` |
| 8 | 2026-10-04T22:21:08+03:00 | `https://archive.org/search.php?query=title%3A%22The+Nurnberg+Funnel%22` | fetch-url | saved `search.php` (page shell; no hit list in the file) |

Command 2026-10-04T22:22:51+03:00 → 2026-10-04T22:23:14+03:00.

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 9 | 2026-10-04T22:22:51+03:00 | `https://direct.mit.edu/books/edited-volume/chapter-pdf/2303441/9780262269933_cab.pdf` | fetch-url | failed: direct 403, browser UA 403, Wayback 404. This is the "Principles and Heuristics" chapter PDF linked from row 6 |
| 10 | 2026-10-04T22:22:51+03:00 | `https://www.informit.com/content/images/0131477498/samplechapter/0131477498_ch02.pdf` | fetch-url | saved `0131477498_ch02.pdf` (sample chapter linked from row 7) |
| 11 | 2026-10-04T22:22:51+03:00 | `https://archive.org/advancedsearch.php?q=title%3A%28Nurnberg+Funnel%29+AND+creator%3A%28Carroll%29&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&output=json` | fetch-url | saved `advancedsearch.php` (JSON, `numFound` 0) |

Not fetched, on purpose: any full-book file whose URL marked it as a shadow-library copy.

## Text extracts

| Time | Command | Result |
|---|---|---|
| 2026-10-04T22:20:16+03:00 → 2026-10-04T22:20:17+03:00 | `bin/totext` on `kincaid-1975-ucf.pdf` and `Williams-Farkas-MinimalismReconsidered.pdf` | wrote the matching `.txt` files |
| 2026-10-04T22:22:27+03:00 | `bin/totext` on `carroll-minimal-manual-1987.pdf` | wrote `carroll-minimal-manual-1987.txt` |
| 2026-10-04T22:23:24+03:00 | `bin/totext` on `0131477498_ch02.pdf` and on `3.1.0` | wrote `0131477498_ch02.txt`. `totext` rejected `3.1.0` (`unsupported type .0`). The HTML was read directly |

## Local inputs (read-only)

Hashed 2026-10-04T22:20:17+03:00 unless noted.

| Path | sha256 | Why |
|---|---|---|
| `research/2026-10-03-hidden-gems/2026-10-03-pre-web-technical-writing/README.md` | `e76a8ccbaab94620a4e2c3e9a6019bef0ad260de87a67320743b461c07704364` | the run this one redoes |
| `research/2026-10-03-hidden-gems/2026-10-03-pre-web-technical-writing/sources/INDEX.md` | `dec907d99ed922070d661f9456d4f1657072a4350acc1fd33839df565c294482` | old URLs |
| `research/2026-10-03-hidden-gems/INTEGRATION.md` | `6e5f96db63a741e4ca5058e0a951775481d32968062e761df1dd8e32d45cedfb` | cluster 2 decisions to carry |
| `research/CONTRACT.md` | `4d99836a2b48675e769b0a8a114f3a5210c01aab535d80ffb46858d0093fe30b` | contract |
| `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md` | `1cad625671f635be8467bbea778bf2010e8da42f9eb78b4011527dbbe45314ea` | the prompt |
| `research/2026-10-04-hidden-gems-v2/2026-10-04-completed-staff-work/README.md` | `3daae68c1d27e0cfa6fd5d1615f6d67b7c94a750a0635055027789d51488f2d3` | worked example |
| this run's `PROTOCOL.md` | `40e432cfd7fe089f46a3721f14d6ad2c7a4703be4855db7c7e97085727c7a2fc` | plan, not edited after |

Config check, read-only, hashed 2026-10-04T22:25:00+03:00.

| Path | sha256 | Why |
|---|---|---|
| `~/gitClones/dotclaude/config/rules/delegation.md` | `92306b15b1a478fdc7ea4c03d265094c0741d3e9e08f879e11296b1c02bd1987` | why-line |
| `~/gitClones/dotclaude/config/rules/engineering-discipline.md` | `76b32fe512368b1fe7269c3889ff390bcc3448af7d450971d02a656380e27d13` | "Don't assume" |
| `~/gitClones/dotclaude/config/rules/failure-evidence.md` | `49669d26ba132fc205dc50ac6c12e7facb2a5ce3a8721ed4494ba9ff2e58fd9a` | recovery step |
| `~/gitClones/dotclaude/config/rules/git-workflow.md` | `f7636ab04b17950eacaae3c796b8462a5db82ec6260f84d386fb0b190627073b` | no why-line |
| `~/gitClones/dotclaude/config/rules/information-report.md` | `54484ea2d18dee5baeb87fae6a5ca7acee40c94b2adae7b4eb91b45723844e58` | brevity and scope |
| `~/gitClones/dotclaude/config/rules/single-source-of-truth.md` | `e9418fa2a1dc94490c69327a6bf9771ed46d6008e32d3e73b058073966a83fb7` | one home |
| `~/.claude/CLAUDE.md` | `bdf44cceaef6dce955e76202676f9a3dc3d965e54c094ab584d4b820046a9aea` | global instructions |
| `~/gitClones/dotclaude/config/hooks/feedback-surface.sh` | `b1088d6f2a59d849a115d7a8136d9c5a90279dcb04c5aa1a74059807cbd6548e` | hook output length |
| `~/gitClones/dotclaude/config/hooks/skill-telemetry.sh` | `da1c6e1a6febe7dd1586db048fe1e3fb46fc14af8fbc775df5dd54a85652ef04` | use log, not an eval |
| `~/gitClones/dotclaude/config/skills/writing-amazing-skills/SKILL.md` | `ec6035e7e9b6a52527c4ab9cc8992ff29021bf752873223111e9544f867953c6` | when to add a rule |

`jq -r 'keys[]'` and `jq 'has("sandbox")'` on `~/.claude/settings.json` at 2026-10-04T22:25:00+03:00. Keys only. No values copied. `sandbox` is absent. Hook command paths only: `skill-telemetry.sh`, `feedback-surface.sh`, `statusline.sh`, and `codegraph`.

`rg` at 2026-10-04T22:25:00+03:00:

- `rg -n -i 'why|because|reason' ~/gitClones/dotclaude/config/rules`
- `rg -c -i 'why|because' ~/gitClones/dotclaude/config/rules` — hits only in `delegation.md`, `single-source-of-truth.md`, `engineering-discipline.md`
- `rg -n -i 'flesch|readability|grade level' ~/gitClones/dotclaude/config ~/.claude/CLAUDE.md` — two incidental uses of the word "readability", no formula
- `rg -l -i 'if .+ fails|error recovery|when this fails' ~/gitClones/dotclaude/config/skills --glob SKILL.md` — `verify/SKILL.md` and `cli-engineering/shell-script-review/SKILL.md`

Skill descriptions, 2026-10-04T22:26:21+03:00: all 49 `SKILL.md` files under `~/gitClones/dotclaude/config/skills` (recursive). 16 have `disable-model-invocation: true`. Of the other 33, none lack `when` / `before` / `use to` / `use for` / `load before` in the description. A first pass the same hour used a non-recursive glob and counted 29; the 49 is the recount.
