# petergyang/no-ai-slop

11.6k stars, MIT, last push 2026-09-02. Cloned to `repos/no-ai-slop` (one code file, a plugin builder; no codegraph).

- **What it is**: a single skill. `skills/no-ai-slop/SKILL.md` is 97 lines and `eval.md` is 43 lines.
  - **Two modes**: **Edit** (the default: minimum effective edit plus a "What changed" section) and **Detect** (quote each pattern with a short fix, no rewrite, and no guess about whether AI wrote it).
  - **Checklists**: a banned-word list, 20+ named patterns (binary contrasts, colon reveals, faux-insight setups, and others), the "portability test", and a pass/fail self-check in `eval.md` that runs before returning.
- **Adds to / replaces**:
  - It is an alternative arm for the §16 anti-slop trial. `humanizer` (`repos/humanizer/SKILL.md`, 397 lines, row `config/skills/content-writing.yaml` `humanizer`, `installed: false`, uncommitted) does the same job at about 4× the size.
  - Detect mode complements `custom/skills/sharpening-wording` and `receipts`: it names patterns with quotes and doesn't rewrite. `information-report.md` already bans preamble and wrap-up, but only in chat replies.
- **Verdict**: **trial**. This revises §16's "passed". At a quarter of `humanizer`'s size it is the cheaper arm, and its detect-only mode suits a user who runs no prose skill today. Measure it; don't install it yet.
- **Proposed changes** (proposals only):
  1. Trial table §16 row: add `no-ai-slop` as a 4th arm (row below).
  2. If it wins: add a `content-writing.yaml` row `no-ai-slop` (`source: repos/no-ai-slop/skills/no-ai-slop`), add its clone line to `REPOS.md`, and drop the `humanizer` row and clone.
  3. Until the trial runs, keep the clone.
- **Trial matchup**:
  - **Arms**: no skill (`information-report.md` only) · `sharpening-wording` · `humanizer` · `no-ai-slop`.
  - **Question**: do you need a prose skill at all, and if so which? Is the 97-line skill as good as the 397-line one?
  - **Measure**: blind-graded before and after rewrites of the same drafts, plus input tokens per run, plus detect-mode precision (quoted patterns a grader agrees with).
- **Sources**:
  - `repos/no-ai-slop/skills/no-ai-slop/SKILL.md`, `eval.md`, `README.md`
  - `repos/humanizer/SKILL.md` (for size)
  - https://github.com/petergyang/no-ai-slop
