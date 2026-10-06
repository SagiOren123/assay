# Cognitive apprenticeship and how a skill teaches (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): cognitive apprenticeship (Collins, Brown & Newman 1989) — modelling, coaching, then gradually withdrawing help — and how skills and examples should teach an agent. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**One `adopt` row.** Modelling, coaching, and fading are the same three moves in the 1987 report, the 1991 article, and Collins's later handbook chapter. The experiments that lasted are narrower than the framework: worked examples help novices on problems of the same structure [P: Sweller & Cooper 1985, abstract], fading those examples beats an abrupt switch on near transfer [P: Renkl et al. 2002], and the same guidance becomes redundant or harmful as expertise grows [P: Kalyuga et al. 2003]. For this config the open change is still a reason on a bare rule, carried from `INTEGRATION.md` row 2.3. Fading on a model upgrade stays `test` (later), row 2.7. The py-rules trial is cited and not redone. Confidence: **medium**.

Why medium: the method list is in three of the authors' own texts, and the two experiments were read here rather than through a review. The 1989 chapter body was not obtained (the Taylor & Francis page is a product page, `isFree` false). Applying any of this to an agent is inference. Assumption: this is a single-user Claude Code setup whose Python skill is rule text, which is what the files show. What would change the verdict: the 1989 chapter stating a different method list, or a harness in which a reason line or an example block moves the checks.

## Method

PROTOCOL.md written 2026-10-04T22:20:36+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 1987 report, the 1991 article, Kalyuga 2003, the 2020 Kirschner excerpt, and the Anthropic prompting page from the 2026-10-03 run, and logged sha256. Fetched Sweller & Cooper 1985, Renkl et al. 2002, the METU scan of Collins's handbook chapter, the 2014 handbook front matter, and the Taylor & Francis page for the 1989 chapter. `bin/totext` on each.

**Selection.** Kept the 1987 report and the 1991 article as the authors' statements of the framework. The 1989 chapter is identified from the publisher page and from the 1991 essay's own sentence that a different version appeared there; the chapter text was not saved. The handbook scan is the later statement of the same methods. Sweller & Cooper 1985 and Renkl et al. 2002 are the experiments Kalyuga's review cites; they are now [P]. Kirschner & Hendrick 2020 is [S]. The Anthropic page was copied and not cited. Ericsson, deliberate practice, and the deskilling RCTs from the old run were not copied: lessons about training people are out of scope here.

