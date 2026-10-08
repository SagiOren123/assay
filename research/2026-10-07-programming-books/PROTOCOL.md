Written: 2026-10-07T13:27:57+03:00

# Protocol: programming books, patterns to adopt as agent skills, rules and agents

Run by: claude-opus-5-5, effort high, inline in a Claude Code session (no subagents), plain prompt in this PROTOCOL.md. Contract: v0.2. Type: literature (no arms; Part C does not apply).
Folder: research/2026-10-07-programming-books/ (one run; books read in batches inside it)

## Question

User's prompt, verbatim (session 2026-10-07):

> its not about only lessons about the "ai era" is like what patterns/guidlines could u learn from these sources and adopt to agents via skill/rule/agent, for example matt-pockkok skills are inspired from this kind of books and those are powerfull skills like "/grill-me" "/improve-codebase-architecture", the engennering impower kind...

Task it refines, verbatim from research/TASKS.md, item "Explore programming_books/":

> Mine them for lessons that are proven and still relevant in the AI era, the same question as `foundational-software` and `proven-legacy-standards`. They would also be primary sources for several items above.

Working question: which patterns, practices and guidelines in these books can be turned into agent skills, rules or subagents that make engineering work better, in the way the Pocock-derived skills (`grill-me`, `improve-codebase-architecture`, `codebase-design`) turn book ideas into procedures?

Side questions (primary-source lookups for open TASKS items; answered along the way, not the main deliverable):
- Q1 Meyer OOSC: what design by contract is (pre/postconditions, invariants, who checks what).
- Q2 Fowler *Refactoring*: the exact rule of three, and whose rule it is.
- Q3 Beck TDD, Freeman & Pryce GOOS: what their test discipline claims, compared with the property-based tests item.
- Q4 Jacobson 1992, Cockburn, Use-Case 2.0, Cohn: how intent is handed over (goal levels, scenarios, acceptance criteria), compared with commander's intent and the specs given to agents.
- Q5 McConnell *Code Complete*: the estimation and defect data, with the sources it cites.
- Q6 Essence: alpha states as a state machine for project progress.
- Q7 Bass et al. SAiP: ATAM / structured evaluation, for the research-scheme item.
- Q8 Kleppmann DDIA, Newman: event sourcing, idempotency, back pressure, circuit breakers.

## Planned sources

All books are local, in programming_books/ (out of git). Identity per programming_books/INDEX.md (rows checked 2026-10-04; rows for the 21 books added 2026-10-07 are added before this protocol is written).

Batches are ordered by expected candidate yield (procedures and heuristics that turn into skills first). Q1–Q8 are answered when their book comes up.

Batch 1 (code craft, design heuristics, testing): Ousterhout A Philosophy of Software Design (2018); Feathers Working Effectively with Legacy Code; Fowler Refactoring 2nd ed. (2018), plus the 1st ed. (1999, PDF) for Q2 and to compare the editions; Beck Implementation Patterns; Kanat-Alexander Code Simplicity; Hunt & Thomas Pragmatic Programmer 20th ed.; Beck TDD; Freeman & Pryce GOOS; Beck XP Explained 2nd ed.; Martin Clean Code Collection; Petre et al. Software Design Decoded; Clausen Five Lines of Code; Beck Tidy First? (2023); Agans Debugging: The 9 Indispensable Rules (2002); Kernighan & Pike The Practice of Programming; Winters, Manshreck & Wright Software Engineering at Google (2020).
Batch 2 (design, architecture, DDD): Evans DDD (2003 manuscript copy); Vernon Implementing DDD; Vernon DDD Distilled; Millett PPP of DDD; Gamma et al. Design Patterns; Fowler PoEAA; Martin Clean Architecture; Martin Agile Software Development (OCR); van Deursen & Seemann DI; Meyer OOSC 2nd ed.; Booch OOAD 3rd ed.; Abelson & Sussman SICP; McConnell Code Complete 2nd ed.; Tarlinder Developer Testing; Koskela Effective Unit Testing; Birchall Re-Engineering Legacy Software.
Batch 3 (requirements, process, systems): Jacobson et al. 1992 (OCR); Cockburn 1999 draft; Jacobson, Spence & Kerr Use-Case 2.0; Cohn User Stories Applied; Jacobson et al. Essentials of Modern SE (Essence); Bass, Clements & Kazman SAiP 4th ed.; Kleppmann DDIA; Newman Building Microservices 1st ed.; Gough et al. Mastering API Architecture; Read Communication Patterns; Hohpe Architect Elevator; Nygard Release It! (2nd ed. per PDF creation date 2018, to confirm from the title page); Forsgren, Humble & Kim Accelerate; Beyer et al. Site Reliability Engineering (2016); Beyer et al. The Site Reliability Workbook; Humble & Farley Continuous Delivery.

