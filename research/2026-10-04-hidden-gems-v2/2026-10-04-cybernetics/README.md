# Cybernetics: requisite variety and the viable system (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): Ashby's law of requisite variety (1956) and Beer's Viable System Model, as theory for how agent teams are organised and what a supervisor must handle. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config as it is today?

## Verdict

**Requisite variety, and a recursive viable system whose identity is closed at the top, are the claims that are still in Beer's own later text. The feedback loop this topic already became is in the config. New `adopt` rows: 0.** Confidence: **medium**.

What stayed, in saved primaries. Ashby, *An Introduction to Cybernetics* (first published 1956; this file is the 1957 second impression in the 1999 electronic edition): only variety in the regulator can force down variety in the outcomes, and the regulator's capacity cannot exceed its capacity as a channel [P: S.11/6–11/7, S.11/11]. An error-controlled regulator cannot be perfect [P: S.12/5]. If that capacity is fixed, finding a constraint in the disturbances is the remaining move [P: S.13/5]. Beer in 1989 still quotes the variety sentence ("Only variety in R's moves can force down the variety in the outcomes") and "Only variety can destroy variety," and he writes that the law stands to management science as Newton's laws stand to physics [P: `Viable_System_Model.txt` lines 279–284, 352–355]. The channel-capacity sentence, the error-control limit, and the constraint sentence are in the Ashby file; this run did not find them quoted in the 1989 extract. The 1974 lecture already applies one model at every level of recursion, defines autonomy as subtracting the least horizontal variety that keeps cohesion, and sends an alarm up only when a local recovery clock expires [P: lecture lines 238–240, 273–277, 527–539]. The 1989 paper states the recursion theorem (any viable system contains, and is contained in, a viable system) and five subsystems, then says the number five might have been otherwise and that closure by System Five is what determines identity [P: lines 148–150, 507–510, 536–539, 564–573].

Why medium: four saved texts (the 1956/57 book, the 1970 paper, the 1974 OCR lecture, the 1989 reprint). The 1984 journal article returned 403. The 1989 file marks a page missing in the synopsis and points the full account at *Brain of the Firm* and *The Heart of Enterprise*, which were not fetched as books. Applying any of this to a single-user Claude Code setup is inference. Assumption: that setup is what the files show (six rule files, a delegation rule, occasional subagents, no `sandbox` key). What would change the verdict: a complete *Heart* or *Brain* (2nd ed.) passage that requires five named roles in a one-person tool, or a transcript in which parallel agents swamp the parent with no scope line (row 2 becomes adopt).

The 1970 good-regulator theorem is [P] for that paper, under the assumptions in its proof. This run did not fetch a later restatement of it, so "decades of restatement" is shown for requisite variety and for the recursive model, and is not shown for the theorem beyond 1970.

## Method

PROTOCOL.md written 2026-10-04T22:20:10+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 Ashby PDF and its extract, the Conant & Ashby retyping, and the 1974 OCR lecture, and logged sha256. `bin/fetch-url` saved Beer's 1989 Cwarel Isaf printing from kybernetik.ch. The DOI for the 1984 *J. Operational Research Society* paper returned 403 on the direct request, the browser User-Agent, and the Wayback raw copy. `bin/totext` on the 1989 PDF and on Conant & Ashby. The Ashby extract was the one copied with the PDF.

**Selection.** Kept the four documents above. Wiener 1948, *Design for a Brain*, and von Foerster were out of scope in the protocol and stayed out. Scribd's copy of the Beer essay was not used. The 1974 lecture is [P] for recursion, autonomy, the algedonic clock, and the ops-room limit. It does not state the five subsystems; that statement is the 1989 paper.

Config check, read-only, hashed in the fetch log: the six files in `dotclaude/config/rules/`, `skills/retro/SKILL.md`, `hooks/feedback-surface.sh`, `hooks/skill-telemetry.sh`, `feedback/LEDGER.md`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no values copied). `rg` commands are in the fetch log and under the table.

## Evidence

