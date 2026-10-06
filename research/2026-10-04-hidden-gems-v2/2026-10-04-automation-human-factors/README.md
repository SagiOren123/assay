# Human factors of automation (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): human factors of automation — Bainbridge's Ironies of Automation (1983), automation complacency, mode confusion, and Sheridan's levels of automation — and human-in-the-loop design for AI agents. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**The practices that have held from the 1950s–80s into the 2010s are already in this config, or they are a product status-bar label rather than a missing rule. New `adopt` rows: 0.** Confidence: **medium**.

What stayed, in primary text: do not give a person the job of watching reliable automation and taking over when it fails (Fitts 1951 [P]; Bainbridge 1983 [P]; NTSB HAR-19/03 [P]); unused manual skill decays, and the most reliable automation can need the most practice (Fitts [P]; Bainbridge [P]; BEA AF447 [P]); mode and targets have to stay visible, including changes the person did not command (Sarter & Woods, August 1993 [P]; NTSB AAR-14/01 [P]); complacency and automation bias show up in experts and are not removed by practice, instructions, or a second person (Parasuraman & Manzey 2010 [P], with Bainbridge's vigilance limit as the early pole [P]). Sheridan & Verplank 1978 Table 8.2 is a ten-step scale for one decision, with benefits and risks as the computer takes more of it [P]. Parasuraman & Manzey 2010 still treat level of automation as a factor in bias [P] and do not reprint that table.

Why medium: those claims rest on saved copies. Applying them to a coding agent is inference. Assumption: one user, `permissions.defaultMode` `auto`, and the status-line script read here. What would change the verdict: `defaultMode` no longer `auto` with routine approval prompts (row 4 becomes adopt), or a later status-line schema that includes permission mode while this script still omits it and the mode label is gone from the screen (row 5 becomes adopt).

## Method

PROTOCOL.md written 2026-10-04T22:08:07+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the eight PDFs from the 2026-10-03 run and ran `bin/totext`. The Bainbridge extract is the five-page Automatica article, so it was not re-fetched. Sheridan & Verplank 1978 was missing from that run. DTIC returned 403. The NTRS URL saved a 15-page OCR fragment that does not contain Table 8.2. The 186-page report was then saved from the Internet Archive. Claude Code's status-line and permission-mode docs were saved the same day.

**Selection.** Kept for [P] claims: Fitts 1951, Bainbridge 1983, Sheridan & Verplank 1978 (Archive copy), Sarter & Woods NASA CR-177617 (August 1993), the Lee & See preprint, Parasuraman & Manzey 2010, BEA's English AF447 report, NTSB AAR-14/01, NTSB HAR-19/03, and the two Claude Code docs. The NTRS fragment is kept only to show what that URL returned. Parasuraman, Sheridan & Wickens 2000 and the 1995 Sarter & Woods journal paper were not obtained. MIT lecture slides that paraphrase the ten levels were not used.

Config check, read-only, hashed in the fetch log: `delegation.md`, `failure-evidence.md`, `engineering-discipline.md`, `statusline.sh`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no allow-rule strings copied).

## Evidence

**Monitor, then take over, is a bad job.** Fitts (ed.) 1951: "men, on the whole, are poor monitors", and "great caution be exercised in assuming that men can successfully monitor complex automatic machines and 'take over' if the machine breaks down" [P: `Fitts_1951_ADB815893.txt` lines 1870–1878]. The same section says engineers should consider machines that monitor men. Bainbridge 1983: if the computer is faster and uses more dimensions than the person, the person can only judge decisions as "acceptable", and "The human monitor has been given an impossible task" [P: `Bainbridge_1983_Automatica.txt` lines 141–152]. It is "impossible for even a highly motivated human being to maintain effective visual attention towards a source of information on which very little happens, for more than about half an hour" [P: lines 115–119, her summary of Mackworth 1950]. "people can write down numbers without noticing what they are" [P: lines 128–131]. NTSB HAR-19/03: "When it comes to the human capacity to monitor an automation system for its failures, research findings are consistent—humans are very poor at this task" [P: `HAR1903.txt` lines 2650–2651]. The Tempe operator was on a phone; the ADS detected the pedestrian 5.6 seconds before impact; Uber lacked mechanisms for automation complacency [P: lines 269–274, 286–303].

