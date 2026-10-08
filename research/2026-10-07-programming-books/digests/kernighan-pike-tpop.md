# Digest: Kernighan & Pike, The Practice of Programming

- **Identity:** Brian W. Kernighan and Rob Pike, *The Practice of Programming*, Addison-Wesley, © 1999 Lucent Technologies, ISBN 0-201-61586-X, 2nd printing May 1999 [P] (pdf p4). File `sources/kernighan-pike-tpop.pdf`, 272 pages (pdfinfo), converted from a DjVu scan with an OCR text layer. Code listings are partly garbled or missing in the text; prose is readable.
- **Pages read:** pdf p1–262, all: front matter, Preface, Chs 1–9, Epilogue, the Collected Rules appendix (p249–251) and the first index page. The index (pdf p263–272) was skimmed (confirmed index-only by its shape). Read via `bin/prep-read`, 13 chunks.
- **Citation note:** the offset is not constant in this scan: pdf p13 = printed p2 (−11), p130 = p121 (−9), p167 = p159 (−8), p200 = p193 (−7), p260 = p255 (−5) (found by QA, checked 2026-10-07). Claims are cited by printed page; to find one, read the page footer, not a fixed offset.
- **Evidence type overall:** experience from Bell Labs (Unix, Plan 9, Awk, Sam), with worked examples measured on the authors' own machines (the Markov timing table, p81; the spam-filter profiles, p172–174). Incidents are cited from the press (Mars Pathfinder p121–122, USS Yorktown p142, Ariane 5 p157), plus Knuth 1971 on profiling [S via book] (p172). Advice is stated as rules (Collected Rules appendix).

## Patterns and guidelines

