# Completed staff work and the hand-back (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): military doctrine on delegation and staff work — completed staff work (1942), the military decision-making process and wargaming — as a model for how a subagent should hand back a finished product. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**The hand-back practices that are still doctrine are already in the config. New `adopt` rows: 0.** Confidence: **medium**.

What stayed, in primary text: a finished product the decision-maker approves or disapproves (1943 memo §2 [P]; FM 5-0 2024 ¶5-182 [P]); facts kept apart from assumptions (FM 5-0 2024 ¶3-21–3-23 [P]); five screening criteria and evaluation criteria fixed before comparison (¶3-32, ¶3-33, ¶5-74 [P]); the one-third/two-thirds rule as a guide (ADP 5-0 2019 ¶2-128 [P]; FM 5-0 2024 ¶1-118 and ¶7-7 [P]); wargaming as action-reaction-counteraction (¶5-118 [P]); confirmation briefs and backbriefs (¶5-184, ¶6-34, table 7-1 [P]); mission orders that state the result and the reason (ADP 6-0 2026 ¶1-71 [P]; FM 5-0 2024 ¶1-64 [P]). Five of those already sit in `delegation.md` and `information-report.md`, carried from `INTEGRATION.md` rows 1.1–1.5. The two that are not written as standing rules — a backbrief before an irreversible action, and a one-third cap on the parent's planning — are **skip** (see the table).

Why medium: the doctrine comparison rests on the 1943 transcription, FM 5-0 (2005 and 2024 C1), ADP 5-0 (2019) and ADP 6-0 (2026), all saved. Applying them to this config is inference. Assumption: a single-user Claude Code setup with occasional subagents, which is what the files show. What would change the verdict: a transcript of an agent taking an irreversible action without asking (row 6 becomes adopt), or a run where the parent spends the whole budget planning and the worker is left the scraps (row 7 becomes a test).

The 2005-only claims do not carry forward. FM 5-0 2024 has no occurrence of the phrase "completed staff work" [P: `rg` on the extract]. It does not say wargaming should get more time than any other step; ¶5-118 calls it time and personnel intensive and allows dropping it when time is short, and ¶5-119 gives a shorter method [P]. The one-fifth/four-fifths ratio in FM 5-0 2005 ¶1-102 is absent from the 2024 FM and from ADP 5-0 2019 [P: `rg`].

## Method

PROTOCOL.md written 2026-10-04T21:12:44+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 run's memo, leaflet, and FM 5-0 2005, and logged sha256. Fetched current doctrine with `bin/fetch-url`. armypubs.army.mil returned 503; the four Army PDFs are Wayback copies. `bin/totext` on each new PDF and on the leaflet.

**Selection.** Kept the 1943 memo, the 2005 FM (for what the earlier run cited), FM 5-0 2024 C1, ADP 5-0 2019, ADP 6-0 2026. ATP 5-0.1 was fetched and then dropped after the title page: it is *Army Design Methodology* (July 2015, Change 1, 18 September 2025) [P: `ARN45023-ATP_5-0.1-001-WEB-3.txt` lines 6, 35], so it is not an MDMP manual. GovLeaders and the Wolf leaflet are [S] for attribution only. FM 6-0, which FM 5-0 2024 ¶3-3 names as the home of staff-study format, was not fetched.

Config check, read-only, hashed in the fetch log: `dotclaude/config/rules/{delegation,information-report,engineering-discipline}.md`, `skills/writing-amazing-skills/SKILL.md`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no values copied). `rg` over rules, skills, and `~/.claude/CLAUDE.md` for the doctrine words is in the fetch log.

## Evidence

**The 1943 memo (the earliest full text this run holds).** First Canadian Army, 9 Aug 1943, Brig. G.E.R. Smith [P: `1943_completed_staff_work.htm` lines 68–73]. Completed staff work means the chief's remaining act is to approve or disapprove a finished action; details are worked out with other staff, not put to the chief piecemeal (§2, line 48). The staff officer advises what the chief ought to do and returns a single proposed action (§3, line 50). The useful memo is one the chief can sign and send (§4, line 52). A rough draft is allowed and must still be complete in substance (§5, line 54). The final test is whether the writer would sign it and stake a reputation on it; if not, take it back (§7, lines 62–66).

