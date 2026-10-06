# Expert systems and the rule base (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): Expert systems of the 1970s–80s (MYCIN, XCON, Cyc). Why they failed (the knowledge-capture bottleneck, brittleness), and which lessons carry over to rules files, skills and agent memory. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Verdict

**The builders' papers do not say these three systems failed as a class. The practices that are still written down decades later are already in the config, except a one-line reason on a rule that lacks one. New `adopt` rows: 1.** Confidence: **medium**.

What the primaries say. MYCIN's blinded meningitis test beat the faculty mean, and the system was never put on the wards; the infectious-disease knowledge base was laid to rest in 1978 [P: `Chapter-31.txt` lines 149, 166–170; `Chapter-36.txt` lines 209–212]. XCON/R1 was in daily production use from January 1980, and in 1989 DEC estimated the configuration systems' net return at more than $40 million a year; the same authors say the rule base was never finished and that about 40–50% of the rules changed each year [P: `AAAI87-148.txt` lines 22, 43–44; `Barker-OConnor-1989-XCON-CACM.txt` lines 208–210, 441–442]. Cyc in 1995 was a continuing hand-built knowledge base, and in 2005 Cycorp was still describing how to acquire more of it [P: `Lenat-1995.txt` lines 11–16; `SS05-03-015.txt` lines 14–16, 34–36]. McCarthy's 1984 definition of brittleness — hard to extend past the designed scope, and usually unaware of that — is the primary for that word [P: `someneed.txt` lines 20–23].

What stayed, with a later primary. Knowledge capture stays the scarce step: Feigenbaum in 1977, Buchanan and Shortliffe in 1984, and Witbrock, Lenat, and the other Cycorp authors in 2005 [P]. Explicit control stays the documented fix for hidden rule order: Soloway, Bachant, and Jensen in 1987, and the CLIPS 6.4.2 guide of 16 January 2025 [P]. Scoping a statement to a context is in Lenat 1995; CLIPS modules are the 2025 control version of grouping rules [P]. Applying any of this to a six-file Claude Code setup is inference.

Why medium: those sentences were read in saved copies. The question's word "failed" does not fit XCON through 1989 or Cyc through 2005. Assumption: one person's Claude Code config, which is what the files show (six rule files, 149 lines). What would change the historical half: a builder's paper, after 1989, that the configuration systems were withdrawn because upkeep cost more than they returned. That paper was not obtained. It would not by itself add an `adopt` row: 149 lines is not a 6,200-rule base.

## Method

PROTOCOL.md written 2026-10-04T22:08:09+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the eleven PDFs from the 2026-10-03 run and hashed them. Looked up an exact URL for each (tool: WebSearch). Fetched one gap the copies do not cover: the 2005 Cycorp paper. `bin/totext` on every PDF. ACM's PDF for Barker and O'Connor, and the JAMA abstract page, returned 403; Wayback timed out. The JAMA original and a post-1989 XCON paper were not obtained.

**Selection.** Kept Feigenbaum 1977, MYCIN chapters 31 and 36, Bachant and McDermott 1984, Soloway et al. 1987, Barker and O'Connor 1989, Forgy's OPS5 manual, the CLIPS 6.4.2 guide, Lenat 1995, McCarthy 1984, and Witbrock et al. 2005. Dropped DENDRAL and PROSPECTOR as outside the question. Dropped blog and encyclopedia pages that say XCON was "quietly retired." Friedland et al. 2004, cited by the 2005 paper for brittleness, was not fetched. The book's contents PDF is context for the chapter numbers only.

Config check, read-only, hashed in the fetch log: the six files in `dotclaude/config/rules/`, `py-rules`, `retro`, `writing-amazing-skills`, both hooks, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no values copied).

## Evidence

**MYCIN was a lab result that was not deployed.** Ten meningitis cases, eight outside evaluators, blinded. MYCIN was acceptable on 52 of 80 ratings (65%). The five faculty specialists' mean was 55.5% (range 42.5% to 62.5%) [P: `Chapter-31.txt` lines 66–70, 133, 149, 166–170]. The table's count of cases where therapy failed to cover a treatable pathogen is 0 for MYCIN [P: line 149]. The chapter is an edited reprint of JAMA 242:1279–1282 (1979); the journal article was not fetched [P: lines 35–37]. Buchanan and Shortliffe: the plan to test MYCIN on the wards "was never undertaken. Instead the infectious disease knowledge base was laid to rest in 1978" despite "excellent decision-making performance" [P: `Chapter-36.txt` lines 209–212]. The extract prints "19784" because a footnote number is glued on.

