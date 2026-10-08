# Digest: Agans, Debugging: The 9 Indispensable Rules

- **Identity:** David J. Agans, *Debugging: The 9 Indispensable Rules for Finding Even the Most Elusive Software and Hardware Problems*, AMACOM, © 2002, ISBN 0-8144-7168-4 [P] (pdf p7). File `sources/agans-debugging.pdf`, 106 pages (pdfinfo).
- **Pages read:** pdf p1–106, all: TOC, front matter, Chs 1–15, list of figures and sidebars. Read via `bin/prep-read`, 7 chunks.
- **Citation note:** printed page = pdf page − 6 (pdf p16 = printed p10). Claims are cited by printed page.
- **Evidence type overall:** the author's experience and war stories from 26 years of hardware and software work. The rules began as a one-page "Ten Debugging Commandments" sheet at Gould in 1981 (pdf p8). There is no data and no cited studies. The book claims the rules are "universal ... fundamental ... essential" (p96), backed only by those stories and by reviewers' reactions (p5) [P].

## Patterns and guidelines

| # | Item | What it says | Where | Evidence type |
|---|---|---|---|---|
| A1 | Understand the system; look it up | Read the manual and the whole data sheet: "the function that you assume you understand is the one that bites you" [P]. "Don't guess. Look it up." Don't trust memory for details [P]. | Ch 3, p10–16 | experience |
| A2 | Make it fail | Reproduce, for three reasons: "So you can look at it ... focus on the cause ... tell if you've fixed it" [P]. Write each step down and follow your own procedure. Start from a known state [P]. | Ch 4, p17–19 | experience |
| A3 | Stimulate, don't simulate | Automate or amplify the conditions, but "try to avoid simulating the failure mechanism itself" [P]. A "seemingly identical environment" is not identical [P]. | p19–21 | experience |
| A4 | Intermittent bugs: log every run, find the signature | Capture a debug log on every run and compare bad runs with good ones. Find a sequence that always goes with the failure, then test the fix until that sequence occurs. Don't trust statistics [P]. | p21–24 | experience |
| A5 | "That can't happen" | Make it fail in front of the doubter [P]. "'That can't happen' is a statement made by someone who has only thought about why something can't happen and hasn't looked" [P]. | p24–25; p79 | experience |
| A6 | Quit thinking and look | Months were lost "because we guessed at the failure instead of looking at it" [P]. "Keep looking until the failure you can see has a limited number of possible causes to examine." [P] A good debugger is measured by "how few bad guesses you actually act on" [P]. | Ch 5, p28, p32–33 | experience |
| A7 | Guess only to focus the search | Confirm a guess by seeing the failure before fixing. The one exception is a likely and cheap fix (the light bulb) [P]. | p38 | heuristic |
| A8 | Instrument; watch Heisenberg | Build in switchable, fielded logs (timestamp, module, type, expected vs actual). After adding instrumentation, "make it fail again" [P]. | p33–37 | experience |
| A9 | Divide and conquer | "it's the only rule that actually involves finding the problem" [P]. Successive approximation needs a known range and knowing which side of the bug you're on [P]. Start from the bad end. Use easy-to-spot test patterns. Fix known bugs and noise first, but not aesthetics [P]. | Ch 6, p42–47 | method |
| A10 | Change one thing at a time; back out what didn't help | A failed "fix" left in place broke the audio. "When his change didn't fix the problem, he should have backed it out immediately" [P]. "if you think you need a shotgun to hit the target, the problem is that you can't see the target clearly" [P]. | Ch 7, p48–51 | experience |
| A11 | Compare with a good one; what changed since it worked | Diff a good log against a bad one from the same machine on consecutive runs [P]. Bisect versions: test older versions until the failure goes away, then confirm the next version fails [P]. A change may only *expose* an old bug: "plug the hole" [P]. | p51–54 | method |
| A12 | Keep an audit trail | "write down what you did, what order you did it in, and what happened as a result. Do this every time." [P] Annotate logs with symptoms; correlate by synchronized timestamps; "Never trust your memory with a detail—write it down" [P]. | Ch 8, p55–59 | experience |
| A13 | Check the plug | "Never trust your assumptions, especially when they're at the heart of some unexplainable problem." [P] "Are you even running the code you think you're running?" [P] Test the tool: "print a message in any case, and just make it say whether the event occurred or not" [P]. | Ch 9, p62–65 | experience |
| A14 | Fresh view; report symptoms, not theories | Ask for insight, expertise or experience. "If you go to somebody fresh and lay a theory on her, you drag her right down into the same rut" [P]. "You don't have to be sure": report fishy data anyway [P]. Experts can be wrong ("Hm. That's a bug.") [P]. | Ch 10, p66–70 | experience |
| A15 | If you didn't fix it, it ain't fixed | "take the fix out. Make sure it's broken again. Put the fix back in. Make sure it's fixed again." [P] "It never just goes away by itself" [P]. If you can't reproduce it, ship instrumentation to catch it in the field [P]. Fix the cause, then fix the process [P]. | Ch 11, p72–75 | experience |
| A16 | Verify what the helper did | At a help desk, "have them tell you what they did, rather than just asking them if they did what you asked" [P]. Label logs; verify every assumption [P]. | Ch 14, p93 | experience |
| A17 | Reflect after each incident | "think about each debugging incident after it's over. Were you efficient? ... what might you do differently next time?" [P] | Ch 15, p95 | opinion |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Debugging procedure (`debug`)** (A2–A15) | skill | Use when: a bug, failing test or wrong output whose cause isn't known after one look. Steps: (1) reproduce from a known state, recording exact steps (make it fail; stimulate, don't simulate); (2) check the plug: right code, build, env, config, tool? (3) look, don't guess: instrument and narrow until few causes remain; guess only to choose where to look; (4) divide and conquer from the bad end, or bisect commits (`git bisect`) if it worked before; (5) one change at a time, backing out any change that didn't help; (6) audit trail of each hypothesis, action and result in the reply; (7) fix toggle: fix → remove → fails → restore → passes; (8) fix the cause, and record the process gap (C29). Output: repro steps, the trail, root cause, toggle evidence. **not covered:** no debug skill in dotclaude (skills list @13b8bb2). engineering-discipline §1 (2–4 candidate causes) and §4 (reproducing test) and `verify` cover pieces only. | New C35. High convergence: Agans (whole book), Hunt & Thomas P14 (debugging topic: "that's impossible" is wrong; watch the reporter reproduce; failing test before fix), Beck XP X13 (C29), Martin M20 (don't dismiss failures as one-offs). Kernighan & Pike, next, has a debugging chapter. |
| **Fix toggle: prove *your* change fixed it** (A15, A10) | strengthens C22, C15 | — | C22 says don't keep coincidental fixes; Agans gives the check (remove, see fail, restore) and adds: back out any change that didn't help. |
| **Symptoms, not theories, in a hand-off** (A14) | strengthens `delegation.md` (rule) | Use when: the agent briefs a subagent or a fresh session to investigate a failure. Do: give symptoms, conditions, what is and isn't intermittent; state any theory separately and marked as the agent's own. **partly covered:** delegation.md asks for goal, scope, output and budget, but says nothing on theory contamination | Fold into C35 step "fresh view", plus a one-line note for `delegation.md`. Single source. |
| **Escaped defect: fix the cause and the process** (A15) | strengthens C29 | — | Fix the process ("four bolts instead of two"), the same as XP's "why wasn't it caught". |
| **Am I running the code I think I am?** (A13) | inside C35 | — | An agent failure mode: stale build, wrong venv, an old binary on PATH, a cached chunk (Inference). |

## Disagreements recorded

- **Fix the noise vs leave it alone:** Agans says fix known bugs and noise first because "Bugs defend and hide one another" (p46–47), but not aesthetic issues ("GOTOs ... leave them alone", p47). This is consistent with engineering-discipline §3, which limits unrelated cleanup. It conflicts with the Boy Scout rule (Martin) only for aesthetic changes (Inference).
- **Delete debug instrumentation?** Agans keeps ad hoc instrumentation around, "comment or '#ifdef' it out instead of deleting it" (p35), and "Never throw away a debugging tool" (p25). Clausen (Ch 8) and Martin (G9) delete commented-out code and rely on version control. The disagreement is partly a matter of era (2002, weaker VCS habits) (Inference).
- **Log diffing can't be automated:** Agans, in 2002, says finding the bad difference "isn't something you can ... write a program to do" (p52). An LLM agent is the kind of diffing engine he ruled out, so this claim no longer holds (Inference).

## Exemplar trace

- No dotclaude skill cites Agans. engineering-discipline §1 "list 2–4 candidate causes and what each predicts" is a hypothesis-first step. Agans would put looking first: "Guess only to focus the search" (p38). The two fit together if the candidate causes are used only to decide where to look (Inference).

## Aged badly or does not transfer (Inference)

- Hardware-specific tools (scopes, analyzers) and the help-desk chapter. The rules themselves are tool-neutral and transfer.
- "Can't automate log comparison" (p52), as above.

## Side questions

- **Q3:** no TDD discipline. The closest is reproducing first (p18) and the fix toggle (p72).
- **Q1, Q2, Q4–Q8:** not stated in the source.

## INDEX.md check

Row "`David_J._Agans-Debugging-…2002.pdf`": "Agans, *Debugging: The 9 Indispensable Rules*, AMACOM, © 2002 | 106 | Nine rules: understand the system, make it fail, …":
- all confirmed [P]: AMACOM © 2002 (pdf p7); 106 pages (pdfinfo); the nine rules as listed (p9).
- could add: "no data; war stories; Ch 14 help desk variant".