**Attribution of a 1942 original.** GovLeaders says Colonel Archer J. Lerch drafted it for the Provost Marshal General and that the *Army and Navy Journal* printed it on 29 January 1942 [S: `completed-staff-work.php` line 237]. The Wolf leaflet says "Colonel Archer L. Lerch in 1942" [S: `Leaf1673.txt` lines 30–32]. The 1942 issue was not obtained. The two pages disagree on the middle initial. Both are secondary.

**What the 2024/2019/2026 doctrine still says.**

- Approve the product. "The final action in plan and order development is the approval of the plan or order by the commander" [P: FM 5-0 2024 ¶5-182, `.txt` line 7046].
- Facts and assumptions are defined separately. A fact is verifiable; an assumption is accepted as true in the absence of facts, and it must be both likely and necessary [P: ¶3-21–3-23, lines 2825–2836]. Running estimates list facts, assumptions, and "conclusions and recommendations with associated risk" [P: ¶1-127, lines 1656–1662].
- Screening criteria, five: feasible, acceptable, suitable, distinguishable, complete [P: ¶3-32, lines 2914–2928; same five at ¶5-74, lines 5196–5210]. Evaluation criteria come after screening and have five elements: short title, definition, unit of measure, benchmark, formula [P: ¶3-33, lines 2930–2941].
- Time. Commanders use one-third of the time before execution for their own planning and leave two-thirds to subordinates, "as a guide" [P: ADP 5-0 ¶2-128, lines 2549–2553; FM 5-0 ¶1-118, lines 1574–1586]. At company level, "no more than one-third" [P: ¶7-7, lines 7899–7902]. The 2005 edition also offered a one-fifth/four-fifths ratio under parallel planning [P: FM 5-0 2005 ¶1-102, `.txt` lines 1671–1676]. That sentence is absent from the 2019 and 2024 texts [P: `rg`].
- Wargaming is "an action-reaction-counteraction method" and "provides the highest level of analysis" available with ordinary resources; it "is time and personnel intensive, so it may not be a feasible option in a time-constrained environment" [P: ¶5-118, lines 5964–5975]. When time is short, key leaders talk through the course of action instead [P: ¶5-119, lines 5978–5980]. The 2005 sentence that wargaming "should be allocated more time than any other step" [P: ¶3-151, lines 4946–4948] does not appear in the 2024 extract [P: `rg`].
- Confirmation brief: immediately after receiving the order, the subordinate restates intent, tasks, purposes, and how the tasks relate [P: note under ¶7-4, lines 7859–7864; also ¶5-184, lines 7052–7057]. Backbrief: leaders "verify that subordinates understand critical tasks" by a confirmation brief or a backbrief [P: ¶6-34, lines 7790–7792]. The sample company timeline schedules backbriefs before the order is treated as ready to execute [P: table 7-1, lines 7911–7913].
- Mission orders "emphasize to subordinates the results to be attained, not how they are to achieve them" [P: ADP 6-0 2026 ¶1-71, lines 910–915; FM 5-0 2024 ¶1-64, lines 1027–1034].
- Staff studies and decision papers are still how a staff presents a recommendation in a formal setting; FM 5-0 points to FM 6-0 for the format [P: ¶3-3, lines 2683–2687]. This run did not read FM 6-0, so the 2005 appendix (problem, recommendation, facts, assumptions, nonconcurrence) is not re-confirmed. "nonconcurrence" does not occur in the 2024 FM 5-0 extract [P: `rg`].

## Lessons (inference)

Each one applies a [P] or [S] claim above to agents. None of these is doctrine.

1. The part that matches a subagent hand-back is the 1943 test: one finished action the user can approve or disapprove (§2, §7), with facts and assumptions separated (FM 5-0 ¶3-21–3-23). That is what `delegation.md` already requires.
2. "Give the wargame more time than anything else" was a 2005 sentence. Current doctrine treats a full action-reaction-counteraction pass as the high end, and it allows a short talk-through when time is short (¶5-118, ¶5-119). A standing critic subagent is the expensive end of that scale.
3. The one-third rule is a guide for a chain of headquarters so the lower one can plan (¶1-118). The part that fits a brief is "state a budget." The fraction itself is not a measured constant for tokens.