**Skill decays when it is not used.** Fitts: a pilot who "relies too much on the auto-pilot may lose some of his skill in manual control" [P: lines 1849–1852]. Bainbridge: "physical skills deteriorate when they are not used", so a formerly experienced monitor "may now be an inexperienced one", and take-over is when something is already wrong [P: lines 45–49]. "the most successful automated systems, with rare need for manual intervention, which may need the greatest investment in human operator training" [P: lines 172–173]. BEA, AF447: contributing factors include "The absence of any training, at high altitude, in manual aeroplane handling" and poor management of the startle effect [P: `BEA_AF447_final_en.txt` lines 8382–8387]. When surprise removes the assumed ability to control and diagnose, the safety model is in "common failure mode" [P: lines 8350–8356].

**Failure and mode have to be obvious.** Bainbridge: automatic control can "camouflage" failure until it is beyond control; "automatic systems should fail obviously" [P: lines 154–164]. Raising the signal rate with fake failures makes the operator not trust the system [P: lines 174–176]. If the person must follow the computer's decisions, the computer has to decide "using methods and criteria, and at a rate, which the operator can follow" [P: lines 165–168]. Checks, except where a specific sequence is mandatory, belong "on the effects of actions" [P: lines 209–214]. That effects sentence is 1983 only in this run; no later primary here repeats it. Sarter & Woods, NASA CR-177617, August 1993 [P: title page, lines 1–24]: Wiener's three questions, "What is it doing? Why did it do that? What will it do next?" [P: lines 1311–1313]. Mode error is acting for one mode while the device is in another [P: lines 2554–2556]. "system status and behavior can change independent of immediate and direct pilot commands" [P: lines 2561–2562]. The same problems occurred "even with pilots who have relatively extensive glass cockpit experience" [P: lines 2598–2600]. Asiana 214: the autothrottle changed to HOLD, "a mode in which the A/T does not control airspeed", and "Neither the PF, the pilot monitoring (PM), nor the observer noted the change" [P: `AAR1401.txt` lines 564–567]. Monitoring failed from "expectancy, increased workload, fatigue, and automation reliance" [P: lines 583–584]. A contributing cause was automation complexity "inadequately described", which "increased the likelihood of mode error" [P: lines 752–759]. AF447: flight director indications "may led the crew to believe that their actions were appropriate, even though they were not", and there was no clear display of the airspeed inconsistencies the computers had identified [P: `BEA_AF447_final_en.txt` lines 8388–8400].

**Complacency and automation bias.** Parasuraman & Manzey 2010: complacency occurs under multiple-task load, in naive and expert participants, and "cannot be overcome with simple practice" [P: `Parasuraman_Manzey_2010.txt` lines 17–23]. Automation bias produces omission and commission errors, "cannot be prevented by training or instructions", and affects individuals and teams [P: lines 24–29]. "The presence of a second crewmember did not affect the strength of automation bias" [P: lines 934–935]. Accountability results "are not fully conclusive" [P: lines 901–903]. The first-failure effect: some studies find it, others do not; "the evidence for the first-failure effect is equivocal" [P: lines 310–347]. Bias "seems to depend on the LOA and the overall reliability of an aid" [P: lines 929–930].

**Levels are a scale for one decision step.** Sheridan & Verplank, 14 July 1978, Table 8.2, "Levels of automation in man-computer decision-making" for a single elemental decisive step [P: `DTIC_ADA057655.txt` lines 7470–7604; printed pages 8-17 to 8-19]. The ten descriptions in that table:

1. The human does the whole job up to the point of turning it over to the computer to implement.
2. The computer helps by determining the options.
3. The computer helps determine options and suggests one, which the human need not follow.
4. The computer selects the action and the human may or may not do it.
5. The computer selects the action and implements it if the human approves.
6. The computer selects the action and informs the human in plenty of time to stop it.
7. The computer does the whole job and necessarily tells the human what it did.
8. The computer does the whole job and tells the human what it did only if the human explicitly asks.
9. The computer does the whole job and tells the human what it did if the computer decides he should be told.
10. The computer does the whole job if it decides it should be done, and if so tells the human, if it decides he should be told.

A note under the table says other variations are possible, and that the human's original request may be unnecessary or ignored [P: lines 7601–7604]. The prose above the table: the levels run from the human doing everything to the computer doing everything, and "as more automation is introduced some benefits accrue, but concomitant risks are also incurred" [P: lines 7383–7390]. Parasuraman & Manzey 2010 cite Sheridan & Verplank 1978 as the root of supervisory control [P: line 43] and still use level of automation as a variable [P: line 929]. They do not reprint Table 8.2.

**Trust, one paper.** Lee & See, preprint headed "Human Factors (In press)": misuse is relying on automation in a way that violates critical assumptions; disuse is rejecting capable automation [P: `LeeSee2004.txt` lines 46–49]. Design list: "Design for appropriate trust not greater trust"; show past performance; show process by revealing intermediate results; show purpose; "Carefully evaluate any anthropomorphizing" [P: lines 1330–1340]. The four types (information acquisition, information analysis, decision selection, action implementation) are attributed to Parasuraman, Sheridan & Wickens 2000 [P for the attribution: lines 1038–1052]. That paper was not saved, so the four-type model stays [S].

