---
name: contract-review
description: Audit research/CONTRACT.md for wording, one voice, one reading, agreement with its tools, and noise; report findings, then apply them after the user says go.
disable-model-invocation: true
---

# Contract review

`research/CONTRACT.md` is the base every research run follows. This skill audits it; it does not add rules.

1. **Spawn the `contract-auditor` agent** (`.claude/agents/contract-auditor.md`: Opus, high effort, read-only tools) to do the audit, not the session that edited the contract. It reads steps 2 and 3 of this file itself.
2. **Checklist.** Each finding names its check number.
   1. **Duty words.** In rule sentences (not headings, quotes, code, or Review questions), duties use `must`, `must not`/`never`, and `may`. Flag `should`, `shall`, `required`, `optional`, `can`/`cannot`, `is allowed`, and soft words ("try to", "ideally").
   2. **One word for one thing.** Each concept keeps one term (e.g. run, verdict, Same result, amendment); take the terms from the contract itself. Flag a synonym used for the same thing, and one word used for two things.
   3. **One voice.** Rules speak to the run's author, as an instruction or with a duty word. A section for another role (QA, reproducer, user) names that role in its heading. Table cells and code blocks count as rules; their column header supplies the duty word. Flag rules written as description ("It is…") where an instruction is meant.
   4. **Matches the tools.** Compare against the files, not the prose:
      - the Status values in the A2 header = the Status-values paragraph = `STATUSES` in `bin/runheader.py`;
      - the skippable list names every element `bin/check-run` checks (`ELEMENTS` keys, plus `protocol` and `fetch-log`) and each A3 element it does not check (e.g. same result);
      - the Enforcement section describes what `bin/check-run` actually checks, and so do its docstring and `--help` text;
      - the version in the title = the contract version in `bin/check-run`'s `VERSION`;
      - copies of the Status set or version elsewhere agree, or are flagged as copies to replace with a pointer: `rg -n 'abandoned|contract v[0-9]|\bv0\.[0-9]' bin CLAUDE.md README.md research/README.md $(fd -t d '^scripts$' research)`. A copy that must keep a value (e.g. the README badge) goes under "Needs a decision".
   5. **No noise.** Flag dated history or incident stories inside rules (they belong in the dated Amendments of `research/2026-10-04-research-scheme/README.md`), a rule stated twice, more than one example per rule, a reason longer than one clause, and a list of incident-specific cases ("including X and Y") where one general rule would cover them; propose that rule.
   6. **One reading.** Flag a sentence two careful readers could apply differently (unclear "it"/"so"/"this", the scope of "only", which section a reference means). Give both readings and propose the one the other rules or `bin/check-run` imply; if neither does, mark `changes meaning? yes`.
   7. **Even citations.** A rule that cites a standard names it and the section (e.g. "OECD GLP II.8.1.2"). Flag rules of the same kind where some cite and some do not; propose "cite or drop", never an invented citation.
3. **Report format.** One row per finding, worst first:

   `| line | check | quote | problem | proposed text | changes meaning? |`

   A fix must keep the rule's meaning. A finding whose fix would change meaning is marked `yes` and listed under "Needs a decision"; it is never applied as a wording fix. End with counts per check and what was not checked.
4. **Show the report to the user and stop.** Re-check two findings yourself before relaying (the report is a claim, not evidence).
5. **After the user says go:** apply the approved rows only. If a fix touches what `bin/check-run` checks or says (code, `--help`, docstring), change both in the same step. Add one dated line to the research-scheme Amendments: what was reworded and why.
6. **Verify:** run `bin/check-run` on every run with a `Contract:` header (`rg -l '^Contract: v' -g README.md research | xargs -n1 dirname`) before and after the edits; done when there are no new failures. `rg -n -w 'should|shall|required|optional' research/CONTRACT.md` shows only quotes, code, headings, or Review questions. Report what passed and what did not.
