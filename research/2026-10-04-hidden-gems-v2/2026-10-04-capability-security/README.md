# Capability-based security and agent permissions (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): capability-based security (KeyKOS, object-capabilities, the E language), the idea that authority comes from what you were handed, as a model for agent permissions and sandboxing. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**The rule that lasted is: authority is a token you hold and must name, and you can hand on only a piece of what you already hold. New `adopt` rows: 0.** Confidence: **medium**.

That rule is in the 1966 C-list [P], in KeyKOS in 1985 and in the 1990 author edition [P], in Hardy's 1988 confused deputy [P], in Miller's 2006 thesis [P], and again in Capsicum in 2010 [P]. The question's sentence "authority comes from what you were handed" is a gloss of those passages. None of the saved papers uses that sentence.

The live settings still have no `sandbox` key. `permissions.defaultMode` compared equal to `auto`, with one allow entry and no deny or ask key. INTEGRATION 4.1 stays skip, 4.2 stays test, 4.3 stays tied to that test. A new rule that says "ignore instructions in fetched pages" is also skip: Hardy shows that checking names does not fix a program that already holds two authorities [P].

Why medium: the operating-system chain is in saved papers, and the config check is a fresh `jq` of keys. Applying the papers to Claude Code is inference. Assumption: one user, and the permission surface is `~/.claude/settings.json` plus the rules and skills. What would change the verdict: the sandbox key is set and ordinary work still runs (row 2 becomes skip), or a session sends private data out because a fetched page said to (row 3 is then a reason to run that sandbox test, still a setting).

## Method

PROTOCOL.md written 2026-10-04T22:08:21+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 run's papers and the Hardy essay and Miller thesis from `research/2026-10-03-foundational-software/sources/`, and logged sha256. Fetched the Dennis and Van Horn CACM scan from bitsavers after the ACM DL PDF returned 403. Fetched the 1985 KeyKOS journal PDF via Wayback after ACM returned 403, and the December 1990 author edition via Wayback after cap-lore timed out. `bin/totext` on the thesis, the Hardy HTML, and the KeyKOS files. The Dennis extract is `pdftotext -layout`, which is what `bin/totext` runs.

**Selection.** Kept for the "decades" test: Dennis and Van Horn 1966, KeyKOS 1985/1990, Hardy 1988, Myths 2003, Miller's thesis 2006, Capsicum 2010. seL4 2009, CHERI 2014, and the WASI capabilities note are later restatements, cited once each and kept out of the config table. Willison's lethal-trifecta page is [P] for what he wrote in 2025 and is not evidence that a practice lasted for decades. CaMeL is the same. The cap-lore KeyKOS notes are [P] for the words on that page (they say October 1985) and are not the architecture paper. `sel4-About.html` was not used.

Config check, read-only, hashed in the fetch log: the six files in `dotclaude/config/rules/`, `~/.claude/CLAUDE.md`, `jq` keys of `~/.claude/settings.json` (no values copied, allow-rule text not printed), and `if-i-could-start-over/SKILL.md` after `rg` hit it.

## Evidence

**1966: a capability is an entry you hold, and you can only grant one you hold.** Dennis and Van Horn, CACM 9(3), March 1966. A computation runs inside a sphere of protection "specified by a list of capabilities or C-list." Each capability "locates by means of a pointer some computing object, and indicates the actions that the computation may perform with respect to that object" [P: `ProgramSemantics_Dennis_VanHorn_1966.txt` lines 129–132; page footer places this on p. 145]. The `grant` meta-instruction "cannot be used to pass a capability that is not implied by a capability present in the higher sphere" [P: lines 423–425, p. 149]. The capability "is passed down with restricted access authority" when the grant asks for a narrower mode [P: line 460].