## Fit with the user's config

`INTEGRATION.md` rows 1.1–1.6 were applied on 2026-10-04 to `delegation.md` (and 1.5 was skip). Those decisions are carried. Decision cells are empty for the user.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Brief slots: goal, scope, output format, budget, when to stop. | Mission orders state who/what/when/where/why and the purpose [P: FM 5-0 ¶1-64]. Criteria before comparison [P: ¶3-33]. | `delegation.md:5` "state the goal, what is in and out of scope, the output format, the budget (time, tool calls, spend), and when to stop." | skip — already applied, INTEGRATION 1.1 | 0 | |
| 2 | Readback before a long or costly launch: restate the question and what would answer it. | Confirmation brief, immediately after the order [P: FM 5-0 note under ¶7-4] | `delegation.md:6` "Readback before launch" for long or costly work, checked against the user's words. | skip — already applied, INTEGRATION 1.2 | 0 | |
| 3 | Hand-back opens with one outcome, and separates verified from unverified, facts from assumptions. | 1943 §2 and §7 [P]. Facts vs assumptions [P: ¶3-21–3-23] | `delegation.md:7` `Result: done \| partial \| blocked \| refused`, then verified / not verified, "facts kept apart from assumptions." | skip — already applied, INTEGRATION 1.3 and 1.4 | 0 | |
| 4 | One recommended action, stated first. | 1943 §3, a single proposed action [P] | `information-report.md:6` "Lead with the answer." Governs chat replies. | skip — INTEGRATION 1.5 | 0 | |
| 5 | The parent checks the artifact before relaying "done". | The chief approves the action itself, not a briefing about it [P: 1943 §2; FM 5-0 ¶5-182] | `delegation.md:8` "re-run the check or recount the numbers yourself… The report is a claim, not evidence." | skip — already applied, INTEGRATION 1.6 | 0 | |
| 6 | Before an irreversible action, backbrief: state the action and wait. | Backbrief as a check that critical tasks are understood [P: ¶6-34, table 7-1] | Not in `rules/*.md` (`rg` in the fetch log). `writing-amazing-skills/SKILL.md:23–25` "Every irreversible action hands back", and that file is `disable-model-invocation: true` (line 4). The same file says a rule with no transcript "legislates for a problem you do not have" (lines 27–29). | skip — the ask already lives in the skill-authoring stance, and a global line would be a rule with no transcript behind it | 0 | |
| 7 | Cap the parent's planning at one-third of the budget. | One-third/two-thirds as a guide [P: ADP 5-0 ¶2-128; FM 5-0 ¶1-118] | The budget slot is row 1. No fraction in the rules (`rg` for `one-third` found nothing). | skip — the budget slot is the piece that fits; the fraction is a guide for nested headquarters, and this run found no measurement of it for agents | 0 | |