**Ashby, requisite variety.** Variety, for a set of distinguishable elements, means the number of distinct elements, or the base-2 log of that number [P: S.7/7, `IntroCyb.txt` lines 6159–6162]. In the game of S.11/5–11/6, with no repeated outcome in a column, the variety in the outcomes cannot be less than D's variety divided by R's variety; measured logarithmically, V_O cannot be less than V_D − V_R [P: lines 9941–9944, 9974–9976]. "Only variety in R can force down the variety due to D; variety can destroy variety." [P: S.11/6, lines 9980–9981]. If the outcome variety is to fall to an assigned fraction of D's variety, R's variety must be raised to at least the matching minimum [P: lines 9995–9997]. The law "says that certain events are impossible" and "owes nothing to experiment": it is a statement about arrangements in a table, and a new device does not overturn it [P: S.11/10, lines 10066–10081]. "R's capacity as a regulator cannot exceed R's capacity as a channel of communication." Ashby calls this homologous to Shannon's Theorem 10 [P: S.11/11, lines 10112–10120].

**Error-control, and the fixed regulator.** The error-controlled regulator gets its information from the outcome E, after the disturbance has already acted. "A fundamental property of the error-controlled regulator is that it cannot be perfect." The more nearly it holds E constant, the more it blocks the channel it is reading. "Any success by R can at best be partial." [P: S.12/4–12/5, lines 10592–10643, 10675–10677]. When the system is very large and R's capacity is fixed, the variety in D may be smaller than it looks because the disturbances are not independent. "The discovery of a constraint may convert 'regulation impossible' to 'regulation possible'. If R's capacity is fixed, it is the only way." And: "the discovery of a constraint is the would-be regulator's only hope." [P: S.13/5, lines 11770–11788].

**Conant & Ashby, 1970.** "The simplest optimal regulator R of a reguland S produces events R which are related to the events S by a mapping h : S → R." Optimal means it minimises the entropy H(Z) of the outcomes. The restatement in the paper: the regulator's actions are the system's actions as seen through that mapping [P: `Conant_Ashby.txt` lines 331–346]. The proof assumes a distribution p(S) and a conditional p(R|S), and it sets aside the case of several different outcome distributions with the same minimal entropy [P: lines 351–366]. "It leaves open the possibility that there are regulators which are just as successful … but which are unnecessarily complex." Those that are not models "are all unnecessarily complex." [P: lines 394–398]. The file is a 2004 retyping. The theorem sentence above is intact; nearby lines have retype damage ("m this paper", "i(lea").

**Beer, 5 Dec 1974.** Variety is "a possible number of states of a system" (OCR, the parenthesis is unclosed) [P: lines 229–231]. Autonomy: "If a system regulates itself by subtracting at all times as little horizontal variety as is necessary to maintain the cohesion of the total 'system' then the condition of autonomy prevails." [P: lines 238–240]. "We can apply exactly the same model at every level of recursion." The models "nest inside each other" and autonomy is "guaranteed for each level of recursion by the one above." [P: lines 273–277]. For each critical variable, a weight and a recovery time are agreed; if the variable has not recovered when the clock runs out, "an algedonic cry of pain would automatically pass up to the next higher level of recursion." [P: lines 527–539]. The Santiago operations room "was built and was working. But it was simply a prototype, and the economy of Chile was never actually commanded from there." [P: lines 575–577]. The lecture dates the work as "less than two years" [P: line 280]. It calls the model neurocybernetic. It does not name Systems One through Five.

**Beer, 1989 reprint.** Viable means "capable of independent existence." [P: lines 46–47, opening paragraph]. The Chile application is dated 1971–73; five new chapters were added to *Brain*, republished 1981; *Diagnosing the System* (1985) completes the trilogy he names [P: lines 167–173; references at lines 1041 and 1049]. He quotes Ashby: "Only variety in R's moves can force down the variety in the outcomes." and calls that the law [P: lines 279–284]. He also writes "Only variety can destroy variety." and "Ashby's Law stands to management science as Newton's Laws stand to physics." [P: lines 352–355]. Variety is "the number of distinguishable elements in a system, or by extension the number of distinguishable systemic states (Ashby, 1965)." [P: lines 266–269]. The reference list in this file has Ashby 1956, *Introduction to Cybernetics*, Chapman & Hall, and no 1965 Ashby entry [P: lines 1010–1011].