**The bottleneck sentence is theirs, and it is about building the base, not about the meningitis scores.** Feigenbaum, 1977: performance "is primarily a consequence of the specialist's knowledge" and "only very secondarily related to the generality and power of the inference method"; "agents must be knowledge-rich, even if they are methods-poor" [P: `feigenbaum-1977-ijcai.txt` lines 188–193]. Meta-DENDRAL's motive included "recognition that the acquisition of domain knowledge was the bottleneck problem in the building of applications-oriented intelligent agents" [P: lines 478–481]. Buchanan and Shortliffe, 1984: "Knowledge acquisition is now seen as the critical bottleneck in building expert systems" [P: `Chapter-36.txt` lines 833–835]. Large bases "must be built incrementally" [P: lines 823–826].

**Explanation was a goal stack, and the rules were a poor window.** WHY "unwind[s] the goal stack": show the rule that asked for this datum [P: `Chapter-36.txt` lines 976–979]. The window "is narrow", and "the rules provided as explanations often mix strategy and tactics and thus are difficult to understand in isolation" [P: lines 1223–1226].

**XCON was a production system with a permanent editing job.** Bachant and McDermott, 1984: effort "devoted to adding knowledge to R1 has remained relatively constant at about four worker-years per year" [P: `Bachant-McDermott-1984-R1-Revisited.txt` lines 122–124]. The average conditional part has 6.1 elements [P: line 147]. October 1979: 750 rules; November 1983: about 3300 rules [P: lines 119, 152]. They had expected a maintenance mode of minor additions. "It is difficult now to believe R1 will ever be done; we expect it to continue to grow and evolve for as long as there is a configuration task" [P: lines 39–45]. A prediction that 90% to 95% of configurations had to be perfectly correct "turned out to be completely wrong", because people downstream did not demand more of R1 than of its human predecessors [P: lines 85–97]. Usefulness "continues to grow" [P: line 22].

Soloway, Bachant, and Jensen, 1987: about 6,200 rules, "approximately 50% change every year"; used "day in, day out" since January 1980; "there is no problem with XCON's performance", and it had become harder to change [P: `AAAI87-148.txt` lines 22, 43–44, 51–55]. As more programmers edit the base, "rules that are not appropriate become triggered". In OPS5, control "is either implicit, in the domain-independent conflict resolution strategies (e.g., recency), or it is explicit, but buried in rules themselves" [P: lines 33–45]. The usual way to cover a new device is to copy a similar rule and edit it, without being sure of each function's rationale; the base "turns into a rat's nest of special rules, tightly coupled rules" [P: lines 54–74]. RIME's response is to group rules into problem-solving methods and steps [P: lines 260, 294; the steps are named from line 153].

Barker, O'Connor, Bachant, and Soloway, 1989: "Some of the benefits are difficult to quantify, but overall the net return to Digital is estimated to be in excess of $40 million per year" for the configuration systems, not a line item labeled XCON alone [P: `Barker-OConnor-1989-XCON-CACM.txt` lines 208–211]. "Each year, about 40 percent of the rules in the configuration systems knowledge base change" [P: lines 441–442]. Development includes "a global nightly build which merges all validated rules" [P: lines 891–892]. Nothing in these three papers says the system was shut down.

**OPS5 hid order on purpose. CLIPS, in 2025, tells you not to.** Forgy, 1981: LEX and MEA discard instantiations that have already fired, then order by recency of working memory, then by specificity [P: `Forgy-1981-OPS5-manual.txt` lines 1784–1785, 1820–1836]. CLIPS 6.4.2, 16 January 2025, still implements lex and mea "to help in converting OPS5 programs", and says most programs should use the default strategy, depth [P: `bpg642.txt` lines 11, 1872, 2057–2060]. The usage note: an implicit strategy means "it's not possible to determine the programmer's original intent simply by looking at the code." Prefer salience and modules. If two rules have the same salience, are in the same module, and activate together, "the order in which they are executed should not matter" [P: lines 2017–2037].