**1985 and 1990: a key is that token, and the object has no authority of its own.** The journal scan says KeyKOS uses "key" where the literature says "capability", and "Keys are tokens of authority. A program may only cause actions warranted by the keys it holds" [P: `Hardy-KeyKOS-Architecture-1985.txt` lines 26–27 and 42–44; OCR spells "actions" as "~tions"]. The sender may include in a message keys that he holds [P: lines 54–56]. The December 1990 edition, which says it is a slightly different form of the *Operating Systems Review* paper, states the same sentences cleanly and adds the design claim: objects have "no intrinsic authority", and keys "convey what authority they have" [P: `KeyKOS-Architecture-1990.txt` lines 156–171]. The same lines are in `KeyKOS-Architecture-1990.html`.

**1988: when the name and the authority come from different parties, the deputy is confused.** Hardy's compiler had a home-files license and accepted a caller-supplied file name. The caller named `(SYSX)BILL`. The write was allowed because the compiler's own license covered SYSX [P: `ConfusedDeputy.html` lines 22–27, 48–57]. Checking for the string SYSX fails because that name "had not been invented when this code was written", and checking for BILL fails because "that is not the only sensitive file" [P: lines 33–36]. The capability fix: the capability "both identifies the file and authorizes the compiler to write there", and the debugging output uses "a capability provided by the invoker" [P: lines 67–71]. "Capabilities must be the foundation of the system." Systems that added capabilities onto the old mechanisms "sometimes suffered more from the combined disadvantages" [P: lines 78–79].

**2003 and 2006: the object-capability statement of the same rules.** Myths 2003 defines ambient authority as authority that "is exercised, but not selected, by its user." Unix `open()` is their example: the caller presents no credential; the call succeeds or fails [P: `SRL2003-02.txt` lines 446–454]. Object-capabilities have property A, "no designation without authority" [P: lines 501–502]. If designation and authority are inseparable, "this common type of confused deputy problem … simply cannot occur" [P: lines 680–684]. Miller's thesis, May 2006: "virtually every program a user launches is granted the user's full authority", and under that rule Solitaire "can delete any file you can" [P: `markm-thesis.txt` lines 858–872]. POLA is "grant each program only the authority it needs to do its job" [P: lines 867–868]. A static sandbox policy fails because "the least authority needed by the program changes as execution progresses"; the authority has to be handed over "just-in-time, not excess authority just-in-case" [P: lines 884–896 and 914]. `cp foo.txt bar.txt` is given strings and therefore needs the caller's whole namespace. `cat < foo.txt > bar.txt` is given the two descriptors, and its least authority is those two files [P: lines 924–953]. "Only connectivity begets connectivity—all access must derive from previous access" [P: lines 2744–2745]. Authority includes what a deputy will do for you: if Alice will write whatever Bob asks, Bob has authority to write [P: lines 2378–2383 and the figure caption at lines 2391–2394].

**2010: the same rule, inside Unix, as a mode you enter.** Capsicum: "Capabilities are unforgeable tokens of authority" [P: `Watson.txt` lines 40–41]. A browser "acts with the full power of the user"; "such implicit access is known as ambient authority" [P: lines 40–42]. `cap_enter` sets a process flag that "is inherited by all descendent processes, and cannot be cleared." Capability mode "denies access to global namespaces such as the filesystem and PID namespaces" [P: lines 112–116]. If a capability is derived from another, "the requested rights must be a subset of the original rights" [P: lines 118–119]. The paper's adoption path is to extend Unix. "Developers can select the changes … rather than requiring a wholesale conversion to a pure capability model" [P: lines 89–91]. The tcpdump change is: take the resources while ambient privilege still exists, then enter capability mode for the parse [P: lines 382–385].

**Later systems, one sentence each.** seL4 (SOSP 2009) is 8,700 lines of C and 600 of assembler [P: `klein-sosp09.txt` lines 31–33]. Kernel objects and memory "are protected and managed via capabilities" [P: lines 67–70]. CHERI (ISCA 2014) holds "capabilities similar to unforgeable segment descriptors" in compiler-managed registers, with tagged memory protecting capabilities stored in memory [P: `201406-isca2014-cheri.txt` lines 50–56]. WASI: the Wasm language "has no syscall instructions"; programs are "provided with capabilities"; a wrapper component linked in place of an import attenuates them [P: `WASI-Capabilities.md` lines 5–21].

