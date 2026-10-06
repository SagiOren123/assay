# Fetch log

Protocol written 2026-10-04T22:20:36+03:00. Log opened: 2026-10-04T22:20:40+03:00

Times from `date -Iseconds` in the same command as the action.

## Local copies (reuse of the 2026-10-03 run)

| Time | Path | sha256 |
|---|---|---|
| 2026-10-04T22:20:40+03:00 | `research/2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/sources/ED284181.pdf` copied to `sources/ED284181.pdf` | `6da9fdb19b58a257324feec6cb5f2f0012b949f76c951849976bea1060fe2026` |
| 2026-10-04T22:20:40+03:00 | `research/2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/sources/cognitive-apprenticeship.pdf` copied to `sources/cognitive-apprenticeship.pdf` | `10ebc3584bb5c8aafa4eff05fe1b6f348c7d8d9a0576dc768e5d44bacaea2216` |
| 2026-10-04T22:20:40+03:00 | `research/2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/sources/kalyuga-ayres-chandler-sweller-2003-expertise-reversal.pdf` copied to `sources/kalyuga-ayres-chandler-sweller-2003-expertise-reversal.pdf` | `9193a7a32b5a7fd6343de9b2dcbfd4d8620691404ac20e891338bdd7756353fd` |
| 2026-10-04T22:20:40+03:00 | `research/2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/sources/claude-4-best-practices.html` copied to `sources/claude-4-best-practices.html` | `a9a40906b642fa18ff44464fa5121b9ce12a5130e97c6cb6d3cc4298140e645c` |
| 2026-10-04T22:20:40+03:00 | `research/2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/sources/18719.html` copied to `sources/18719.html` | `e85edf362efe94571121db3c8786b1438c71946da3a971083bbc82e36bf96c44` |

## Web searches (tool: WebSearch)

Logged together at 2026-10-04T22:21:39+03:00, after the calls returned. Exact per-call times were not captured with `date -Iseconds`.

| Query | Useful hits |
|---|---|
| `Collins Brown Newman 1989 Cognitive Apprenticeship Teaching the Crafts of Reading Writing and Mathematics PDF` | ResearchGate request-only; Taylor & Francis chapter page; METU OCW `Collins%20report.pdf` is Technical Report 403, January 1987, not the 1989 chapter; ERIC ED284181; IDEALS item 18043 (1987) |
| `Collins Kapur Cognitive apprenticeship Cambridge Handbook of the Learning Sciences PDF` | Cambridge 2014 ch. 6 and 2022 ch. 8 (publisher pages, PDF behind access); METU OCW `Collins.pdf` (handbook chapter text); 2014 front matter only at assets.cambridge.org |
| `Renkl Atkinson Maier Staley 2002 From example study to problem solving PDF` | http://www.davidlewisphd.com/courses/EDD8121/readings/2002-Renkl_et_al.pdf ; Taylor & Francis abstract |
| `Sweller Cooper 1985 The use of worked examples as a substitute for problem solving PDF` | https://onderwijs.felienne.nl/vakdidactiek/materiaal/sweller_worked_examples.pdf ; Taylor & Francis abstract |
| `"Teaching the Crafts of Reading, Writing, and Mathematics" filetype:pdf Collins Brown Newman` | No open PDF of the 1989 chapter. DTIC ADA178530 is a November 1986 draft of the same title as the 1987 report. ResearchGate still request-only. |
| `site:archive.org Knowing Learning and Instruction Essays in Honor of Robert Glaser Collins` | No Archive copy of the Resnick volume in the results. |

## Web fetches

Event times were captured with `date -Iseconds` in the fetch commands. This section was appended at 2026-10-04T22:29:11+03:00.

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T22:21:39+03:00 → 2026-10-04T22:21:43+03:00 | https://ocw.metu.edu.tr/pluginfile.php/9108/mod_resource/content/1/Collins.pdf | fetch-url direct | rc=0 saved `sources/Collins.pdf` sha256 `c574a1edc52fafe3b7d5230ba4fac95b98492c391ec5bde3e7b75ceb6398ae30` |
| 2 | 2026-10-04T22:21:39+03:00 → 2026-10-04T22:21:52+03:00 | http://www.davidlewisphd.com/courses/EDD8121/readings/2002-Renkl_et_al.pdf | fetch-url direct | rc=0 saved `sources/2002-Renkl_et_al.pdf` sha256 `33ec24d9e8fef5fe183622ab68e8d0f9ccd33b1b8d734af09b5fa8557344e3ee` |
| 3 | 2026-10-04T22:21:39+03:00 → 2026-10-04T22:21:40+03:00 | https://onderwijs.felienne.nl/vakdidactiek/materiaal/sweller_worked_examples.pdf | fetch-url direct | rc=0 saved `sources/sweller_worked_examples.pdf` sha256 `1b7a8e3761a5fbe75abe9c242ac612edb44ac02f36f61aa4bdd3b9d2d6d17ae5` |
| 4 | 2026-10-04T22:23:30+03:00 → 2026-10-04T22:23:31+03:00 | https://www.taylorfrancis.com/chapters/edit/10.4324/9781315044408-14/cognitive-apprenticeship-teaching-crafts-reading-writing-mathematics-allan-collins-john-seely-brown-susan-newman | fetch-url direct | rc=0 saved an HTML product page, not the chapter PDF. `sources/cognitive-apprenticeship-teaching-crafts-reading-writing-mathematics-allan-collins-john-seely-brown-susan-newman.html` sha256 `5ac82fd4abc0f3e3891c094583e9f1c1c8d4a3b763cbe6d7b97abffc24adb995`. Embedded JSON has `isFree` false. |
| 5 | 2026-10-04T22:23:31+03:00 → 2026-10-04T22:24:22+03:00 | https://assets.cambridge.org/97811070/33252/frontmatter/9781107033252_frontmatter.pdf | fetch-url direct | rc=0 saved `sources/9781107033252_frontmatter.pdf` sha256 `ac371cd1457ec6ccd30ee5da53a720e193117398e4acd189dda8fd3850d82b5c` |

