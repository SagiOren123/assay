Written: 2026-10-04T22:39:37+03:00
# Protocol: formal methods that stayed cheap enough to keep

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Old formal-methods tools that became cheap again. Model checking (SPIN, Alloy), property-based testing (QuickCheck, 1999) and Hoare-style contracts. LLMs now write the specs. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- `research/2026-10-03-hidden-gems/INTEGRATION.md` lists this topic under "Not about your config" as a per-project testing practice ("These stay as research; nothing to integrate."). Carry that decision. Do not re-litigate it. Override only if a live rule, skill, hook, or setting is itself a formal-methods or testing practice that this evidence would change.
- Judgments that apply a paper to agents or to the config are labelled inference.
- [P] only from a saved copy, with a cite. Blogs are not primary evidence for a practice that "stayed solid."

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-formal-methods-revival/sources/` (log path + sha256; record the exact URL from the old INDEX):

1. Eight arXiv abstract pages: `arxiv-2307.04346.html`, `arxiv-2310.01831.html`, `arxiv-2310.17807.html`, `arxiv-2404.00762.html`, `arxiv-2406.08467.html`, `arxiv-2409.13082.html`, `arxiv-2509.22908.html`, `arxiv-2510.09907.html`.
2. `property-based-testing.html` (Anthropic, 2026-01-14). A blog. Kept as a copy of the old run. Not used as [P] for a decades-solid practice.

The old run did not save the origin papers. Fetch those with `bin/fetch-url -o <run>/sources` (absolute path). Prefer the publisher PDF; on 403/404, one web search for an author or course mirror of the same paper, then that URL.

3. Hoare, C. A. R., "An Axiomatic Basis for Computer Programming", Communications of the ACM 12(10), October 1969. DOI 10.1145/363235.363259.
4. Holzmann, Gerard J., "The Model Checker SPIN", IEEE Transactions on Software Engineering 23(5), May 1997 (the SPIN paper the old run cited and did not read). DOI 10.1109/32.588521. If that PDF is blocked, the SPIN project's own description of the same tool (`spinroot.com`) is the fallback and is labelled as the project page, not as the 1997 paper.
5. Jackson, Daniel, "Alloy: A Lightweight Object Modelling Notation", ACM Transactions on Software Engineering and Methodology 11(2), April 2002. DOI 10.1145/505145.505149.
6. Claessen, Koen, and John Hughes, "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs". The question says 1999; the published version is ICFP 2000 (DOI 10.1145/351240.351266). Fetch the published paper. A 1999 preprint is in scope only if a search finds one; otherwise the date discrepancy is recorded, not papered over.

LLM-spec papers, full PDF rather than the abstract page, only for the two claims the question requires (LLMs writing properties and postconditions):

7. Vikram, Lemieux, Sunshine, Padhye, arXiv:2307.04346 (property-based tests).
8. Endres, Fakhoury, Chakraborty, Lahiri, arXiv:2310.01831 (natural language to postconditions).

Out of scope unless a sentence in one of the four origin papers cannot be understood without it: Dafny, Verus, TLA+, Frama-C, SPARK, CBMC, refinement types, and the other six arXiv abstracts. Those files are copied so the old run's bytes are in this folder; they are not re-reviewed.

## Search plan

- Copy the old `sources/` first and hash them. Then typed canonical URLs: ACM or IEEE DOI, then `arxiv.org/pdf/` for the two LLM papers. On block or 404: `bin/fetch-url` fallbacks, then one web search (tool name logged) for an author or university PDF of the same document.
- Extract with `bin/totext`. Cite the original; use `.txt` line numbers when quoting.
- Local discovery after the papers are saved: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, and `~/.claude/CLAUDE.md`, for property-based testing, QuickCheck, Hypothesis, Hoare, pre/postcondition, contract, model checking, SPIN, Alloy, invariant. `jq` keys only of `~/.claude/settings.json`.

## Inclusion / exclusion

- Include: the four origin papers as full documents (or an explicit failed-fetch note); the two LLM PDFs above if they download; local config files as primary for what the config does now.
- A practice "stayed solid" only if the rule is stated in the origin paper and the same rule is still the method that paper's tool or successor is built on, in a saved primary. If the later text was not obtained, do not claim the wording survived.
- Exclude: Wikipedia and blogs as [P] for a technical claim; the Anthropic post as evidence that a practice lasted decades; re-deciding the INTEGRATION line that this topic is a per-project testing practice with nothing to integrate; agent-analogue claims presented as theorems.

## What the README must answer

Verdict up front: which of these practices are still the ones the origin papers stated, and how many config rows are worth `adopt` (expected zero unless a live file is itself that practice). Then `## Fit with the user's config`: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Practices for other audiences in one line under the table.