Config check, read-only: `dotclaude/config/rules/`, `skills/python-engineering/py-rules/SKILL.md` (byte-identical to `~/.claude/skills/py-rules/SKILL.md`), `skills/writing-amazing-skills/SKILL.md`, the two hook scripts, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`. The sibling trial README was read and not rerun.

## Evidence

**The framework, in the authors' words.** The 1987 report calls the sequence modelling, coaching, and fading: the apprentice watches the master, tries the whole task with help, and then the master reduces participation [P: `ED284181.txt` lines 197–212]. Six methods fall into three groups. Modelling, coaching, and scaffolding are the core. Articulation and reflection give conscious access to strategies. Exploration is autonomy, including setting the problem [P: lines 1187–1194]. Scaffolding "involves a kind of cooperative problem-solving" in which the student takes over as soon as possible. "A requisite of such scaffolding is accurate diagnosis of the student's current skill level." "Fading consists of the gradual removal of supports until students are on their own" [P: lines 1235–1242].

The 1991 article says a different version of the essay was the chapter in Resnick (ed.), *Knowing, Learning, and Instruction* (Erlbaum, 1989) [P: `cognitive-apprenticeship.txt` lines 48–50]. The publisher page for that chapter gives authors Collins, Brown, and Newman, pages 453–494, `firstPublishedYear` 1989, and `isFree` false [P: the saved HTML, lines 52 and 58]. The 1991 text repeats the six methods [P: lines 751–757] and the same fading sentence, with "involves" where 1987 said "consists" [P: line 782]. Modelling in a cognitive domain means externalizing "the heuristics and control processes" experts use, not only the finished product [P: lines 759–761]. "The teacher's thinking must be made visible to the students and the student's thinking must be made visible to the teacher. That is the most important difference" from traditional apprenticeship [P: lines 118–120]. Scaffolding still requires "accurate diagnosis of the student's current skill level or difficulty" [P: lines 780–782].

The saved handbook scan is chapter 4 by Allan Collins alone, with a printed page number 60 and the same six-method table and the same fading sentence in the OCR text layer [P: `Collins.txt` lines 1–5, 172–189, 212–216, 266–268, 798]. The 2014 front matter says the first edition was published in 2006, and lists "6. Cognitive Apprenticeship" by Collins and Kapur at page 109 [P: `9781107033252_frontmatter.txt` lines 104–113, 183–184]. The scan is therefore the earlier chapter, not the 2014 one. The 2006 contents page is not in the file, so tying this scan to 2006 is that mismatch plus the front matter's date. Kirschner & Hendrick 2020 still teach the 1991 four aspects — modeling, scaffolding, fading, coaching — as making thinking visible [S: `18719.txt` lines 11–13, 32–33].

**What the experiments measured.** Sweller & Cooper 1985, five experiments on algebra: worked examples "require considerably less time to process than conventional problems", and later problems "similar to the initial ones" were solved faster with fewer mathematical errors. "Both of these findings were specific to problems identical in structure to the initial ones" [P: `sweller_worked_examples.txt` lines 59–66].

Renkl, Atkinson, Maier & Staley 2002 compared fading (complete example, then examples with more steps missing, then a problem) with example–problem pairs. Experiment 1, a field quasi-experiment (fading classroom n = 20, pairs n = 15): near transfer favored fading, adjusted means 9.52 vs 7.47, F(1, 32) = 4.44, p < .05, partial η² = .12; far transfer was not significant [P: `2002-Renkl_et_al.txt` lines 326–327, 453–463]. Experiment 2, 54 undergraduates randomly assigned: near transfer again favored fading, adjusted means 10.00 vs 7.59, F(1, 51) = 4.58, p < .05; far transfer was not significant, and the near-transfer gap disappeared once errors during learning were controlled [P: lines 509–512, 684–687, 720–741]. Experiment 3 again found a near-transfer advantage, F(1, 42) = 9.88, p < .05, adjusted means 11.41 vs 7.13; a far-transfer difference in that study was attributed in a post hoc split to backward fading [P: lines 902–933]. The general discussion: fading fostered near transfer across field and lab; backward fading used less study time than forward fading; far transfer "needs further investigation"; the authors limit the claim to content that can be taught with mathematized worked examples [P: lines 1093–1119].

Kalyuga, Ayres, Chandler & Sweller 2003, a review: techniques that help inexperienced learners "can lose their effectiveness and even have negative consequences" for more experienced learners [P: `kalyuga-ayres-chandler-sweller-2003-expertise-reversal.txt` lines 64–67]. For experts, redundant guidance is "frequently difficult to ignore", and cross-referencing it costs working memory [P: lines 118–120]. On worked examples, the same series that helped novices became redundant with experience, and problem solving then did better [P: lines 287–301]. They cite Renkl et al. 2002 for a fading procedure beating an abrupt switch, and call that the guidance-fading effect [P: lines 295–303]. "Instructional design should be tailored to the level of experience of intended learners. Without such tailoring, the effectiveness of instructional designs is likely to be random" [P: lines 411–413].

## Lessons (inference)

Each one applies a [P] or [S] claim above to this config. None of these is a finding of the 1987 or 1991 papers.

1. Modelling, in the 1991 sense, is externalizing the heuristic, not only the finished step [P: lines 759–761]. A reason in the same bullet is that move. `py-rules` already does it in places (the `__future__` line says the import changes evaluation semantics). Several rule files do not.
2. The worked-example benefit Sweller measured was for novices and for problems of the same structure [P: abstract]. Kalyuga's review says that guidance becomes redundant once the learner has the schema [P: lines 287–301]. Inference: an example block is for a move a rule cannot state. It is not a default addition to a skill whose rules already change the code.
3. Renkl's fade removes solution steps one at a time and helped near transfer [P: general discussion]. The sibling trial faded whole sections of one skill and found the skill as a whole load-bearing, and almost no single section load-bearing on its own. Inference: those are different cuts. This run does not promote the trial's cut list to an `adopt`. Row 2.7 stays `test` (later).
4. Scaffolding in the 1991 text requires a diagnosis of the current miss before more support is added [P: lines 780–782]. The skill-authoring file already says a rule needs a transcript. That file is not model-invoked.

## Fit with the user's config

`INTEGRATION.md` row 2.3 (a reason with a rule, when that rule is next edited) and row 2.7 (retest when rules change; trim scaffolding on a model upgrade was `test (later)`) are carried. Lessons 7–11 of the 2026-10-03 run, about training people, are not rows. Decision cells are empty.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | When a rule is a bare imperative, add the one-line reason. Leave skills that already state the reason. No bulk rewrite. | Modelling externalizes heuristics and control processes [P: 1991 lines 759–761; 1987 lines 1196–1199] | `delegation.md:11` "Why: a brief that carried a task missing my intent…". `py-rules/SKILL.md:19–21` the `__future__` ban is followed by "(it changes evaluation semantics and is no longer needed)." `py-rules/SKILL.md:27` "An explicit `Any` needs a comment saying why." `rg -n -i 'why\|because' ~/gitClones/dotclaude/config/rules` has no hit in `git-workflow.md`, `information-report.md`, or `failure-evidence.md`. `single-source-of-truth.md:8` "say why in one line." `engineering-discipline.md:45` "because it is necessary, not golfed". | adopt — carried from INTEGRATION 2.3: on the next edit of a bare rule, no bulk rewrite | a few lines, loaded every session | |
| 2 | Add a worked example only for a move a rule cannot state. Leave `py-rules` as rules. | Same-structure algebra problems only [P: Sweller & Cooper abstract]. Extra guidance can hurt once schemas exist [P: Kalyuga lines 287–301, 411–413]. Sibling trial: with no skill, section checks pass 68% versus 98% with the full skill [P: `research/2026-10-04-scaffold-fading-py-rules/README.md` lines 16–18] | `rg -n '```' ~/gitClones/dotclaude/config/skills/python-engineering/py-rules/SKILL.md` finds no fenced example. The file is rules with reasons (lines 14–77). | skip — the algebra result is for novices on same-structure problems; this skill's rules already change the code, and an example block was not the treatment | 0 | |
| 3 | When a rule or skill changes, or the model changes, retest, and trim only what the test says is redundant. | Fading beat an abrupt switch on near transfer [P: Renkl general discussion]. Guidance should be tailored to experience [P: Kalyuga lines 411–413]. Diagnosis before more support [P: 1991 lines 780–782] | Not present. `rg -n -i 'fade\|scaffold\|worked.example\|regression\|eval set\|model upgrade'` over `config/rules`, `config/hooks`, and `~/.claude/CLAUDE.md` found nothing. Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`. `jq 'has("sandbox")'` on `~/.claude/settings.json` is false. Keys include `permissions`, `hooks`, `statusLine`, `enabledPlugins`, `effortLevel`. | test — carried from INTEGRATION 2.7: later, once there is a small eval set. The sibling trial is one skill and one model; it is not a harness in the config, and its cut list is not adopted here | an eval harness | |
| 4 | Add a rule only after a transcript shows the miss. | Scaffolding requires accurate diagnosis of the current skill [P: 1991 lines 780–782] | `writing-amazing-skills/SKILL.md:4` `disable-model-invocation: true`. Lines 27–29: "Write each rule from a transcript" and "A rule with no transcript behind it legislates for a problem you do not have." | skip — already the skill-authoring stance, and that file is not loaded as a model-invoked skill | 0 | |