**Cyc was the bet that a hand-built common-sense base would remove brittleness. In 2005 the bet was still open.** Lenat, 1995: a person-century since 1984; about 10^5 concepts; about 10^6 handcrafted axioms [P: `Lenat-1995.txt` lines 11–16]. Everyday assertions "are true only as a default" and "should be considered true only in certain contexts" [P: lines 67–70]. "There are dozens of general contexts in CYC" and hundreds of specialized ones [P: lines 156–160]. Certainty factors were dropped except where statistics are known [P: lines 130–132]. Witbrock et al., 2005: as of mid-2004, more than 2.2 million assertions about "more that 250,000 terms" (the paper's wording) [P: `SS05-03-015.txt` lines 34–36]. "More cost effective knowledge acquisitions must be found" [P: lines 14–16]. They expect acquisition to accelerate; one volunteer method had been deployed "in relatively small numbers" [P: lines 26–31]. They write that expert-system interest waned, "arguably in part because these systems were brittle", and cite Friedland et al. 2004 [P: lines 38–39]. That citation was not read.

**Brittleness, in McCarthy's words.** Expert systems lack common sense, which makes them "brittle": "difficult to extend beyond the scope originally contemplated by their designers, and they usually don't recognize their own limitations" [P: `someneed.txt` lines 20–23]. MYCIN's ontology "includes bacteria, symptoms, tests, possible sites of infection, antibiotics and treatments. Doctors, hospitals, illness and death are absent." It does not compare patients, so "it would therefore be difficult to modify MYCIN to learn from experience" [P: lines 57–66]. He also says MYCIN "does reasonably well without common sense, provided the user has common sense and understands the program's limitations" [P: the sentence begins at line 41].

## Lessons (inference)

Each one applies a [P] claim above to this config. None of these is a claim the 1977–2005 authors made about agents.

1. A bare imperative is what Soloway's editors could not reconstruct (the rationale was not in the copied rule) and what Buchanan and Shortliffe say makes a rule hard to read in isolation (strategy mixed with tactics). A one-line reason is the piece of that which fits a text file. Inference from `AAAI87-148.txt` lines 54–65 and `Chapter-36.txt` lines 1223–1226.
2. "Out of scope, and say so" is McCarthy's missing recognition (`someneed.txt` lines 22–23), not a second copy of the knowledge base. The config already says stop and ask.
3. XCON's 40–50% yearly churn is evidence about a base that tracked several hundred new products a year (`Barker-OConnor-1989-XCON-CACM.txt` lines 441–446). It is not a measurement of six personal rule files.
4. CLIPS's 2025 convention — same priority, same module, order must not matter (`bpg642.txt` lines 2030–2037) — is how an engine with an agenda avoids hidden precedence. A global "user > project > rules > skills" line is a different sentence, and INTEGRATION 2.1 already skipped it.

## Fit with the user's config

`INTEGRATION.md` rows 2.3, 2.4, 2.5, 2.9, and 3.3 are carried. So are 2.1 and 2.7, which are the same lessons. Decision cells are empty for the user. The rule directory is now six files and 149 lines (`wc -l` in the fetch log). When INTEGRATION was checked it was five files and 137 lines; `delegation.md` is the addition.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Where a rule's reason is not obvious, put that reason in one line. Do it when the file is next edited. | Rules used as explanations "mix strategy and tactics and thus are difficult to understand in isolation" [P: `Chapter-36.txt` lines 1225–1226]. Copy-and-edit left functions whose rationale the next editor did not know [P: `AAAI87-148.txt` lines 54–65]. | `delegation.md:10` already has "Why: a brief that carried a task…". `single-source-of-truth.md:8` says an intentional restatement should "say why in one line." `rg -n -i 'why\|because' ~/gitClones/dotclaude/config/rules` finds no why/because in `git-workflow.md`, `information-report.md`, or `failure-evidence.md`. | adopt — when next editing a rule that lacks a reason; no bulk rewrite. Carried from INTEGRATION 2.3. `writing-amazing-skills/SKILL.md:29` says a rule with no transcript "legislates for a problem you do not have", which is why this is not a pass over all six files. | a few lines, loaded every session | |
| 2 | Scope each rule: say when it applies. | Inappropriate rules become triggered as the base grows [P: `AAAI87-148.txt` lines 37–40]. Cyc assertions are true only in a context [P: `Lenat-1995.txt` lines 67–70]. | `information-report.md:3` "Governs chat replies — NOT code, commit messages, or artifacts". `py-rules/SKILL.md:10` "Scope: the Python language, its type system, and its standard toolchain." `ts-rules/SKILL.md:10` scopes to the TypeScript language. Language rules are skills, loaded per task. | skip — already how the files are split. Carried from INTEGRATION 2.4. | 0 | |
| 3 | One home per rule. Edit that home. Do not copy a rule and drift. | Copying a similar rule and editing it produced the "rat's nest" [P: `AAAI87-148.txt` lines 54–74]. | `single-source-of-truth.md:3` "locate its single authoritative home and change only there." `retro/SKILL.md:18` "Add one line in its single home." | skip — already written. Carried from INTEGRATION 2.5. | 0 | |
| 4 | Budget time to prune the rule base, and expect it never to be finished. | R1 "will ever be done" was already unbelievable in 1984 [P: `Bachant-McDermott-1984-R1-Revisited.txt` lines 41–44]. About 40% of configuration rules changed each year [P: Barker lines 441–442]; about 50% of XCON's [P: `AAAI87-148.txt` line 22]. | Six files, 149 lines. `retro/SKILL.md:18` "Every rule line is loaded into every session, so prefer a script or a hook when either works." No separate prune schedule (`rg` for prune/budget over the rules hit only `delegation.md:5`, the brief's budget slot). | skip for now — the churn evidence is from a base of thousands of rules tracking a product line. Carried from INTEGRATION 2.9. | 0 | |
| 5 | Out of scope or unsure: stop and ask. | Brittleness includes not recognizing one's own limitations [P: `someneed.txt` lines 22–23]. | `engineering-discipline.md:16` "If something is unclear, stop. Name what's confusing. Ask." `failure-evidence.md:12` already forbids "should work" without observed evidence (INTEGRATION 3.1, also skip). | skip — already written. Carried from INTEGRATION 3.3. | 0 | |
| 6 | Do not add a global precedence line. Do not depend on file order to decide which rule wins. | CLIPS: implicit order hides intent; same salience and same module means order "should not matter" [P: `bpg642.txt` lines 2019–2037]. | `rg -n -i 'precedence\|overrides?\|\\bwins\\b\|take(s)? priority\|conflict' ~/gitClones/dotclaude/config/rules ~/.claude/CLAUDE.md` — no hits. `py-rules/SKILL.md:8`, and the same sentence in `ts-rules` and `shell-rules`, says those skills are "defaults, not overrides" and yield to the project's config, its CLAUDE.md, or the user. That is a local yield, not a stack for every rule file. | skip the line. Carried from INTEGRATION 2.1. A conflict between two always-on rules was not found in this pass; the earlier one (information-report vs the learning-output plugin) is recorded in INTEGRATION and was not re-opened. | 0 | |
| 7 | When rules or skills change, regression-test them. | XCON's release process included a nightly build of validated rules [P: Barker lines 891–892]. | `hooks/skill-telemetry.sh` lines 1–4: append a row per skill use, "Measurement only." No golden-task eval in the rules or hooks (`rg` for eval/regression over the rules and hooks: no hits). | test — later, and only after a small eval set exists. Carried from INTEGRATION 2.7. | an eval harness | |