## Lessons (inference)

Each one applies a [P] claim above to this config. None of these is a finding of the papers.

1. The part that matches a coding agent is Bainbridge's impossible real-time check (lines 141–152) and her checks on effects (lines 209–214): assurance sits on tests, diffs, and observed failures, which `failure-evidence.md` and `engineering-discipline.md` already require. A prompt on every command is the vigilance task she says fails (lines 115–131).
2. Table 8.2 is a choice about one decision step, not a single switch for the whole session (lines 7383–7390). This settings file has one `defaultMode`. Splitting "read freely, ask before irreversible actions" would reopen INTEGRATION row 4.1, which this run carries as skip.
3. Mode has to be perceptible when the person did not command the change (Sarter & Woods lines 2561–2562; Asiana HOLD, `AAR1401.txt` lines 564–567). The custom status line already prints model and branch. Permission mode is a product status-bar string, and the documented stdin has no permission-mode field.

## Fit with the user's config

`INTEGRATION.md` rows 1.4, 3.1, 3.2, and 4.1 are carried. Row 4.4 was "check the status line." Decision cells are empty for the user.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | On hand-back, separate what was verified from what was not, and facts from assumptions. | Show process through intermediate results; "Design for appropriate trust not greater trust" [P: `LeeSee2004.txt` lines 1330–1333]. Take-over otherwise happens "on the basis of minimum information" [P: Bainbridge lines 100–103]. | `delegation.md:7` "lists what was verified and what was not, with facts kept apart from assumptions." | skip — already applied, INTEGRATION 1.4 | 0 | |
| 2 | After a failure, report what was invoked, what was observed, and what is still unverified. Do not say it should work. | "automatic systems should fail obviously" [P: Bainbridge lines 163–164]. Camouflaged failure stays hidden until it is beyond control [P: lines 154–157]. | `failure-evidence.md:5–12` Failed / Observed / Unknown / Next. Line 12: "Do not claim done, fixed, or \"should work now\" without Observed evidence." | skip — INTEGRATION 3.1 | 0 | |
| 3 | Do not silently swallow an error or quietly work around a failed check. | Same Bainbridge sentences as row 2 [P: lines 154–164]. | `engineering-discipline.md:89` "Never silently swallow an error." | skip — INTEGRATION 3.2 | 0 | |
| 4 | Check effects, not each keystroke. Routine approval prompts train rubber-stamping. | Checks "on the effects of actions" [P: Bainbridge lines 209–214]. People can log values without noticing them [P: lines 128–131]. Fake failures erode trust [P: lines 174–176]. | `~/.claude/settings.json`: `permissions` keys are `allow` and `defaultMode`; `defaultMode` is `auto`; `allow` length 1; `deny` and `ask` are absent; `sandbox` is absent (`jq` in the fetch log). | skip — INTEGRATION 4.1; prompts are already rare | 0 | |
| 5 | Keep permission mode, model, and branch visible, including a change the person did not command. | Uncommanded mode change [P: Sarter & Woods lines 2561–2562]. Asiana HOLD went unnoticed [P: `AAR1401.txt` lines 564–567]. | `statusline.sh:4` reads `.model.display_name`; lines 25–28 and 85 print the model and the git branch. `rg -n -i permission` on that script: no hits. `statusline.md` lines 169–213 list `model.display_name` and do not list a permission-mode field. Line 145: the script re-runs when "The permission mode changes." Line 18: the status line "renders in its own row above the built-in footer badges and does not replace them." `permission-modes.md:130`: the status bar shows the active mode, including `⏵⏵ auto mode on`. | skip — model and branch are on the custom line; permission mode is the product status-bar label, and the documented stdin has no field to add. This is the INTEGRATION 4.4 check | 0 | |

Under the table, practices that do not belong in a rule loaded every session: keeping a manual skill by coding without the agent (Fitts lines 1849–1852, Bainbridge lines 172–173 and 209–216, BEA lines 8382–8383, an Asiana instructor calling manual flying a "big scare" [P: `AAR1401.txt` line 3634]); a second reviewer as a cure for automation bias, which Parasuraman & Manzey say it is not [P: lines 934–935]; a numeric cap on concurrent agents, which their multiple-task result does not specify [P: lines 17–19]; first-failure spot audits, which they call equivocal [P: lines 346–347]. `sandbox` is still unset; INTEGRATION row 4.2 already says test, and this run does not reopen it.