Existing config, read-only (to judge what is already covered and the target form): ~/gitClones/dotclaude/config/{skills/, agents/, rules/, index.md, LICENSES/skills}, especially the Pocock-derived skills (grill-me, grilling, improve-codebase-architecture, codebase-design, domain-modeling, to-spec, prototype). Cited as `<dotclaude commit>:<path>`; uncommitted files are copied into sources/.

Secondary [S], read, not redone: research/**/foundational-software, research/**/proven-legacy-standards, 2026-10-04-widely-used-patterns, 2026-10-04-mistake-log, and other runs as needed (path cited).
No web fetches planned. If a key claim rests on a study a book cites, it is cited as the book quotes it ([S] via the book) and listed for MISSING_SOURCES.md, not fetched.

## Source handling

- Each book read is hardlinked (`ln`, no 605 MB copy) into sources/, which is git-ignored.
- sources/INDEX.md: one row per book and per config file. The URL cell is `local:programming_books/<file>` plus sha256, or `<commit>:<path>` for config. The row also gives edition, year, page count and the claims it backs.
- Text: `bin/totext` writes a .txt next to the hardlink; `--ocr` for the 2 scans. Cite the book's printed page (PDF page in brackets when they differ), or the chapter/section for EPUBs.
- Copyright: quote only short passages, 1–2 sentences at most per claim.

## Reading plan (per book, fixed)

1. Read every included book in full, cover to cover, with no page cap. Front matter, indexes and bibliographies are skimmed, not read.
2. Digest, written as soon as the book is finished (so it survives context compaction), at digests/<slug>.md, with fixed fields:
   - Identity; pages read (should be all; any gap is logged as a deviation with its reason)
   - Patterns and guidelines: name, what it says, page, [P]
   - Evidence type per item: data (measured, with source), cited study, experience report, or author opinion
   - Agent candidates: items that could become a skill, rule or agent (see Judging method)
   - What has aged badly, or does not transfer to agents (Inference, naming the item)
   - Side-question answers (Q1–Q8) where the book is the source
   - INDEX.md check: each "Main points [U]" item confirmed, corrected or not found
3. Log in fetch-log.md: path, sha256 and stat mtime per book and config file; each `rg` query, with its tool; and per book a reading row: page ranges read and the .txt character count, so a gap in the reading shows.
4. After each digest, merge its candidates into CANDIDATES.md (new rows, or more sources on an existing row), so the list is current at every batch stop.

## Inclusion / exclusion