ResearchGate was not fetched. The search result said the full text is request-only.

## Text extracts

| Time | Command | Result |
|---|---|---|
| 2026-10-04T22:22:06+03:00 | `bin/totext` on the copied PDFs and HTML, plus Collins.pdf, 2002-Renkl_et_al.pdf, sweller_worked_examples.pdf | wrote the matching `.txt` files |
| 2026-10-04T22:25:22+03:00 | `bin/totext` on `9781107033252_frontmatter.pdf` | wrote `9781107033252_frontmatter.txt` |

## Local inputs (read-only)

Hashed 2026-10-04T22:29:11+03:00. `~/.claude/skills/py-rules/SKILL.md` is byte-identical to the dotclaude path (`cmp`).

| Path | sha256 | Why |
|---|---|---|
| `research/2026-10-04-scaffold-fading-py-rules/README.md` | `9f947ba53a4b83a630438dbac6eb050e9771940f66d96139eb089f8b7a85b9bf` | sibling trial verdict; not rerun |
| `~/gitClones/dotclaude/config/rules/delegation.md` | `92306b15b1a478fdc7ea4c03d265094c0741d3e9e08f879e11296b1c02bd1987` | reason line |
| `~/gitClones/dotclaude/config/rules/engineering-discipline.md` | `76b32fe512368b1fe7269c3889ff390bcc3448af7d450971d02a656380e27d13` | the one "because" hit |
| `~/gitClones/dotclaude/config/rules/single-source-of-truth.md` | `e9418fa2a1dc94490c69327a6bf9771ed46d6008e32d3e73b058073966a83fb7` | "say why" |
| `~/gitClones/dotclaude/config/rules/failure-evidence.md` | `49669d26ba132fc205dc50ac6c12e7facb2a5ce3a8721ed4494ba9ff2e58fd9a` | read; not a new row |
| `~/gitClones/dotclaude/config/skills/python-engineering/py-rules/SKILL.md` | `b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553` | the skill the sibling trial faded |
| `~/gitClones/dotclaude/config/skills/writing-amazing-skills/SKILL.md` | `ec6035e7e9b6a52527c4ab9cc8992ff29021bf752873223111e9544f867953c6` | transcript before a rule |
| `~/gitClones/dotclaude/config/hooks/feedback-surface.sh` | `b1088d6f2a59d849a115d7a8136d9c5a90279dcb04c5aa1a74059807cbd6548e` | no fade or eval match |
| `~/gitClones/dotclaude/config/hooks/skill-telemetry.sh` | `da1c6e1a6febe7dd1586db048fe1e3fb46fc14af8fbc775df5dd54a85652ef04` | logs skill use; not an eval |
| `~/.claude/CLAUDE.md` | `bdf44cceaef6dce955e76202676f9a3dc3d965e54c094ab584d4b820046a9aea` | no why, fade, or example match |
| `~/.claude/settings.json` | `ff70d2da934f313ee0320a138353c3abdfb83c56499eaa476e2aea663da12318` | `jq` keys only; no values copied |

Searches over the config (tool: rg), and `jq` for settings keys:

- `rg -n -i 'why|because' ~/gitClones/dotclaude/config/rules`
- `rg -n -i 'fade|scaffold|worked example|eval' ~/gitClones/dotclaude/config/rules`
- `rg -n -i 'why|because|fade|scaffold|example|eval' ~/.claude/CLAUDE.md`
- `rg -n -i 'fade|scaffold|worked.example|regression|eval set|model upgrade' ~/gitClones/dotclaude/config/rules ~/gitClones/dotclaude/config/hooks ~/.claude/CLAUDE.md`
- `rg -n '```' ~/gitClones/dotclaude/config/skills/python-engineering/py-rules/SKILL.md` (no hits)
- `jq -r 'keys[]' ~/.claude/settings.json` and `jq 'has("sandbox")'` (false)