The synopsis: "there are five necessary and sufficient subsystems" in any organism or organisation that maintains its identity [P: lines 507–510]. System One consists of the elements that produce the system, and those elements are themselves viable systems [P: lines 521–525]. "In a recursive organizational structure, any viable system contains, and is contained in, a viable system. … System One is always a viable system itself." [P: lines 536–539]. The whole system and its environment meet through Systems One and System Four [P: lines 548–551]. "The boundaries of any viable system are arbitrary, as is the number 'five' of its subsystems. … it might have been otherwise, if I had used a different rubric. What could not have been otherwise is the fact of the logical closure of the viable system by 'System Five', whatever its number: only this determines an identity." [P: lines 564–573]. A diagnostic quotation he reproduces says that if System Two is missing, units fight, and if System Four is missing, Three and Five collapse into each other [P: lines 636–645]. He refers the reader to *Brain* and *Heart* for the functions of every box, and the extract prints "There seems to be a Page missing!!!!!!" at that point [P: lines 516–519].

Appendix 2 is footnoted as an extract from *The Heart of Enterprise* (1979), and the page numbers point at that book [P: lines 881–930]. This run did not fetch the book. The first principle there: managerial, operational, and environmental varieties "tend to equate." The recursion theorem is repeated with the page mark "(p.118)" [P: lines 902–907, 887–891]. Appendix 3 lists applications and says they "were not all major undertakings, nor is 'success' claimed for massive change." [P: lines 953–976].

## Lessons (inference)

Each one applies a [P] claim above to this config. None of these is a theorem.

1. The part that already matches the config is a loop someone reads. Ashby S.12/5 says an error-controlled regulator cannot be perfect, and that success at holding the outcome still blocks the channel the regulator is using. `/retro` is the reading; the SessionStart hook speaks only when candidates are open; the ledger is append-only. That loop is already adopted. A second copy of it is not a lesson.
2. When the regulator's capacity is fixed, Ashby S.13/5 says the remaining move is to find that the disturbance variety is smaller than it looked. The brief's scope line is that move for a subagent. It is not a reason to add a schema format the book does not mention.
3. Conant & Ashby: the simplest optimal regulator is a mapping from states of the reguland to actions, and optimal regulators that are not such a mapping are unnecessarily complex. The `Result:` line is a four-way mapping. The proof assumes a distribution over S and an entropy to minimise. An open-ended coding task does not supply those, so the theorem is not a reason to add further agent moods to the rule.
4. Beer's recursion and five subsystems are an account of organisations that have to remain viable on their own (a firm, an industry, a state). A subagent that returns a file is outside that account. Beer says the count five could have been a different number; what he says could not be otherwise is an identity that closes the system (System Five). In this config that identity is the user's goal in the brief.

## Fit with the user's config

`INTEGRATION.md` already adopted the cybernetics feedback loop (`/retro`, the SessionStart notice, the append-only ledger). That decision is carried. Decision cells are empty for the user.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Keep one feedback loop that a person reads, and append decisions instead of editing them. | Error-controlled regulation cannot be perfect, and holding the outcome still blocks the channel [P: Ashby S.12/5]. Carried from INTEGRATION.md, "Already adopted from this batch." | `retro/SKILL.md:9` "A feedback loop only works if someone reads it." `retro/SKILL.md:25` "Never edit or delete existing rows." `feedback/LEDGER.md:3` "Append-only. … Never edit or delete a row." `hooks/feedback-surface.sh:2` "SessionStart(startup)"; lines 4–6 print at most 5 lines, and only when candidates are open; line 27 "Tell the user they can review them with /retro." | skip — already adopted; do not add a second loop | 0 | |
| 2 | When the supervisor's capacity is fixed, narrow the task (scope, budget, when to stop) before adding reviewers. | If R's capacity is fixed, discovering a constraint is the only hope [P: Ashby S.13/5]. Beer 1989: only variety in the regulator forces outcome variety down [P: lines 279–284]. | `delegation.md:5` "state the goal, what is in and out of scope, the output format, the budget (time, tool calls, spend), and when to stop." No variety, schema, or attenuator line in `rules/*.md` (`rg` under Unverified). | skip — the scope and budget slots are the constraint this setup can write; a further attenuator rule would restate them | 0 | |
| 3 | Map a few distinguishable outcomes to a next action, and stop there. | The simplest optimal regulator is a mapping h: S → R; other optimal regulators are unnecessarily complex [P: Conant & Ashby lines 338–339, 394–398]. | `delegation.md:7` "Result: done \| partial \| blocked \| refused", then verified / not verified, facts apart from assumptions. | skip — that line is already a small mapping; the theorem's entropy assumptions do not justify a longer list | 0 | |