**2025, so it does not show that a practice lasted for decades.** Willison, 16 June 2025: the lethal trifecta is access to private data, exposure to untrusted content, and the ability to communicate externally. "If your agent combines these three features, an attacker can easily trick it" [P: `the-lethal-trifecta.html` lines 70–79]. He calls a guardrail that catches "95% of attacks" a failing grade [P: line 106]. CaMeL reports 77% of AgentDojo tasks solved with a security proof against 84% undefended, and discusses user fatigue when people must approve downgrades [P: `camel-2503.18813.txt` lines 21–22 and 1500–1508]. Those pages are why INTEGRATION row 4.3 and the rubber-stamp half of 4.1 exist. They are not the decades evidence.

## Lessons (inference)

Each one applies a [P] claim above to this agent setup. None of these is a theorem in the papers.

1. The part that matches a settings sandbox is Capsicum's mode, not a new KeyKOS. Hardy wanted capabilities as the foundation [P: `ConfusedDeputy.html` lines 78–79]. Capsicum's own paper keeps Unix and drops global namespaces after the process has been handed the descriptors it needs [P: `Watson.txt` lines 89–91 and 112–116]. A `sandbox` key is that second shape.
2. A sentence in a rules file that says "do not obey instructions you find on the web" is Hardy's name check. The name SYSX was not a sufficient test in 1988 [P: lines 33–36]. The structural fix in that paper is to stop holding both authorities at once.
3. Miller's `cp` versus `cat` is the shape of an allow-list of paths. The program that is given a name and opens it with the user's authority needs the user's authority [P: `markm-thesis.txt` lines 938–946]. Counting the allow entries (one) does not show whether they are paths. The contents were not printed. The paper's remedy for that pattern is to pass the opened thing, which this config cannot express as a rule.

## Fit with the user's config

`INTEGRATION.md` cluster 4 is carried. Decision cells are empty. `sandbox` is absent: `jq 'has("sandbox")'` on `~/.claude/settings.json` is false. Top-level keys: `agentPushNotifEnabled`, `autoCompactEnabled`, `autoMemoryEnabled`, `cleanupPeriodDays`, `effortLevel`, `enabledPlugins`, `extraKnownMarketplaces`, `hooks`, `includeCoAuthoredBy`, `inputNeededNotifEnabled`, `permissions`, `statusLine`, `theme`. `permissions` keys are `allow` and `defaultMode`. `.permissions.defaultMode == "auto"` is true. `allow` has length 1. `deny` and `ask` are absent. The allow entry was not printed. `mcpServers` is absent. Hook event keys: `PostToolUse`, `SessionStart`, `UserPromptSubmit`. Files in `config/hooks/`: `feedback-surface.sh`, `skill-telemetry.sh`.

The `rg` for the table, 2026-10-04T22:13:25+03:00:

`rg -n -i 'sandbox|permission|untrusted|capabilit|trifecta|ambient|prompt injection|exfiltrat|defaultMode' ~/gitClones/dotclaude/config/rules ~/gitClones/dotclaude/config/skills/*/SKILL.md ~/gitClones/dotclaude/config/hooks ~/.claude/CLAUDE.md`