Practices about training people stay off this config: the 2026-10-03 lessons 7–11 (tutor prompts, an articulation gate, scheduled unassisted practice) and the classroom methods articulation, reflection, and exploration. `INTEGRATION.md` already set lessons 7–11 aside. A `teach` skill directory exists; this run did not read it.

`~/.claude/CLAUDE.md` (32 lines) has no match for `rg -n -i 'why|because|fade|scaffold|example|eval'`.

## Unverified / caveats

- The 1989 chapter body was not obtained. The Taylor & Francis file is the product page. Method claims are from the 1987 report and the 1991 article, which calls itself a different version of that chapter [P: 1991 lines 48–50].
- [U] That the copied 1987 PDF, 1991 PDF, and Kalyuga PDF are byte-identical to the URLs in the index. The quoted paragraphs were read in the extracts of those copies.
- `Collins.pdf` is a scan. Quotes from it are from the OCR text layer (hyphenation and character errors). The clean wording of the six methods is the 1987 and 1991 extracts.
- The 2006 contents page was not saved. The scan is chapter 4 by Collins alone, pages through 60; the 2014 contents list a different chapter. Calling the scan the 2006 chapter is that comparison.
- Renkl et al. 2002: far transfer was not a stable result; the authors limit generalisation to mathematized worked examples [P: lines 1106–1119]. One F statistic in the Experiment 2 extract (correctness of steps, F = 1.62 with p < .05) is internally inconsistent and is not used.
- Sweller & Cooper 1985: the benefit they report is for problems identical in structure to the study set [P: lines 65–66].
- Kalyuga 2003 is a review. The worked-example and fading experiments it discusses are [P] here only where this run saved Sweller & Cooper 1985 and Renkl et al. 2002. Other studies named in the review stay inside the review.
- Expertise reversal is a human working-memory result. The sibling trial is the local measurement for one skill, and its own confidence is low to medium [P: that README].
- Kirschner & Hendrick 2020 is [S].
- The Anthropic prompting page was copied and not used.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`. Not a trial. Do not rerun `research/2026-10-04-scaffold-fading-py-rules/`.
2. Copy the five files named in `fetch-log.md` "Local copies" from `research/2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/sources/`, or fetch the URLs in `sources/INDEX.md` with `bin/fetch-url -o <run>/sources`. Fetch the three open PDFs (METU `Collins.pdf`, the Renkl course PDF, the Sweller course PDF) and the 2014 front matter the same way. The Taylor & Francis chapter URL returns an HTML product page.
3. `bin/totext` on the PDFs. Confirm: 1987 lines on modelling/coaching/fading and the fading sentence; 1991 lines 48–50, 118–120, 759–782; Sweller & Cooper abstract (same-structure limit); Renkl near-transfer results and the general-discussion limit to near transfer; Kalyuga abstract and the tailoring sentence (lines 411–413); 2014 front matter, first edition 2006, chapter 6 at page 109.
4. Re-read `~/gitClones/dotclaude/config/rules/delegation.md`, `skills/python-engineering/py-rules/SKILL.md`, and `skills/writing-amazing-skills/SKILL.md`. Same result means: (a) modelling, coaching, and fading are in the 1987 text and still in the handbook chapter; (b) the experimental support that was read is worked examples for novices on same-structure problems, fading for near transfer, and expertise reversal; (c) one `adopt` row, the reason-on-a-bare-rule row carried from INTEGRATION 2.3; (d) the retest/trim row stays `test`, carried from 2.7, with the sibling trial cited and not turned into a cut list. Wording can differ.

## Deviations

- Planned to fetch the 1989 chapter if an open copy existed. Done: the Taylor & Francis URL returned the product page (`isFree` false). ResearchGate was request-only in the search results and was not fetched. No Archive copy of the Resnick volume turned up. Method quotes are from 1987 and 1991.
- Planned a later Collins chapter (2006 or 2014) if open. Done: the METU PDF is the single-author chapter 4 scan; the 2014 chapter body was not obtained. The 2014 front matter was fetched to show the scan is not that chapter.
- The Anthropic HTML was on the copy list and was not cited.
- Wood, Bruner & Ross 1976 was not searched. Scaffolding and fading are stated in the saved Collins texts.
- WebSearch call times were logged in one batch at 2026-10-04T22:21:39+03:00 after the calls returned.
- `Collins.pdf` was extracted with the OCR text layer `bin/totext` found. It was not re-run with `--ocr`.
- The session prompt said to set `Status: done` after `check-run` passed. The contract, as it stands at the end of this run, says an agent that finishes sets `review`, and `done` needs a `Reviewed by:` line that this run does not have. Header is `review`.

## Amendments

None.

## Relation to earlier runs

Agrees with `../../2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/` on the six methods and on fading as gradual withdrawal: that run took those from the 1991 article, and this run finds the same sentences in the 1987 report and in the handbook chapter. It did not obtain the 1989 chapter either. This run drops that run's deliberate-practice and deskilling material, and it does not treat few-shot results on later models as evidence from this field. Sweller & Cooper 1985 and Renkl et al. 2002, which that run had only through Kalyuga, are now saved.

Agrees with `INTEGRATION.md` rows 2.3 and 2.7, and with its line that cognitive-apprenticeship lessons 7–11 are not about this config.

Cites `research/2026-10-04-scaffold-fading-py-rules/` and does not redo it. That trial's verdict, read in its README: with no skill, section checks pass 68% versus 98% with the full skill; removing any one section moves its own checks by 0 to 20 points; Data modeling is load-bearing; Idioms, Types, Testing, and the pointer sections are cuttable; Baseline and Tooling are "shorten or keep"; confidence low to medium [P: that README lines 16–18]. For this skill the whole text is not redundant. That is why row 3 stays `test` and does not adopt those cuts.