Aimed at large organisations, and left out of the table: five named agent roles (Beer says the count five could have been otherwise, and the box-by-box text points at *Brain* and *Heart*), a weighted recovery clock that climbs from plant to president, and an operations room; the nearest local line is already `delegation.md:8`, "a subagent that fails twice on the same task isn't relaunched as is."

`~/.claude/CLAUDE.md` has no variety, retro, delegation, or subagent wording (`rg` below). `~/.claude/settings.json` keys include `hooks`, `permissions`, `statusLine`, `enabledPlugins`; `hooks` includes `SessionStart`; a boolean test matched that command to `feedback-surface` (the command string was not copied); `sandbox` is absent (`jq 'has("sandbox")'`). `permissions` keys are `allow` and `defaultMode`. `skill-telemetry.sh` has no cybernetics wording.

## Unverified / caveats

- [U] The 1984 journal wording. DOI 10.1057/jors.1984.2 returned HTTP 403 (direct, browser User-Agent, Wayback). The saved essay is the 1989 Cwarel Isaf printing (copyright line 2002) [P: title page and the footer on each page]. It says "three (of his ten) books" [P: line 64] and cites *Diagnosing the System* (1985) [P: lines 173, 1049], so it is a later printing than a January 1984 article. [P] claims about VSM are claims about this file.
- [U] The functions of Systems Two and Three as a full statement. The extract tells the reader to go to *Brain* and *Heart* and prints "There seems to be a Page missing!!!!!!" (`Viable_System_Model.txt` line 519). Diagnostic sentences in the same file say what happens if Two or Four is missing [P: lines 636–645]. The labels "coordination", "audit", and "intelligence" for those boxes are not in this extract.
- [U] Appendix 2's page numbers, as citations of *The Heart of Enterprise* (1979). The footnote says they refer to that book. The book was not fetched. The sentences are [P] for the 1989 file.
- [U] That the copied Ashby PDF is byte-identical to either URL. The title page prints `http://pcp.vub.ac.be/books/IntroCyb.pdf`. The 2026-10-03 INDEX printed `http://pespmc1.vub.ac.be/books/IntroCyb.pdf`. This run copied the file and did not re-download it. The same holds for the Conant retyping and the 1974 OCR.
- [U] Beer's sentence "this part must be blocked at all costs", which the 1989 paper attributes to Ashby. `rg` for that phrase on `IntroCyb.txt` found no line. The law's own sentences that Beer quotes are in S.11/6.
- The 1974 file is OCR (unclosed parenthesis, "Sybersyn", "menstruation" for what is plainly measurement). It is [P] for the words in that file.
- The 1989 PDF is two-column. `bin/totext` interleaves columns in places. Quotations above were read as continuous sentences. `file` reported 10 pages; `pdfinfo` and the footers say 19.
- The body cites "(Ashby, 1965)" for the definition of variety. The reference list names the 1956 book and no 1965 Ashby item. The definition this run uses for 1956 is S.7/7 of the saved book.
- [U] Wiener 1948 beyond the definition Ashby quotes at S.1/1 (not re-read for this verdict). *Design for a Brain* and von Foerster were not fetched. Ultrastability and second-order cybernetics stay out of the verdict.
- [U] Later criticism of the good-regulator theorem. Not fetched. The theorem is stated here only as the 1970 paper states it, assumptions included.
- Beer's applications list is his own account. He writes that success is not claimed for massive change [P: lines 973–976]. No independent evaluation was read. The 1974 lecture is the project lead's own account.
- "Variety" of an open-ended coding task is not a number this run measured. Ashby S.11/10 says the law is about a table of outcomes, not about a new machine. Using it as a token arithmetic would go past the text.

`rg` with no hits, 2026-10-04T22:23:34+03:00:

