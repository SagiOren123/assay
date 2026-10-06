Written: 2026-10-06T13:39:31+03:00

# Protocol: software factories, an old idea or a new paradigm?

Run by: claude-opus-5-5, effort high (subagent of a Claude Code session), via /research skill (SKILL.md sha256 5e4071be). Contract: v0.2. Type: literature (no arms; Part C does not apply).

## Question (verbatim from research/TASKS.md P3 item, "Question (kept from the chat)")

is the "AI software factory" a new engineering paradigm, or software-factory / product-line / DevOps ideas reassembled around autonomous agents? What genuinely changes when the production worker is an agent, and where does the bottleneck move (the chat's claim: to verification and review)?

Parent's framing (from the prompt): an honest verdict, not a pro-factory story; the bottleneck claim is a hypothesis to test, not assume.

## Scope (binding, from TASKS.md + prompt)

In: (1) history and recurring properties; test the chat's six proposed properties (standard inputs, reusable assets, process, automation, verification, feedback): keep / drop / rename / add. (2) Current cases, one template each: inputs, environment, verification, output, autonomy, human role, bottleneck, measured results (labelled company claims). (3) Map onto dotclaude + assay config (inference), INTEGRATION.md table format, decision column empty. (4) Reuse sibling runs as [S].
Out: prototype, `factory run` CLI, experiments A-E, tool survey, 0-6 autonomy ladder, "factory efficiency" formula. A short "later tasks only if the verdict supports them" section is allowed.
The ChatGPT chat: not fetched. Only after history + cases are drafted, check `inputs/chatgpt-chat.md`; if present, use as checklist only (sha256 logged); else record a deviation.

## Planned sources (primary first)

History:
1. NATO Software Engineering conference report, Garmisch 1968 (Naur & Randell eds.), incl. McIlroy "Mass produced software components". Brian Randell's Newcastle copy (homepages.cs.ncl.ac.uk/brian.randell/NATO/nato1968.PDF).
2. Bemer, R.W., the "software factory" texts (1968 IFIP "economics of program production" / 1969 "Machine-controlled production environment"). Primary copy if reachable; otherwise cite as quoted by Cusumano and mark the Bemer wording [S]/[U].
3. Cusumano, M.A., MIT Sloan working papers on Japanese software factories, 1987-89, from dspace.mit.edu. Book *Japan's Software Factories* (OUP 1991): only if an open copy exists (unlikely) - else [U].
4. SEI software product lines: Clements & Northrop framework (SEI Framework for Software Product Line Practice, or the SEI technical report / book front matter on resources.sei.cmu.edu).
5. Greenfield & Short, "Software Factories: Assembling Applications with Patterns, Models, Frameworks and Tools", OOPSLA 2003 companion (ACM DL, may be blocked); fallback: Greenfield's MSDN articles ("The Case for Software Factories", 2004) on learn.microsoft.com; Microsoft patterns & practices software factory pages (e.g. Web Service Software Factory / Guidance Automation Toolkit) on learn.microsoft.com.
6. DevOps leg (question names it): one primary DORA / Google Cloud source on AI-assisted development (e.g. DORA 2024/2025 report page) if reachable; else rely on [S] and say so.

Current cases:
7. Stripe "Minions" parts 1-2, stripe.dev blog (Feb 2026).
8. Spotify "Honk" background coding agent posts, engineering.atspotify.com (Nov 2025 onward, all parts found).
9. StrongDM software factory posts (strongdm.com blog and any linked factory site): scenarios as holdout tests, digital-twin service clones.
10. One search: "Microsoft Research AI Software Factory for Data Systems 2026". Not found from a primary source -> [U].

Secondary [S] (read, cite path, not redone): research/2026-07-06-agent-orchestration; research/2026-10-03-hidden-gems/{automation-human-factors, queueing-littles-law, expert-systems-lessons}; research/2026-10-04-state-machine-mindset.

Local config (read-only): ~/gitClones/dotclaude/config/{CLAUDE.md, rules/, skills/ (esp. retro, research, verify), hooks/, agents/}; assay research/CONTRACT.md, bin/check-run. Cite as `<dotclaude commit>:<path>`; uncommitted files copied into sources/.

## Search plan

- Typed canonical URLs first with `bin/fetch-url -o sources/`. On failure: fetch-url's own fallbacks (browser UA, Wayback) once, then one WebSearch for an alternative copy; log query verbatim with tool. Otherwise log and mark [U].
- WebSearch (tool: WebSearch) to locate exact URLs for: Stripe Minions parts 1-2, Spotify Honk parts, StrongDM factory posts, Cusumano DSpace working papers, SEI framework, Greenfield MSDN, the Microsoft Research item.
- Budget: ~50 fetches, ~90 minutes.

## Inclusion / exclusion criteria

Include: texts by the originators (Bemer, McIlroy, Cusumano, SEI authors, Greenfield & Short) or the company running the case (Stripe, Spotify, StrongDM engineering posts); author/institution copies or archive copies of those. Company numbers are recorded as company claims, never as measured fact.
Exclude: vendor marketing that is not about the company's own system, third-party blog summaries, news write-ups, LLM-generated summaries, the ChatGPT chat as a source. Secondary sources only where a primary is unreachable, marked [S]/[U].

## Judging method (fixed in advance)

- Property test: for each of the six proposed properties, find whether each historical source states it (quote + location). Keep if >=3 of the 5 historical lines state it; rename if they state it under a different concept; drop if <2; add any property stated by >=3 lines that is not in the six.
- Case template filled only from the company's own text; blank cells say "not stated".
- Paradigm test: a "new paradigm" claim needs something that (a) the historical factories lacked AND (b) changes where effort/cost goes, shown in at least one case. Otherwise "reassembly". Mixed if only partly.
- Bottleneck test: the hypothesis "moves to verification and review" is supported only if a case states (not implies) that review/verification limits throughput or quality, or describes building verification as the main investment. Contradicting evidence (e.g. bottleneck stated elsewhere: specs, environments, context) is recorded.