Include: every book listed in Batches 1–3.
Exclude, with reason:
- Domain books with no engineering-practice content to transfer: The Book of Shaders, Practical Shader Development, Shaders for Game Programming and Artists, Programming the IoT, Deep Learning for the Life Sciences, 3D Data Science with Python, Practical ML for Computer Vision, AI at the Edge, The Linux Command Line.
- Total TypeScript: the ts-* skills already come from it.
- AI and ML books and the books formerly low priority (Huyen AI Engineering; Alammar & Grootendorst Hands-On LLMs; Ameisen; Pressman; Swift patterns; NLP with Transformers; Practical MLOps; Explainable AI; Generative DL; Low-Code AI; Winder RL): deferred by the user (2026-10-07) to a possible later run.
- Duplicates: Head First Design Patterns, both editions (GoF is the primary source); the DDD copy without front matter; the Refactoring 1st ed. epub (the 1999 PDF of the same edition is used: stable PDF page numbers to cite; neither copy has the printed book's pages, so cite chapter plus PDF page).

## Judging method (fixed in advance)

For each pattern or guideline found:
- **Form**: skill (a procedure run on demand, with steps and an output), rule (a constraint applied all the time, a few lines), or agent (a role that needs its own context or a fresh view, e.g. reviewer or adversary). If none fits, it stays as background knowledge.
- **Candidate test**: all four must hold:
  1. Actionable: it can be written as steps or checks an agent executes.
  2. Triggerable: there is a clear "use when".
  3. Checkable: its output or effect can be inspected.
  4. Not already covered: compared with the existing dotclaude skills, rules and agents. If covered, it becomes "strengthens <existing>", with the gap named.
- **Strength of source**: the evidence type, plus convergence (the same idea in 3 or more books by different authors). Reported, not used as a filter: author-opinion items stay in if they pass the candidate test.
- **Exemplar check**: for the Pocock-derived skills, trace which book idea each one encodes. This shows the conversion pattern, from book idea to skill, which the new candidates follow. A source an exemplar rests on that is not in the corpus is listed in research/MISSING_SOURCES.md.
- **Ambition** (user's instruction, verbatim, 2026-10-07: "be creative and ambitios when/if suggesting an adoptoin of something new or adopt, what the idea behind it how itll affect the user/agent?"): candidates aren't limited to small tweaks of the existing config. Bold ones are welcome: new skills, new agent roles, workflows that combine ideas from several books. Each candidate states three things:
  1. The idea behind it: the book's underlying principle, not only its surface practice.
  2. How it affects the agent: what it would do differently.
  3. How it affects the user: what they would see, gain or pay (time, prompts, review load).
  Ambition doesn't relax the evidence markers: the idea is [P] with a page; the effects are Inference.
- Side questions Q1–Q8: each answered with an exact quote and page, or "not stated in the source".
- Disagreements between books are recorded side by side, not resolved.

## Deliverables

- README.md (contract Part A), verdict first: the strongest candidates and the pattern for turning a book idea into a skill.
- digests/ (one per book).
- CANDIDATES.md: table with columns candidate | form (skill/rule/agent) | use when | what it does | idea behind it | effect on agent | effect on user | books (pages) | evidence type / convergence | overlaps existing | decision (left empty for the user). For each high-strength candidate, an outline: trigger, steps, output, source pages. The skills themselves are not written in this run.
- Proposed edits, listed but not applied: programming_books/INDEX.md corrections, and findings to note on the Q1–Q8 TASKS items.
- Follow-ups: the top 2–3 candidates become research/TASKS.md items to build and test (with vs without the skill, on real work). This run writes no skills and changes no config.

## Budget and stop rules

- Batches run in order 1→3 inside this one run. After each batch: write a one-line progress note in fetch-log.md, report to the user (books read, top candidates so far, any deviations), and **stop until the user approves the next batch**. The user may cut or reorder the remaining batches; that is logged as a deviation.
- No page or time cap. Rough size: about 49 books, about 20,000 pages; expect several sessions. A run stopped midway stays `wip` and resumes from the last finished digest.
- A book whose text extraction fails (empty or garbled .txt) gets one retry with --ocr, then is logged and skipped.
- Status set to `review` only after `bin/check-run` passes; the A4 QA statement comes from a separate agent later.
- A4 QA scope, fixed now: no second agent can reread every book, so QA checks a sample of about 3 [P] claims per book at the cited page, plus every claim in CANDIDATES.md rows marked high strength.
