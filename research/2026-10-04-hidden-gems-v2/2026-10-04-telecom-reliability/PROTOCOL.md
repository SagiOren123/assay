Written: 2026-10-04T22:40:07+03:00
# Protocol: telecom reliability, SDL, and agent protocols

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Telecom reliability engineering. Bell Labs' five nines, SS7 signalling, ITU-T SDL state machines and protocol conformance testing. Protocols between agents, such as MCP. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- Carry, do not re-litigate: `research/2026-10-03-hidden-gems/INTEGRATION.md` places this topic under "Not about your config" ("mostly advice for MCP spec authors") and marks staged rollout of prompt/skill changes as skip (personal setup), row 2.8. `research/2026-10-04-state-machine-mindset/README.md` Relation section narrows the old run's normative-EFSM recommendation: that is a protocol designer's job; for a single-user config the cheaper rung (status field + guard) suffices.
- Judgments that apply telecom practice to agents or to this config are labelled inference.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-telecom-reliability/sources/` (log path + sha256; exact URLs from that run's INDEX):

1. `BSTJ_V43N05_196409_Part_1.pdf` + `bstj43.txt` — Bell System Technical Journal 43(5) Part 1, Sept 1964, No. 1 ESS. https://bitsavers.mirrorservice.org/magazines/Bell_System_Technical_Journal/BSTJ_V43N05_196409_Part_1.pdf
2. `BSTJ_V56N07_197709.pdf` + `bstj56-7.txt` — BSTJ 56(7), Sept 1977, No. 4 ESS. https://bitsavers.mirrorservice.org/magazines/Bell_System_Technical_Journal/BSTJ_V56N07_197709.pdf
3. `risks-9-63.html` + `.txt` — RISKS 9.63, AT&T "Technical background" on the 15 Jan 1990 slowdown. https://catless.ncl.ac.uk/Risks/9/63
4. `risks-9-69.html` + `.txt` — RISKS 9.69, secondary C-`break` account. https://catless.ncl.ac.uk/Risks/9/69
5. `att_collapse.html` — Burke student paper (secondary). https://users.csc.calpoly.edu/~jdalbey/SWE/Papers/att_collapse
6. `fiwcomnet.pdf` + `calder2003.txt` — Calder et al., Computer Networks 41 (2003). https://www.cs.stir.ac.uk/~mko/fiwcomnet.pdf

Copy from `research/2026-10-04-state-machine-mindset/sources/` only if the file is the same document this run would otherwise fetch (log sha256; do not treat that run's prose as [P]):

7. ITU-T Z.100 landing page, if saved there.
8. MCP lifecycle page, if saved there.

Fetch with `bin/fetch-url -o <run>/sources/` for the gaps the 2026-10-03 run left unread:

9. ITU-T Z.100 recommendation page, and a free PDF of the recommendation body if the page links one (SDL).
10. ITU-T Z.120 recommendation page (MSC), same rule for a free PDF.
11. ITU-T Z.161 recommendation page (TTCN-3 core language), same rule.
12. ITU-T Q.700 recommendation page and a free PDF (SS7 introduction). Q.704 (MTP level 3) only if a free PDF is linked from the recommendation page; otherwise log the block and leave MTP procedures [U].
13. MCP lifecycle, starting at the 2025-06-18 URL the old run named (`https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle`). One search if that URL is not the current specification.
14. ISO/IEC 9646-1 catalog page `https://www.iso.org/standard/17473.html`. The standard body is expected to be paywalled; do not substitute a blog summary as [P].
15. ETSI ES 201 873-1 (TTCN-3 core) only if Z.161's body is not obtained and ETSI offers a free PDF of the same specification.

Gap fillers only after a typed URL fails: one alternative copy of the same document (Wayback or the issuer's mirror), logged with the query.

## Search plan

- Typed canonical URLs first (bitsavers already held locally; `itu.int`, `modelcontextprotocol.io`, `iso.org`, `etsi.org`, `catless.ncl.ac.uk`). On block or 404: `bin/fetch-url` fallbacks, then one web search for an alternative copy of the same document. Log the query verbatim with the tool name.
- After the BSTJ extracts are in this run: `rg` for "five nines", "99.999", "2 hours", "40 years", initialization phases, and the maintenance-objective sentences. The phrase "five nines" is [P] only if it occurs in a saved primary.
- Local config check after the literature is in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, and `~/.claude/CLAUDE.md`, for availability budget, recovery phase, rollback, canary, conformance, state machine, and the hand-back status field. `jq` keys only of `~/.claude/settings.json`.

## Inclusion / exclusion

- Include: the 1964 and 1977 BSTJ issues (availability objective and recovery phases); the AT&T 1990 statement as relayed in RISKS 9.63; an ITU-T status page or PDF for Z.100, Z.120, Q.700, and Z.161; the MCP lifecycle page; Calder 2003 for feature interaction, which the old run treated as part of this field. Local config files are primary for what the config does now.
- A practice "stayed solid" only if the same rule is in a 1964 or 1977 BSTJ text and either the 1990 AT&T account or an in-force ITU-T recommendation obtained here. If a later body was not obtained, say so and do not claim the detailed semantics stayed solid.
- Exclude: Wikipedia and blogs as [P]. The C `break` story, press counts ("114 switches", dollar losses), and 5ESS availability figures stay [S] or [U] unless a primary is saved. Do not re-decide INTEGRATION.md row 2.8 or the "mostly advice for MCP spec authors" placement. Do not recommend a normative EFSM as a change to this config; that narrowing is already in the state-machine-mindset run.
- Protocol-author practices (normative lifecycle machine, abstract conformance suite, overload signal in the spec) go in one line under the config table, not as adopt rows.

## What the README must answer

Verdict up front: which practices have primary evidence and have stayed in force, and how many config rows are worth `adopt` (may be zero). Then `## Fit with the user's config`: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Carry the INTEGRATION.md and state-machine-mindset decisions in the rows they already cover.
