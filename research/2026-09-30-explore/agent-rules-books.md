# ciembor/agent-rules-books

2.9k stars, MIT, v0.6 (2026-09-09). The clone at `repos/agent-rules-books` is current (`893a88a`).

- **What it is**: rule sets distilled from 16 books. Each ships in three sizes: `full` (about 370–430 lines), `mini` (about 50) and `nano` (about 35). Since v0.6, every book directory has a 10-line `SKILL.md` that loads the `mini` file and points to `full`. There is a `_rule-workbench/` for provenance and compatibility checks between books.
- **Adds to / replaces**:
  - It is already the source for `custom/skills/refactoring-pass` (Fowler) and `custom/skills/legacy-code-changes` (Feathers). Both are `installed: false` in `config/skills/custom.yaml`.
  - **Drift check (09-30)**: both custom `reference.md` files match upstream `full`, apart from straight vs curly quotes and the dropped `# OBEY …` H1. The custom `SKILL.md` bodies match `mini`, apart from the upstream "When to use" paragraph (the custom frontmatter `description` covers it). Nothing to pull.
  - `a-philosophy-of-software-design` overlaps `codebase-design` and `improve-codebase-architecture` (installed; deep-module vocabulary). It adds nothing they lack.
  - `release-it`, `designing-data-intensive-applications` and the DDD sets are outside the Python/TS/shell stack.
- **Verdict**: **reference**. It is the upstream for two custom skills, and v0.6 changed nothing you use. Keep the clone and the existing `REPOS.md` label.
- **Proposed changes** (proposals only):
  1. `custom/skills/refactoring-pass/reference.md` and `custom/skills/legacy-code-changes/reference.md` line 3: the source links use `tree/master`, but the default branch is `main`. Change them to `tree/main`. They work today only if GitHub redirects the branch rename; not verified.
  2. None to trackers or TOOLS.md. §5's "Applied 09-29" label is still accurate.
- **Trial matchup**: n/a.
- **Sources**:
  - `repos/agent-rules-books/README.md`, `CHANGELOG.md`
  - `repos/agent-rules-books/refactoring/`, `working-effectively-with-legacy-code/`
  - Diffs against `custom/skills/refactoring-pass/{SKILL,reference}.md` and `custom/skills/legacy-code-changes/reference.md`
  - https://github.com/ciembor/agent-rules-books