Under the table, practices that do not belong in a rule loaded every session: a standing wargame or critic subagent (current doctrine already allows skipping it when time is short); parallel "staff estimates" from specialist agents (a way to run a hard comparison, not a missing line); a nonconcurrence block (present in the 2005 appendix the earlier run cited, absent from FM 5-0 2024, and the format's current home, FM 6-0, was not read); a ban on prescribing method in every brief (mission orders leave the method to the subordinate, and many tasks here *are* the method).

`~/.claude/CLAUDE.md` has no delegation, subagent, or hand-back wording (`rg` in the fetch log). `~/.claude/settings.json` keys include `permissions`, `hooks`, `statusLine`, `enabledPlugins`; `sandbox` is absent (`jq 'has("sandbox")'`). Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`. None of these hold a staff-work rule.

## Unverified / caveats

- [U] Which middle initial is Lerch's. GovLeaders says J [S]; the leaflet says L [S]. The 1942 *Army and Navy Journal* was not obtained, so the Lerch attribution and the 29 Jan 1942 date stay [S].
- [U] That the copied `FM-5-0-2005.pdf` is byte-identical to the elon.edu URL in the index. The paragraphs quoted from `FM-5-0-2005.txt` were read in that extract.
- [U] That the copied 1943 HTML and the GovLeaders page still match the live URLs. `fetch-url` skipped both because the basename was already present.
- [U] The staff-study and decision-paper format, and whether nonconcurrence survived there. FM 5-0 2024 ¶3-3 points to FM 6-0, which this run did not fetch. "nonconcurrence" is absent from the 2024 FM 5-0 extract.
- [U] Whether APD still marks ADP 5-0 (2019) and ADP 6-0 (2026) active. The search-result pages said so; the saved files are the PDFs, and their title pages carry those dates.
- The 1943 file is a web transcription. It is [P] for the words on that page, and [S] for fidelity to a 1943 original that was not scanned here.
- Army PDFs are Wayback copies after a 503 from armypubs.army.mil. Title pages and `pdfinfo` match the editions named above.
- The leaflet's oaktrust URL returned 403. The scan itself was read [S].
- `writing-amazing-skills` is the user's own stance about when to add a rule. Using it to justify row 6's skip is inference from that file, which is a primary for "what the config says" and a judgment when used as a reason to add nothing.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the five files named in `fetch-log.md` "Local copies" from `research/2026-10-03-hidden-gems/2026-10-03-completed-staff-work/sources/`, or fetch the URLs in `sources/INDEX.md` with `bin/fetch-url -o <run>/sources`. For the Army PDFs, a 503 means the Wayback copy is the expected result.
3. `bin/totext` on the PDFs. Confirm: 1943 §2 and §7; FM 5-0 2024 ¶1-64, ¶1-118, ¶3-21–3-33, ¶5-74, ¶5-118, ¶5-182–5-184, ¶6-34, ¶7-7; ADP 5-0 ¶2-128; ADP 6-0 ¶1-71.
4. Re-read `~/gitClones/dotclaude/config/rules/delegation.md` and `information-report.md`. Same result means: (a) the 1943 approve/disapprove test, facts vs assumptions, confirmation brief, and one-recommendation are already in those two files; (b) the 2005 "more time than any other step" and one-fifth/four-fifths lines are not in FM 5-0 2024; (c) zero new `adopt` rows, with rows 6 and 7 skipped. Wording can differ.

## Deviations

- Planned a direct armypubs download. Done: Wayback copies after HTTP 503 (fetch-log rows 1–4).
- Planned to re-fetch the 1943 page and GovLeaders to confirm the URL. `fetch-url` skipped both because the copied filenames matched. URLs are from the page crumb and from WebSearch.
- Planned ATP 5-0.1 only if it was still an MDMP manual. The title page says Army Design Methodology, so the body was not used.
- The oaktrust URL for L-1673 failed (403 / Wayback 404). The 2026-10-03 scan was kept and marked [S].
- FM 6-0 was not in the protocol. It became in scope when FM 5-0 ¶3-3 pointed staff-study format there. Not fetched; the format claim is unverified.
- WebSearch call times were logged in one batch at 2026-10-04T21:15:47+03:00 after the calls returned, not with a `date` stamp on each call.
- The first `fetch-url` attempt (21:15:56) failed with rc=127 because the binary was not on PATH after `cd`. No request was sent. The retry used the absolute path.

## Amendments

None.

## Relation to earlier runs

Corrects `../../2026-10-03-hidden-gems/2026-10-03-completed-staff-work/`: that run's MDMP, timing, and rehearsal cites were from FM 5-0 **2005** only, and it left FM 5-0 2022/2024 unread. This run read the 4 November 2024 edition with Change 1 (August 2025). The approve/disapprove test, the one-third guide, screening criteria, confirmation briefs, and backbriefs are still there. The 2005 lines that wargaming gets more time than any other step, and that parallel planning can reach a one-fifth/four-fifths split, are not in the current text. ATP 5-0.1 is Army design methodology, which that run had guessed and marked [U]. Agrees with `INTEGRATION.md` rows 1.1–1.6: those hand-back lessons are already in the config, and this run adds no further `adopt`.
