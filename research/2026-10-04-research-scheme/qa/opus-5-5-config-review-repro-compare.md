# Compare: blind reproduction vs "## Same result"

Written after `verdict.md`. The only part of the run README I read was the `## Same result` section.

| Item in Same result | Match? | Why |
|---|---|---|
| Verdict: few changes needed | match | verdict.md: "already mostly Opus-5.5-shaped… no large rewrite… a targeted set of edits". |
| Top item S1: stop/keep-going rule | match | verdict.md row 1 (+ row 2) is my first item: replace "if uncertain, ask / if unclear, stop" with the Opus 5 scope text and the playbook FIG B stop rule. |
| Top item S2: "what waits on me" first in reports | match (lower rank) | verdict.md row 14 makes the same change to `information-report.md`. I ranked it 6th (optional), not in the top three. |
| Top item S3: resolve `information-report` vs learning-style conflict | not covered | I found no conflict. `~/.claude/settings.json` today has no `outputStyle` and `learning-output-style@claude-plugins-official: false`. Most likely the live settings file changed after 2026-10-06: it is not frozen by hash or copy. I did not check `output-styles.md` against the rule because the input showed no active style. |
| "The rest are low-priority skill edits or tests" | partly differ | My ranking puts two items above "low priority" that S1–S3 do not name: removing verification scaffolding (`engineering-discipline` §4 "Loop until verified", `verify` skill trigger) and damping subagent pushes (`grilling:26`, `improve-codebase-architecture:40`). The run may hold these as lower rows (its INDEX mentions S4–S8, S11–S12). If so, the difference is in ranking, not content. |
| Key claim: zero G1 and G5 hits | match | scan.tsv: G1 0, G5 0 (71 hits total, same as the run's scan-output count in INDEX). |
| Key claim: `verify` 7 of 30 skill calls | match | Up to the 2026-10-06T11:53:24+03:00 cutoff: 30 rows, `verify` 7. |
| Key claim: always-loaded lines 32 + 154 | match | `wc -l`: CLAUDE.md 32; rules/*.md 154 (11+91+15+21+8+8). |
| Key claim: the two places first-party sources disagree (S5, S6) | likely match, cannot confirm labels | I found two first-party disagreements that bear on a change: (a) review filtering: Opus 5 l.16 "report everything, filter later" vs playbook l.140 "List only problems you'd block the merge for"; (b) subagents checking work: Opus 5 l.74 "do not use subagents to verify" vs playbook FIG C "check each one's evidence" / decision-review's reviewer subagent. I also noted a third, weaker one: Opus 5 l.19 (consistent across 1M tokens) vs CC-BP l.23 (degrades as context fills). Same result does not say what S5 and S6 contain, so I cannot tell if they are (a) and (b). |
| May drift: counts, doc line numbers | as expected | Counts matched at the cutoff. The log sha256 prefix changed (log grew). Doc line numbers not compared (not given in Same result). |

## Outcome

**Same result, borderline.** Under A3.8 (verdict and key claims match, not wording):
- The verdict ("few changes needed") matches.
- All four key claims match. The disagreement claim matches as far as can be checked.
- Two of the three named top items (S1, S2) were reproduced.
- One top item (S3) was not. The cause is most likely input drift in the unfrozen `~/.claude/settings.json`, not a different reading of the same evidence.

If S3 counts as part of "the verdict", the outcome is **different** on that one item.

## Where the Reproduce section was not enough (gaps)

1. **`scripts/fetch-sources.sh` cannot write to a scratch folder.** It hard-codes `$run/sources` and `$run/fetch-log.md`, derived from its own location. Run as told, it writes into the run's own `sources/` and appends to its fetch-log, which the brief forbids. Workaround: copy the script to `/tmp/opus55-repro/scripts/`. The section should give an `-o`/log option or say "copy the script first".
2. **Two URLs save to the same filename.** `code.claude.com/.../best-practices.md` and `platform.claude.com/.../agent-skills/best-practices.md` both save as `best-practices.md`. `fetch-url` without `-f` silently "saved" the second as the first (identical file), so the skill-authoring page was missing until re-fetched by hand. The run's INDEX names them `cc-best-practices.md` / `skill-authoring-best-practices.md`, but the Reproduce section doesn't say how.
3. **The playbook URL is not given.** "Then fetch the playbook URL the same way" — the URL is only in `sources/INDEX.md`, not in `urls.txt` or the section. The playbook is HTML; turning it into text with `bin/totext` is not stated.
4. **`~/.claude/settings.json` is not frozen.** No hash, copy, or date, unlike the log. The `outputStyle`/plugin state behind S3 cannot be recovered. This is the most likely cause of the one miss.
5. **The skill-usage log prefix cannot be checked.** The sha256 prefix covers the whole file, which has grown. A prefix of the rows up to the cutoff (or a frozen copy) would make it checkable. `skill-counts.sh` has no cutoff option, so the cutoff filter had to be written by hand (`jq select(.ts <= …)`).
6. **Step 4 "for each guidance point" has no fixed list.** Which guidance points count, and which of the playbook's or best-practices' many points to map, is left to the reproducer. The scan patterns G1–G9 are the only fixed list. The ranking of edits (what is "top") has no stated rule, which is where my ranking differed.
7. **Step 3 scope is large for a single pass.** About 4,700 SKILL.md lines, and it is unclear if `references/`, `PHASE-BOUNDARIES.md`, or `DESIGN-IT-TWICE.md` are in scope (the scan excludes `references/` but includes the others). I skipped 7 language-reference skills.
8. **Video in inputs but not in steps.** Step 1 lists the video download, but no step says what to do with it.
9. **The output format is underspecified.** "Write a table: guidance, config line, suggested change". The run's PROTOCOL also mentions check and decision columns (INTEGRATION.md format). The Reproduce section omits them.

## Blindness notes

- My session's system context already contained the user's **current** global rules (`~/.claude/CLAUDE.md`, `engineering-discipline.md`, `information-report.md`, `delegation.md`, `failure-evidence.md`, `git-workflow.md`), which are later than the commit. Their wording ("Make routine calls yourself… Stop and ask only when…", "If anything waits on me, that comes first.") matches my rows 1–2 and 14, and probably reflects this run's applied findings. I could not avoid seeing them. They may have biased rows 1, 2, 14. Opus 5 l.66 and playbook l.88–89 independently support the same text.
- `sources/INDEX.md` is not a URL list. Its "Main points" and "Backs rows S1…K7" columns summarise findings (e.g. which source lines back which row). I read all of it, as allowed. It hints at the run's row structure but not at row contents.