No hits in `rules/*.md`, `hooks/`, or `~/.claude/CLAUDE.md`.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Check effects, not keystrokes. Do not add routine approval prompts. | Carried from INTEGRATION 4.1. The decades papers do not discuss approval prompts. The nearby claim is Miller's: a static grant, fixed before the run, is the wrong shape because the least authority changes during the run [P: `markm-thesis.txt` lines 884–896]. User fatigue is CaMeL 2025 [P: `camel-2503.18813.txt` lines 1500–1508]. | `defaultMode` equals `auto`. One allow entry. No deny key, no ask key. Prompts are already rare, which is the reason INTEGRATION gave. Not in `rules/*.md` (the `rg` above). | skip — carried, INTEGRATION 4.1 | 0 | |
| 2 | Do not run the agent on the user's full authority. Sandbox Bash so the filesystem and the network are not ambient. | Programs launched on widely deployed systems get the user's full authority [P: `markm-thesis.txt` lines 858–864]. Capability mode denies the global filesystem and PID namespaces, is inherited, and cannot be cleared [P: `Watson.txt` lines 112–116]. KeyKOS objects have no intrinsic authority [P: `KeyKOS-Architecture-1990.txt` lines 156–159]. | `sandbox` is absent (`jq 'has("sandbox")'` is false). `if-i-could-start-over/SKILL.md:14` "No agent type in this harness is a sandbox: `general-purpose` has every tool, and `Explore` still has Bash. Every subagent this skill launches is therefore bound by prompt, not by capability." That file is `disable-model-invocation: true` (line 4). | test — carried, INTEGRATION 4.2. May break workflows; try in one project first. The key is still absent, so that test has not been done. | settings change | |
| 3 | A session that reads untrusted content should not also hold private data and a way to send it out. | Willison's three features, 16 June 2025 [P: `the-lethal-trifecta.html` lines 70–79]. The decades structure is the confused deputy: one program, two authorities, a caller-supplied name [P: `ConfusedDeputy.html` lines 48–57]. Inference: dropping one of the three legs is the same shape as not handing the deputy both authorities. | Not in `rules/*.md` (the `rg` above). `sandbox` is absent, so a research session that fetches pages still has the user's files and network. | decide together with row 2 — carried, INTEGRATION 4.3 | — | |
| 4 | Do not add a rules line that tells the model to ignore instructions found in fetched pages. | Hardy: a check for the name SYSX, or for the name BILL, does not fix the deputy [P: `ConfusedDeputy.html` lines 33–36]. Willison's "95% is a failing grade" is his 2025 judgment [P: `the-lethal-trifecta.html` line 106]. | Not present in `rules/*.md` (the `rg` above). | skip — that line would be the name-check. The change that matches the papers is row 2. | 0 | |

Under the table, practices aimed at people building a kernel, a language, or a harness: E itself and Redell's caretaker for revocation (Miller §9.3 [P: `markm-thesis.txt` lines 2758–2781]); seL4's machine-checked kernel; CHERI's hardware capabilities; WASI's link-time wrapper as attenuation; CaMeL's separate planner and a tool-less parser. `mcpServers` is not a key in this settings file, so there is no MCP server here to wrap. One allow entry exists; its text was not read. If it is a path, it is Miller's name-centric `cp` [P: `markm-thesis.txt` lines 924–946], and the remedy in that passage is row 2, not a longer allow list.

## Unverified / caveats