| # | Item | What it says | Where | Evidence type |
|---|---|---|---|---|
| KP1 | Style as habit; clarity over cleverness | "the goal is to write clear code, not clever code"; "Clarity is not the same as brevity ... The proper criterion is ease of understanding." [P] | Ch 1, p7–8 | experience |
| KP2 | Preserve the local style | "if you work on a program you didn't write, preserve the style you find there ... The program's consistency is more important than your own" [P] | §1.3, p11 | opinion |
| KP3 | Comments: don't contradict, don't comment bad code | "Don't comment bad code, rewrite it"; "When you change code, make sure the comments are still accurate." "Good code needs fewer comments than bad code." [P] | §1.6, p25–27 | experience |
| KP4 | Simplest algorithm first; upgrade only on measurement | "use a library or language feature if you can. Failing that, write or borrow a short, simple, easy to understand implementation. Try it. If measurements prove it to be too slow, only then should you upgrade" [P] | §2.10, p58 | method |
| KP5 | Build, then design; plan to throw one away | "It's hard to design a program completely and then build it ... The act of building forces one to clarify decisions that had previously been glossed over" [P]. The CSV prototype, tested on one source, "failed miserably" on a second [P]. | §3.9, p83; §4.2, p87–90 | experience |
| KP6 | Specification early, revised as you go | "The best approach is to write the specification early and revise it as we learn from the ongoing implementation ... Even for personal programs ... it encourages consideration of alternatives and records the choices made" [P]. | §4.3, p93 | experience |
| KP7 | Interface principles | Hide implementation details; "Choose a small orthogonal set of primitives"; "Narrow interfaces are to be preferred to wide ones, at least until one has strong evidence that more functions are needed ... don't fix the interface when it's the implementation that's broken"; "Don't reach behind the user's back"; same thing the same way everywhere; free resources in the layer that allocated them [P]. | §4.5–4.6, p103–108 | opinion + examples |
| KP8 | Errors: detect low, handle high | "the caller should determine how to handle an error, not the callee"; libraries should not just die or print; "Use exceptions only for exceptional situations" [P]. Diagnostics: "report the valid range of values. When possible, the text should be valid input itself" [P]. | §4.7–4.8, p111–114 | opinion |
| KP9 | Debugging: good clues | Reason backwards from the symptoms; look for familiar patterns; "Examine the most recent change"; "Don't make the same mistake twice. After you fix a bug, ask whether you might have made the same mistake somewhere else" [P]; "Debug it now, not later" (Mars Pathfinder resets ignored before launch) [P]; "Read before typing ... chances are that you don't know what's really broken and will change the wrong thing" [P]; explain to a teddy bear [P]. | §5.2, p119–123 | experience |
| KP10 | Debugging: no clues | Make it reproducible "with a button push"; shrink the input by binary search; "Each test case should aim at a definitive outcome that confirms or denies a specific hypothesis" [P]; numerology; got-here output; self-checking code left in; logs; pictures; diff good vs bad runs; "Write trivial programs to test hypotheses"; "Keep records" [P]. | §5.3, p123–127 | experience |
| KP11 | Phantom bugs | "It is frustratingly easy to waste time chasing bugs that aren't there, because the test program is wrong, or by testing the wrong version of the program, or by failing to update or recompile before testing" [P]. Blame the compiler, library or OS last [P]. Non-determinism means "your code is using information that changes each time" [P]. | §5.4–5.5, p129–131 | experience |
| KP12 | Other people's bugs | Make sure it is genuine and new (latest version); a minimal, self-contained repro with versions; "Send the kind of bug report you'd like to receive yourself" [P]. | §5.7, p135–136 | opinion |
| KP13 | Testing as you write | Boundary conditions ("most bugs occur at boundaries"); pre/post-conditions; assertions; defensive "can't happen" checks; check error returns; "The one guaranteed wrong answer is to ignore the problem" (USS Yorktown) [P]. | §6.1, p140–143 | experience + incident |
| KP14 | Systematic testing | Test incrementally; simple parts first; "Know what output to expect ... if you don't, you're wasting your time"; inverses; conservation properties; compare independent implementations; coverage [P]. "it can be much easier to verify a property of the output than to create the output itself" [P]. | §6.2, p145–148; §6.8, p161 | method + experience |
| KP15 | Regression baseline must be correct | "If an erroneous answer ever sneaks into a regression test, it's very hard to detect ... check the regression test itself periodically" [P]. "give some thought to how to test the tests themselves" [P]. | §6.3, p150; §6.7, p160 | experience |
| KP16 | New bug → new test, seen failing | "If it was not found by an existing test, create a new test that does uncover the problem and verify the test by running it with the broken version of the code"; "Never throw away a test" [P]. | §6.3, p151 | rule |
| KP17 | Don't weaken the tester | A memset tester given to a library implementer was edited to skip values above 0x7F; the sign-extension bug then shipped [P]. | §6.4, p153 | incident |
| KP18 | Stress, malicious and standard nasty inputs | Machine-generated, random and malicious inputs; overflow (Ariane 5); keep a set of nasty files (empty, binary, huge lines, no newline) [P]. | §6.5, p155–158 | experience + incident |
| KP19 | Don't build on known bugs | "Don't keep on implementing new features or even testing existing ones if there are known bugs; they could be affecting the test results" [P]. | §6.6, p159 | rule |
| KP20 | Testing finds bugs, not proof | "The reason for testing is to find bugs, not to declare the program working" [P]; Knuth's "meanest, nastiest frame of mind" [S via book]. | §6.7, p159 | opinion |
| KP21 | Performance: don't; then measure | "the first principle of optimization is don't"; measure because "reasoning and intuition are fallible guides"; solve the right problem (the spam filter); "Once it was fast enough, we stopped; why over-engineer?" [P]. Keep the simple version as a baseline [P]. | Ch 7, p165–169, p187 | experience + measurements |
| KP22 | Portability by intersection; avoid ifdefs | "Use only features available everywhere"; "Avoid conditional compilation" (it is "almost impossible to test"); "there should only be a single source for a program ... Narrow the intersection, don't broaden the union" [P]. | §8.3, p198–201 | opinion |
| KP23 | Change the name if you change the specification | Different `echo` and `sum` behavior under one name ("the perfect portability disaster") [P]. "Maintain compatibility with existing programs and data" [P]. | §8.7, p207–209 | experience |
| KP24 | Notation and generated code; single point of truth | "If you find yourself writing too much code to do a mundane job ... maybe you're using the wrong language" [P]. Generate repetitive code from one source: "a 'single point of truth' from which other code is generated ... If instead there are multiple places, it is inevitable that they will get out of sync" [P]. | Ch 9, p215–221, p238 | experience |
| KP25 | Epilogue: simplicity, generality, evolution, interfaces, automation, notation | "Do the simplest thing that works ... Don't complicate them unless performance measurements show that more engineering is necessary" [P]. | Epilogue, p247–248 | opinion |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Sibling-bug sweep** (KP9, §5.8 p137) | rule (inside C35/C29) | Use when: a bug is fixed. Do: name the mistake as a pattern; search the codebase for the same pattern (`rg`, codegraph callers); fix or list each hit. Check: the reply states the search and its hits. **not covered** (engineering-discipline §4 asks for a reproducing test, not a sweep) | New C36. Convergence: K&P (p121: the same argv error took three rounds; p133; p137), Hunt & Thomas P15 ("same bug elsewhere", per that digest), Agans (flock-of-Vs story: terminated "the other signal lines on all of the chips", p80). 3 authors. |
| **Debugging procedure** (KP9–KP12) | strengthens C35 | — | Adds: examine the most recent change; read before typing; one hypothesis per test; phantom bugs (wrong version, stale build, broken test). This is a second full debugging chapter that converges with Agans. |
| **Test must fail on the broken code** (KP16) | strengthens C15 | — | The cleanest statement: verify a new test "by running it with the broken version of the code" (p151). |
| **Never weaken a tester** (KP17) | strengthens C26 | — | The incident shows the cost: the shipped bug. |
| **Properties, inverses, independent implementations** (KP14) | strengthens C21, C28 | — | Conservation, round-trip and diff against a slow reference; "know what output to expect". |
| **Check the regression baseline** (KP15) | strengthens C28 | — | Golden or snapshot files must be validated when created. Agents often regenerate snapshots to get green (Inference), so this pairs with C26. |
| **Change the name if you change the spec** (KP23) | strengthens C18 | — | Converges with Clausen §10.7 (version the entry point names) and Fowler's published-interface advice. |
| **Don't build on known bugs** (KP19; Agans A9) | strengthens C16 | — | Stop feature work while a known failure is open. |
| **Generate from a single source** (KP24) | covered | dotclaude `single-source-of-truth.md` ("locate its single authoritative home") | Exemplar trace: K&P state the same principle in 1999, with generation as the mechanism (Inference). |
| **Simplest algorithm; measure first** (KP4, KP21) | covered | engineering-discipline §2; `static-performance` ("Measure next") | — |