`~/.claude/CLAUDE.md` and the two hook scripts have no permission-mode, status-line, or sandbox wording (`rg` in the fetch log). Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`.

## Unverified / caveats

- [U] Whether the built-in mode label (`⏵⏵ auto mode on`) is actually on screen in this user's session. The docs say the custom status line does not replace footer badges [P: `statusline.md` line 18] and that the status bar shows the mode [P: `permission-modes.md` line 130]. They do not say the mode label is one of those badges. This run did not watch a session.
- [U] That the eight copied PDFs are byte-identical to the URLs in the index. They were not re-downloaded. The quoted lines were read in the extracts.
- [U] Mackworth 1950's data. The half-hour sentence is Bainbridge citing him [P: lines 115–119]. His report was not fetched.
- [U] The four automation types as Parasuraman, Sheridan & Wickens 2000 stated them. Lee & See attribute the list [P: lines 1038–1041]; the 2000 paper was not saved.
- [U] The 1995 Sarter & Woods journal paper. Claims here are from NASA CR-177617, August 1993.
- Lee & See is a preprint. Wording may differ from Human Factors 46(1).
- Sheridan levels 9 and 10 are quoted from a text layer of a scan. The sentences above are the legible ones; the note at lines 7601–7604 says the table does not exhaust the variants.
- The NTRS file `19790007441.pdf` is not the 186-page report. Table 8.2 is cited from `DTIC_ADA057655.pdf` only.
- BEA's file is the English report. The French text is the reference version. The 2026-10-03 index already noted a metadata subject that says "Interim Report n°3" against a final-report cover. This run did not re-check that metadata.
- The first-failure effect is not a settled practice [P: Parasuraman & Manzey lines 346–347].
- All mappings onto Claude Code are inference. None of the human-factors sources studies LLM agents.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the eight PDFs named in `fetch-log.md` from `research/2026-10-03-hidden-gems/2026-10-03-automation-human-factors/sources/`, or fetch the URLs in `sources/INDEX.md` with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`. For Sheridan, a DTIC 403 means the Archive URL is the expected result: `https://archive.org/download/DTIC_ADA057655/DTIC_ADA057655.pdf`.
3. `bin/totext` on the PDFs. Confirm: Fitts lines 1849–1852 and 1870–1878; Bainbridge lines 115–119, 141–152, 154–176, 209–214; Sheridan Table 8.2 at `DTIC_ADA057655.txt` lines 7470–7604; Sarter & Woods lines 1311–1313 and 2561–2562; Parasuraman & Manzey lines 17–29 and 934–935; HAR-19/03 lines 2650–2651; AAR-14/01 lines 564–567.
4. Re-read `delegation.md`, `failure-evidence.md`, `engineering-discipline.md`, `statusline.sh`, and `jq` keys of `~/.claude/settings.json`. Same result means: (a) rows 1–3 are already the text quoted above; (b) `defaultMode` is `auto` and `sandbox` is absent; (c) the status-line script prints model and git branch and does not read a permission mode; (d) zero new `adopt` rows. Wording can differ.

## Deviations

- Planned a Sheridan primary from NTRS, then DTIC. NTRS saved a 15-page fragment without Table 8.2. DTIC returned 403 (the public page was under maintenance). Done: the Internet Archive copy of ADA057655.
- The first NTRS and DTIC attempts ran with sandbox network and failed in about a second. Retried with full network. NTRS then saved the fragment; DTIC still failed.
- Planned to re-fetch Bainbridge only if the extract was weak. The extract is the Automatica article, five pages, so it was kept. Column interleave remains.
- Parasuraman, Sheridan & Wickens 2000 did not turn up as an open PDF in the levels search. Not fetched. The four types stay [S].
- Literature `rg` calls were not each stamped with `date -Iseconds`. They are listed as a group in the fetch log. WebSearch calls share one stamp, 2026-10-04T22:10:10+03:00.

## Amendments

None.

## Relation to earlier runs

Extends `../../2026-10-03-hidden-gems/2026-10-03-automation-human-factors/` by reading Sheridan & Verplank 1978 Table 8.2, which that run had marked [U] and written from memory. The 1978 wording is the ten sentences in Evidence, not the "computer offers no assistance / ignores the human" list. Sarter & Woods NASA CR-177617 is dated August 1993 in the saved title page; that run had left the year unrecorded. The monitor-and-takeover finding, skill decay, and mode error agree with that run's verdict. This run adds the config check: INTEGRATION rows 1.4, 3.1, 3.2, and 4.1 stay skip, row 4.4 is checked, and there are no new `adopt` rows.