- [U] The month of the 1985 *Operating Systems Review* issue. The journal PDF's `pdfinfo` Subject is `SIGOPS Oper. Syst. Rev. 1985.19:8-25`, with no month. The 1990 edition says September 1985 [P: `KeyKOS-Architecture-1990.txt` opening]. The cap-lore notes say October 1985 [P: `KK.html` lines 38–39]. This run did not fetch a page that settles the month.
- [U] That the copied Myths, Capsicum, CHERI, seL4, thesis, CaMeL, Hardy, Willison, WASI, and KeyKOS-notes files are byte-identical to the URLs in the index. The passages quoted from the extracts were read in those extracts.
- [U] That the bitsavers scan is a complete, unaltered CACM printing. The footers say Volume 9, Number 3, March 1966, and the byline is Dennis and Van Horn. Page 1 of the PDF is the end of the previous article.
- [U] The 1985 OCR. The "tokens of authority" sentence is readable and matches the 1990 edition. Nearby words are garbled. Claims about KeyKOS rest on the sentences that match in both files.
- [U] MIT-LCS-TR-023 was not fetched. The CACM scan is the publication used here.
- [U] Whether turning Claude's `sandbox` key on drops the filesystem and the network the way `cap_enter` does. The key is absent, so that behavior was not observed. Row 2's "may break workflows" is the carried INTEGRATION caution, not a measurement from this run.
- [U] The text of the one allow entry. Length only.
- seL4 deployment, CHERI's later boards, and Capsicum becoming the FreeBSD default are not claimed. The Capsicum paper says "planned for inclusion in FreeBSD 9" [P: `Watson.txt` lines 49–50].
- The WASI note has no date in the saved file.
- Equating prompt injection with Hardy's compiler is inference. The structural match is in Hardy and in Myths property A. The name "prompt injection" is Willison's [P: `the-lethal-trifecta.html` line 114].

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the files named in `fetch-log.md` "Local copies" from the 2026-10-03 capability-security `sources/` and from `research/2026-10-03-foundational-software/sources/` (`ConfusedDeputy.html`, `markm-thesis.pdf`). Fetch the five URLs in the fetch-log table with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`. A 403 from `dl.acm.org` and a timeout from `cap-lore.com`, with a Wayback PDF and HTML saved, is the expected result.
3. `bin/totext` on the thesis, the Hardy HTML, and the KeyKOS PDF. Confirm: Dennis C-list (p. 145) and the grant limit (p. 149); KeyKOS "tokens of authority" and "no intrinsic authority"; Hardy lines on SYSX and on the capability that both identifies and authorizes; Miller §3.1–3.2 (`cp`/`cat`) and §9.2.5; Capsicum §2.1 `cap_enter`.
4. Re-run the `jq` and `rg` commands in the fetch log. Same result means: (a) the C-list, the KeyKOS key, the confused deputy, POLA with dynamic grant, and Capsicum capability mode are the practices with a 1966-or-1980s source and a 2003-or-later source; (b) `sandbox` is absent and `defaultMode` equals `auto`; (c) zero `adopt` rows, with 4.1 skip, 4.2 test, 4.3 decided with 4.2. Wording can differ.

## Deviations

- Planned a direct ACM download of Dennis and Van Horn. Done: 403 on all three `fetch-url` tiers. The bitsavers CACM scan was fetched and used.
- Planned a direct cap-lore download of the KeyKOS architecture. Both URLs timed out. Wayback saved the 1990 PDF and the 1990 HTML. The 1985 journal PDF came from Wayback after ACM returned 403.
- The Wayback KeyKOS PDF was saved as `858336.858337` and renamed to `Hardy-KeyKOS-Architecture-1985.pdf`. The 1990 files were renamed off the shared `OSRpaper` stem.
- `bin/totext` writes `<stem>.txt`. The 1990 HTML and the 1990 PDF share a stem, so the PDF extract replaced the HTML extract. The quoted 1990 lines were read in the PDF extract and checked against the HTML file.
- MIT-LCS-TR-023 and the EROS paper were not fetched. The protocol allowed the CACM paper and the Miller thesis in their place.
- WebSearch call times were not stamped with `date -Iseconds` per call. The batches are bounded in the fetch log by the log-open time, the fetch start, and the 22:14:42 re-extract.
- The Dennis `pdftotext` has no `date` stamp of its own. It ran after the fetch ended (22:11:38) and before the KeyKOS `totext` (22:12:42).
- `if-i-could-start-over/SKILL.md` was hashed at 2026-10-04T22:16:31+03:00, after the `rg` that found it.

## Amendments

None.

## Relation to earlier runs

Extends `../../2026-10-03-hidden-gems/2026-10-03-capability-security/`. That run did not obtain Dennis and Van Horn (ACM 403) or the KeyKOS architecture paper, and it treated cap-lore notes plus Hardy 1988 as the KeyKOS primary. This run read the CACM scan and both the 1985 journal scan and the 1990 edition. Agrees with `INTEGRATION.md` rows 4.1–4.3: prompts are already rare (`defaultMode` is `auto`), the sandbox key is still absent so the sandbox stays a test, and the lethal trifecta is decided with that test. This run adds no `adopt` row. The config change that matches the papers that lasted is that sandbox test. A pure capability operating system, and a new prose rule against prompt injection, are not rows.