## Disagreements recorded

- **Interface width:** K&P prefer narrow interfaces "until one has strong evidence" (p105). Ousterhout prefers deep modules: a small interface over a large implementation, and generality ("somewhat general-purpose"). The two mostly agree on small interfaces; they part on how general to make them, where K&P say avoid generality until there is evidence (Inference).
- **Debuggers:** K&P rarely use debuggers beyond a stack trace and prefer print statements that "stay with the program" (p119). Agans' focus is instrumentation; neither prefers stepping. Consistent (Inference).
- **Keep debug code:** K&P leave `check()` in the source "commented out or controlled by a debugging option" (p125), as Agans does. Clausen and Martin delete commented-out code. The same split as in the Agans digest.
- **Comments:** K&P "Comment functions and global data" (p24) is a middle position between Martin/Clausen (minimal comments) and Ousterhout (interface comments first).

## Exemplar trace

- `single-source-of-truth.md` ↔ KP24 (Inference; not cited).
- `static-performance` "Measure next" ↔ KP21 (Inference).
- No dotclaude skill cites K&P.

## Aged badly or does not transfer (Inference)

- C-specific detail (macros, `gets`, bitfields, byte order, alloca) and 1999 performance numbers.
- "Text over binary" for data exchange still holds, and is relevant to agent artifacts (JSON/TSV logs).
- The portability chapter's ifdef-avoidance transfers as "one code path, tested everywhere".

## Side questions

- **Q3:** not a TDD book. The relevant test discipline is "Know what output to expect" (p146) and a new test verified against the broken code (p151) [P]. These complement the property-based item: conservation properties and inverses (p147–148, p161) [P].
- **Q1, Q2, Q4–Q8:** not stated in the source.

## INDEX.md check

Row "`B.W.Kernighan, R.Pike - The Practice of Programming.pdf`": "Kernighan & Pike, *The Practice of Programming*, Addison-Wesley, © 1999 (converted from a DjVu scan; has a text layer) | 272 | Style, interfaces, debugging, testing, performance, portability, notation":
- all confirmed [P]: © 1999 Lucent / Addison-Wesley (pdf p4); 272 pages (pdfinfo); chapter list (pdf p5–7); OCR text layer (code partly garbled).
- could add: "Collected Rules appendix p249–251".