Under the table, practices aimed at other audiences: a generated WHY trace from a goal stack (MYCIN's explanation needed the interpreter's stack, which this config does not have); certainty factors (Lenat 1995 had already dropped them); designing a trial so a lab win is not mistaken for ward use (MYCIN's gap, a method for evaluation designers); funding a person-century common-sense base (Cyc's project, not a line in a personal rule file); treating "knowledge-rich, methods-poor" as a reason to keep project context in skills that already exist, rather than as a new always-on rule.

`~/.claude/CLAUDE.md` has no precedence line and no expert-system wording (`rg` in the fetch log). `~/.claude/settings.json` keys include `permissions`, `hooks`, `statusLine`, `enabledPlugins`, `includeCoAuthoredBy`; `sandbox` is absent (`jq 'has("sandbox")'`). Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`.

## Unverified / caveats

- [U] That each copied PDF is byte-identical to the URL in the index. The URLs were found by search. The files were not re-downloaded, so the hash was not compared. The quoted sentences were read in the saved extracts.
- [U] The JAMA 1979 article as printed. Chapter 31 says it is an edited version of JAMA 242:1279–1282 (1979) [P]. The journal page returned 403.
- [U] What happened to XCON after the March 1989 CACM paper. Search hits that say it was retired are blogs and an encyclopedia. No builder paper after 1989 was fetched. This run does not say XCON failed, and does not say it ran forever.
- [U] Cyc after the 2005 symposium paper. The 2005 paper is a plan for faster acquisition, not an outcome. Friedland et al. 2004, the brittleness citation in that paper, was not read.
- [U] A second-AI-winter account (Lisp-machine prices, funding cuts). No primary was fetched. The 2005 paper's "interest waned" sentence is [P] for what those authors wrote, and the cause they attach is a citation this run did not open.
- [U] The old run's "about 10,000 rules in September 1988." This run did not re-map Barker's rule-count table. The counts used above are the ones read in Bachant (750 and about 3300) and Soloway (about 6,200).
- [U] "$25 million a year", "80,000 orders", and "95–98% accuracy." Those figures were secondary in the 2026-10-03 run and were not checked here.
- The Feigenbaum extract is two-column OCR. The sentences cited sit on the lines named; neighboring words from the other column sit on the same lines.
- Soloway's body text prints "5070" once where the abstract on line 22 prints "50%". The 50% claim is taken from line 22.
- Mapping any of this onto Claude Code is inference, stated as such above. The interpreter difference is part of that inference: an LLM is not an OPS5 agenda, which is why row 6 does not import salience values.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the eleven PDFs named in `fetch-log.md` from `research/2026-10-03-hidden-gems/2026-10-03-expert-systems-lessons/sources/`, or fetch the URLs in `sources/INDEX.md` with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`. ACM and JAMA returning 403 is the expected gap.
3. `bin/totext` on the PDFs. Confirm: Feigenbaum lines 188–193 and 478–481; Chapter 31 lines 149 and 166–170; Chapter 36 lines 209–212, 833–835, 976–979, 1223–1226; Bachant lines 41–45, 85–97, 122–124, 147; Soloway lines 22, 37–45, 54–74; Barker lines 208–211, 441–442, 891–892; CLIPS lines 2017–2037; Lenat lines 11–16 and 67–70; McCarthy lines 20–23 and 57–66; Witbrock lines 14–16 and 34–36.
4. Re-read `~/gitClones/dotclaude/config/rules/*.md` and `retro/SKILL.md` line 18. Same result means: (a) MYCIN was not ward-deployed, XCON through 1989 was a maintained production system, Cyc through 2005 was still being acquired by hand; (b) the config already scopes rules, keeps one home, and says stop-and-ask; (c) one `adopt` row, the one-line reason when a rule is next edited, and the prune and precedence rows stay skip. Wording can differ.

