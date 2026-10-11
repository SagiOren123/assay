# Amendment 1 protocol — Issue 9 re-test

Written: 2026-10-06T15:47:38+03:00, before any model call of this amendment.

**Question.** Measured against the actual standard (ASD-STE100 Issue 9, `sources/ASD-STE100_ISSUE9.pdf`, sha256 `d1f4ea9e…a166431`), does the upstream skill beat the one-line prompt "Write 80% of the way to ASD-STE100." or no prompt?

**Arms (3).** `none`; `ste80x` = system prompt "Write 80% of the way to ASD-STE100." (the user's wording; "Write" added as the verb; the 10-02 `ste80` said "about 80%"); `skill` = upstream `7d4a135` SKILL.md + writing-rules.md, as on 10-02. All three are regenerated fresh into `out-issue9/` so the writer model is the same for every arm. Same 8 items, task text and writer call as `run.py`.

**Metrics.**
1. Facts kept / distorted, reader score, upstream lint hard count, words: `run.py`'s functions, unchanged.
2. **Dictionary hits (Rule 1.1):** words in the text that Issue 9's dictionary lists only as not approved (lowercase headword, no approved headword of the same spelling); simple -s/-es/-ed/-d/-ing forms fold to the headword. Code spans and fences skipped. Deterministic; per 100 words. Blind to part of speech and to technical nouns/verbs (Rules 1.5, 1.12), so it counts candidates, not proven violations.
3. **Issue 9 judge:** Opus gets the 9 "Summary of the rules" blocks (Part 1) and the text; lists each violation of Sections 2–9 and Rules 1.2–1.4, 1.7, 1.13 with a quote. Word approval is left to metric 2. Software terms count as technical nouns/verbs.
4. **Blind rank** of the 3 versions per item, same instruction as `run.py`.

**Decision rule (fixed now).** The skill earns a place only if it has fewer Issue 9 violations (metric 2 and 3, per 100 words) than `ste80x` on at least 6 of 8 items **and** is not worse on facts kept, reader score or mean rank. Otherwise the 10-02 decision ("no skill; use a one-liner") stands. n = 8, one sample per cell: differences of one item are noise.