- `rg -n -i 'variety|algedonic|viable system|requisite|escalate|recovery clock|feedback loop|/retro'` on `~/gitClones/dotclaude/config/rules`
- `rg -l -i 'algedonic|requisite variety|viable system'` on `~/gitClones/dotclaude/config/skills` (`--glob SKILL.md`)
- `rg -n -i 'variety|algedonic|viable|retro|delegation|subagent|feedback'` on `~/.claude/CLAUDE.md`

`/retro` does occur in `skills/retro/SKILL.md`, `skills/ask-matt/SKILL.md`, and `skills/teach/SKILL.md`. Those are the loop itself and two skills that name it, not a second mechanism.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy `IntroCyb.pdf`, `IntroCyb.txt`, `Conant_Ashby.pdf`, and `beer-cybernetics-national-development_djvu.txt` from `research/2026-10-03-hidden-gems/2026-10-03-cybernetics/sources/`, or fetch the URLs in `sources/INDEX.md` with `bin/fetch-url -o <run>/sources`. Fetch `https://www.kybernetik.ch/dwn/Viable_System_Model.pdf` the same way. A 403 on `https://doi.org/10.1057/jors.1984.2` is the expected result for the journal text.
3. `bin/totext` on the two new PDFs. Confirm: Ashby S.7/7, S.11/6, S.11/11, S.12/5, S.13/5; Conant & Ashby theorem and the "unnecessarily complex" comment; 1974 autonomy, recursion, algedonic clock, ops-room prototype; 1989 lines on five subsystems, the recursion theorem, System Five, and the sentence that the number five might have been otherwise.
4. Re-read `~/gitClones/dotclaude/config/skills/retro/SKILL.md`, `~/gitClones/dotclaude/config/hooks/feedback-surface.sh`, `~/gitClones/dotclaude/feedback/LEDGER.md`, and `~/gitClones/dotclaude/config/rules/delegation.md`. Same result means: (a) requisite variety is in the 1956/57 text and quoted again in the 1989 Beer file; (b) the five-subsystem count is in that 1989 file, together with Beer's statement that the number might have been otherwise; (c) the feedback loop is already the retro skill, the SessionStart hook, and the append-only ledger; (d) zero new `adopt` rows. Wording can differ.

## Deviations

- Planned the 1984 *J. Operational Research Society* PDF. Done: HTTP 403 on the DOI (fetch-log row 2). The 1989 Cwarel Isaf printing was fetched instead (row 1) and is the VSM primary this run cites.
- Planned to re-fetch Ashby only if the PDF was missing. It was on disk (mode 600, gitignored; `fd` listed only `INDEX.md`, `ls` and `sha256sum` saw the file). Copied, not re-downloaded. The title-page URL and the 2026-10-03 INDEX URL differ; see caveats.
- WebSearch was written into the log at 2026-10-04T22:26:19+03:00. The call returned in the same window as the 22:20:51 local read.
- `file` reported 10 pages for the 1989 PDF; `pdfinfo` and the page footers say 19. The extract used is the 19-page one.
- The retro skill, the SessionStart hook, the ledger, `INTEGRATION.md`, and the 2026-10-03 README were first opened before `PROTOCOL.md` was created. They were hashed again at 22:26:19+03:00 so the log stamp is after `Written`.
- The session prompt said to set `Status: done` after `check-run` passed. The contract, as it stands at the end of this run, says an agent that finishes sets `review`, and `done` needs a `Reviewed by:` line that this run does not have. Header is `review`.

## Amendments

None.

## Relation to earlier runs

Corrects `../../2026-10-03-hidden-gems/2026-10-03-cybernetics/`: that run treated Systems 1–5, ultrastability, and second-order cybernetics as design rules, with the five role names and the second-order claim marked [U], and it had not read a Beer text that states the five subsystems. This run agrees on requisite variety, imperfect error-control, constraint discovery, the 1974 recursion and algedonic clock, the ops-room limit, and the 1970 theorem. It adds Beer's 1989 statement of five subsystems and of the recursion theorem, and his statement that the number five might have been otherwise. The role labels, ultrastability, and second-order cybernetics stay out. Agrees with `INTEGRATION.md`: the feedback loop is already adopted, and this run adds no further `adopt`.