## Deviations

- Planned to re-fetch the eleven PDFs only if a basename was absent. They were copied, so they were not re-fetched. URLs are from WebSearch, not from a hash match. Recorded in the index and under Unverified.
- Planned a post-1989 XCON primary if one was reachable. Search returned no free full text by the builders. Not fetched. The shutdown claim stays unverified.
- Planned the JAMA original if free. `fetch-url` got HTTP 403, then a Wayback timeout. Chapter 31 stands as the primary.
- Barker PDF re-fetch (the ACM URL) got HTTP 403, then a Wayback timeout. The 2026-10-03 file was kept.
- WebSearch call times were logged in one batch at 2026-10-04T22:11:04+03:00 after the calls returned, not with a `date` stamp on each call.
- DENDRAL appears inside Feigenbaum's bottleneck sentence. It was not given its own case. PROSPECTOR was not fetched.

## Amendments

None.

## Relation to earlier runs

Corrects `../../2026-10-03-hidden-gems/2026-10-03-expert-systems-lessons/`: that run's verdict said the systems declined from knowledge cost, and it listed 13 lessons. This run keeps the bottleneck, the churn numbers, the non-deployment of MYCIN, and McCarthy's brittleness definition, all re-read in the saved PDFs. It does not call XCON or Cyc failures. The papers through 1989 call XCON a production system with a maintenance crisis; Lenat 1995 and Witbrock et al. 2005 call Cyc an ongoing acquisition project. DENDRAL and PROSPECTOR are out of scope. Agrees with `INTEGRATION.md` rows 2.1, 2.3, 2.4, 2.5, 2.7, 2.9, 3.1, and 3.3: one new `adopt` (a reason, when a rule is next edited), and no new standing rule.
