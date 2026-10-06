Written: 2026-10-04T21:12:44+03:00
# Protocol: completed staff work, MDMP, and the hand-back


Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Military doctrine on delegation and staff work. Completed staff work (1942), the military decision-making process and wargaming. A model for how a subagent should hand back a finished product. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder, plus the parent index table in `research/2026-10-04-hidden-gems-v2/README.md` when the run is done. Do not edit TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- If `research/2026-10-03-hidden-gems/INTEGRATION.md` already decided a lesson, carry that decision and say so. Do not re-litigate it.
- Judgments that apply doctrine to agents are labelled inference.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-completed-staff-work/sources/` (log path + sha256; record the exact URL in INDEX, looked up if the old INDEX says unknown):

1. `1943_completed_staff_work.htm` — First Canadian Army reissue, 9 Aug 1943, transcribed at regimentalrogue.com.
2. `completed-staff-work.php` — govleaders.org, "The Doctrine of Completed Staff Work".
3. `Leaf1673.pdf` — Wolf, Texas A&M leaflet L-1673 (attribution; secondary).
4. `FM-5-0-2005.pdf` (+ existing `.txt`) — HQDA FM 5-0, 20 Jan 2005.

Fetch with `bin/fetch-url -o <run>/sources/` to test what survived into current doctrine:

5. Current FM 5-0 (Planning and Orders Production; 2022 and/or the later edition on armypubs.army.mil).
6. ADP 5-0 (The Operations Process), current edition, for the 1/3–2/3 rule if FM 5-0 moved it.
7. ADP 6-0 (Mission Command), current edition, for mission orders ("what", not "how"). Look first in sibling `sources/` under `research/2026-10-03-hidden-gems/`; copy if present.
8. ATP 5-0.1 only if a current title page shows it is still an MDMP manual; otherwise record the title and drop it.
9. A 1942 primary for the memo if one is reachable (Army and Navy Journal, 29 Jan 1942, or a Provost Marshal General memorandum). If not, attribution stays [S].

Gap fillers only if the above fail: a DTIC or Army University PDF of the same edition, logged as a mirror.

## Search plan

- Typed canonical URLs first (`armypubs.army.mil`, `govleaders.org`, `regimentalrogue.com`). On block or 404: `bin/fetch-url` fallbacks, then one web search for an alternative copy of the same document; log the query verbatim with the tool.
- Local discovery after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for brief slots, hand-back, recommendation-first, facts vs assumptions, readback, wargame/critic, and time budget.

## Inclusion / exclusion

- Include: the 1943 memo text (and a 1942 original if obtained); FM 5-0 2005 as the detailed baseline; at least one post-2019 doctrine publication that states whether the same practices are still doctrine; local config files as primary for "what the config does now".
- Exclude: Wikipedia and blog posts as [P]; agent-analogue claims presented as doctrine; re-deciding lessons INTEGRATION.md already marked adopt/skip/applied.
- A practice "stayed solid" only if the same rule is in the 1942/43 memo or the 2005 manual and in a post-2019 primary. If the later edition was not obtained, say so and do not claim decades of stability.

## What the README must answer

Verdict up front: which practices are still doctrine, and how many config rows are worth `adopt` (may be zero, because several were applied on 2026-10-04). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Practices aimed at other audiences go in one line under the table.
