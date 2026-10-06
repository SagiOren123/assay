Written: 2026-10-04T22:08:21+03:00
# Protocol: capability-based security and agent permissions

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Capability-based security (KeyKOS 1980s, object-capabilities, the E language): "authority comes from what you were handed". A model for agent permissions and sandboxing. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets; do not dump allow-rule contents if they look like paths to private data (a count is enough). Confirm whether `sandbox` is set.
- Carry `research/2026-10-03-hidden-gems/INTEGRATION.md` cluster 4 and do not re-litigate: 4.1 skip (defaultMode auto, prompts already rare); 4.2 sandbox was test (may break workflows); 4.3 lethal trifecta decide together with 4.2. Re-check the live keys and report whether sandbox is present.
- Judgments that apply capability doctrine to agents are labelled inference.
- Primary papers for [P] claims about the field: Dennis and Van Horn, a KeyKOS primary, Miller on E / object-capabilities. Blog posts are not [P] for what that field claimed.

## Planned sources

Reuse by copy (log path + sha256; record the exact URL in INDEX, looked up if the old INDEX says unknown):

From `research/2026-10-03-hidden-gems/2026-10-03-capability-security/sources/`:

1. `SRL2003-02.pdf` (+ `.txt`) — Miller, Yee, Shapiro, "Capability Myths Demolished", SRL2003-02, 2003.
2. `Watson.pdf` (+ `.txt`) — Watson et al., "Capsicum: practical capabilities for UNIX", USENIX Security 2010.
3. `201406-isca2014-cheri.pdf` (+ `.txt`) — Woodruff et al., CHERI, ISCA 2014.
4. `klein-sosp09.pdf` (+ `.txt`) — Klein et al., seL4, SOSP 2009.
5. `sel4-About.html` — https://sel4.systems/About/
6. `camel-2503.18813.pdf` (+ `.txt`) — CaMeL, arXiv:2503.18813.
7. `camel.html` — Willison, 2025-04-11. Secondary for the field; primary only for what that page says.
8. `the-lethal-trifecta.html` — Willison, 2025-06-16. Same marking.
9. `KK.html` — cap-lore KeyKOS notes. Secondary unless the file is itself a Hardy paper.
10. `WASI-README.md`, `WASI-Capabilities.md`, `WASI-capabilities.md` — WASI capability notes.

From `research/2026-10-03-foundational-software/sources/` (cited by the old run, not stored in its `sources/`):

11. `ConfusedDeputy.html` — Hardy, "The Confused Deputy", OSR 22(4), 1988.
12. `markm-thesis.pdf` if the file is on disk — Miller, *Robust Composition*, Johns Hopkins, 2006.

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources` for the gaps the old run left:

13. Dennis and Van Horn, "Programming Semantics for Multiprogrammed Computations" (CACM 9(3), March 1966, and/or the MIT Project MAC technical report of the same paper). ACM DL returned 403 in the old run; try an open copy.
14. A KeyKOS primary: Norman Hardy, "KeyKOS Architecture", *Operating Systems Review* 19(4), 1985, or the cap-lore / Agorics architecture text if that is the paper. The old cis.upenn.edu URL was 404.
15. Miller's E / object-capability primary if the thesis file is missing: the thesis, or "E" language documents that state POLA and "authority from what you were handed" in Miller's own words (erights.org). Myths 2003 is already item 1.
16. Exact URLs for items whose old INDEX said unknown, via one web search each, then a fetch only if the copied bytes should be replaced. Do not replace a good local copy with a block page.

Gap fillers only if 13–15 fail: a university or author mirror of the same document, logged as a mirror. Do not substitute a blog summary.

## Search plan

- After this file is written, copy the local files and hash them. Then typed canonical URLs (`dl.acm.org`, `erights.org`, `cap-lore.com`, `usenix.org`). On block or 404: `bin/fetch-url` fallbacks, then one web search for an alternative copy of the same document; log the query verbatim with the tool name.
- Extract new PDFs and HTML papers with `/home/sagi/gitClones/assay/bin/totext`. Cite the original; `.txt` line numbers are locators.
- Local discovery after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for sandbox, permissions, defaultMode, allow/deny/ask counts (not values), capability, POLA, trifecta, and untrusted content.

## Inclusion / exclusion

- Include: Dennis and Van Horn if obtained; a KeyKOS primary (1985 architecture or 1988 confused deputy); Miller thesis and/or Myths 2003; at least one post-2000 primary (Capsicum, seL4, or CHERI) that restates a rule from the earlier papers; local config files as primary for "what the config does now".
- Exclude: Wikipedia and blog posts as [P] for the field's claims; agent-analogue claims presented as if the 1966 or KeyKOS papers stated them; re-deciding lessons INTEGRATION.md already marked skip / test / decide-with-4.2.
- A practice "stayed solid" only if the same rule is in a primary from 1966–1988 and in a primary from 2003 or later. If the early paper was not obtained, say so and do not claim decades of stability for that rule.

## What the README must answer

Verdict up front: which practices are still the field's own claims, with confidence, and how many config rows are `adopt` (may be zero). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Carry 4.1–4.3. Practices aimed at other audiences go in one line under the table.
