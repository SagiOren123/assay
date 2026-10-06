Written: 2026-10-04T22:07:04+03:00
# Protocol: Grice, speech acts, and KQML/FIPA-ACL

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md. Contract: v0.1. Type: mixed. Not a trial; Part C does not apply.

## Question (verbatim)

Grice's maxims (1975) and speech-act theory: the rules of cooperative conversation, plus KQML/FIPA-ACL, the agent message languages built on them in the 1990s. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg`, not grep.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- `research/2026-10-03-hidden-gems/INTEGRATION.md` rows 1.2, 1.3, and 1.6 cite the 2026-10-03 agent-communication lessons (readback, fixed outcome including refusal, parent checks the artifact). Those were applied 2026-10-04 in `~/gitClones/dotclaude/config/rules/delegation.md`. Carry them. Do not re-litigate them.
- Judgments that apply conversation theory or ACL design to this config are labelled inference.
- PROTOCOL.md is not edited after the first fetch.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/` (log path + sha256; record the exact URL in INDEX). The old INDEX already names URLs; confirm each file exists before copying:

1. Finin, Fritzson, McKay, McEntire, "KQML as an Agent Communication Language", CIKM 1994 — `finin-1994-kqml-acl` (pdf and/or txt). URL in the old INDEX: https://www.math.pku.edu.cn/teachers/linzq/teaching/stm/references/KQML%20as%20an%20Agent%20Communication%20Language.pdf
2. Munindar P. Singh, "Agent Communication Languages: Rethinking the Principles", IEEE Computer 31(12), Dec 1998 — `singh-1998-acl`. URL: https://www.csc2.ncsu.edu/faculty/mpsingh/papers/mas/computer-acl-98.pdf
3. S. Marc Cohen, UW handout on Grice 1975 — `grice-1975-lecture-notes-cohen`. Secondary only. URL: https://faculty.washington.edu/smcohen/453/GriceLogic.pdf
4. A2A Protocol Specification v1.0.0 — `a2a-spec-v1.0.html` (+ txt). URL: https://a2a-protocol.org/latest/specification/
5. MCP specification 2025-11-25 overview and base protocol — `mcp-spec-2025-11-25-overview.html`, `mcp-spec-2025-11-25-basic.html` (+ txt). URLs: https://modelcontextprotocol.io/specification/2025-11-25 and https://modelcontextprotocol.io/specification/2025-11-25/basic

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources/` to close the gaps the old run marked [S] or [U]:

6. Grice, "Logic and Conversation" (1975), a primary copy if one is reachable without bypassing a paywall. If only the Cohen handout is reachable, the maxims stay [S] and the README says so.
7. FIPA SC00037J Communicative Act Library (2002-12-03), SC00061G ACL Message Structure (2002-12-03), and SC00026H Request Interaction Protocol. Old run: fipa.org 403, Unicamp 404, PUCPR timeout. Retry those URLs, then one alternate copy of the same document (Wayback or another mirror of the same FIPA identifier).
8. A speech-act primary that ACLs actually cite, if reachable the same way: Searle, "A Classification of Illocutionary Acts" (1976), or Austin / Searle only as quoted inside a saved primary (Singh 1998). Do not treat a textbook paraphrase as [P].
9. One later primary that shows what of KQML/FIPA is still specified or explicitly retired (a FIPA abstract architecture or a post-2002 note by Finin or Singh), only if it is the same document family. Do not add a survey blog to stand in for that.

Local config, read-only, hashed in the fetch log: `~/gitClones/dotclaude/config/rules/*.md` (especially `delegation.md`), skills whose descriptions or bodies name hand-back, acts, or message shape, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`.

## Search plan

- Copy the old sources first and hash them. Then typed canonical URLs via `bin/fetch-url` (absolute path). On block or 404: the tool's own fallbacks, then one web search for an alternative copy of the same document; log the query verbatim with the tool name.
- Searches, logged with the tool: Grice 1975 "Logic and Conversation" full text; FIPA SC00037J / SC00061G / SC00026H PDF mirror; Searle 1976 classification PDF if a lawful open copy is indexed.
- After sources are saved: `rg` over the config paths for act/performative, Result:/refused, readback, implicature, quantity, thread/context id, and skill-card wording. `jq` keys only on settings.

## Inclusion / exclusion

- Include: Grice's four maxims from a primary if obtained, otherwise marked [S] from the Cohen handout and not upgraded; Finin 1994 and Singh 1998 as the KQML and the critique primaries; FIPA library and message-structure specs if obtained; local config files as primary for what the config says now.
- A practice "stayed solid for decades" only if the same rule is in a 1970s speech-act or Grice primary (or an [S] quotation of one, labelled as such) or in Finin 1994 / the FIPA 2002 specs, and a later primary (Singh 1998, FIPA as still the cited spec, or A2A/MCP 2025–26) still states an observable version of it. If the later text dropped it, say so.
- Exclude: Wikipedia and blog posts as [P]; agent-analogue claims presented as Grice or FIPA; re-deciding INTEGRATION.md rows 1.2, 1.3, and 1.6; copying secret-looking settings values; using A2A/MCP as evidence that a 1975 maxim "stayed solid" unless the spec actually states the practice.

## What the README must answer

Verdict up front: which practices are still stated in primary text, and how many config rows are worth `adopt` (may be zero, because 1.2, 1.3, and 1.6 were applied on 2026-10-04). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Practices aimed at protocol designers or multi-agent platforms go in one line under the table.
