# Foundational software: what still runs, what keeps it solid, what we forgot — 2026-10-03

Status: review — pre-contract run; usable findings, open follow-ups in `research/TASKS.md`, may be extended

## Question

Old software still in wide use: how does it work, which standards and disciplines keep it solid, what is the foundation everything else relies on? And what was neglected, set aside or forgotten that can still teach us? Lens: programming and AI tooling today (agents, LLM-written code, CLAUDE.md/rules/skills, testing).

Sibling note, not redone here: [`../2026-10-03-proven-legacy-standards/`](../2026-10-03-proven-legacy-standards/README.md). It already covers Unix philosophy, Postel/RFC 9413, Erlang supervision, Power of 10, DO-178C/MC/DC, Fagan, Cleanroom, TLA+.

## Method

- Desk research, 2026-10-03. Candidates from the brief; pruned to 12 running systems (Part A) and 17 set-aside ideas (Part C).
- Primary source fetched where reachable: project docs (sqlite.org, kernel.org, postgresql.org, curl.se, openbsd.org, lua.org, netlib), original papers (Gray 1985, Plan 9, Saltzer & Schroeder, Ingalls, Kay), author pages (Knuth), RFCs.
- Blocked on fetch: tug.org (403), cap-lore.com, hpl.hp.com, erights.org (refused), IEEE CSDL/Xplore (no body), IBM docs (empty shell). Fell back to mirrors or search-result text; markers reflect that.
- Markers per claim:
  - **[P]** read at the primary source (or a verbatim mirror of the original paper).
  - **[S]** confirmed only via secondary or search-snippet text; the primary is cited where known but was not read.
  - **[U]** unverified.
- "Lesson" and "Coming back" lines are my inference, not claims from the sources.

## Verdict

**The software that does not break shares five habits, and none is a technology: (1) a public compatibility promise treated as the first rule, (2) a frozen or slow-moving narrow interface (file format, syscall ABI, wire protocol, ISA), (3) a test suite or reference implementation that is the real spec, (4) a conservative, gated change process with a small group holding taste, (5) plain-text, inspectable artifacts.** SQLite (590:1 test-to-code, 100% MC/DC, support to 2050), Linux ("we don't cause regressions" is rule one), TeX (frozen since 1990, converging to π), IBM Z (S/360 binaries from 1964 lineage) and curl (no API/ABI break since 2006) are the clearest cases.

**What got set aside was mostly the *security and liveness* half of computing: object-capabilities, per-process namespaces, fail-fast process pairs, live images, structure-aware editing, logic-query languages.** Each lost to cheaper, simpler, or more compatible incumbents, not to being wrong. Several are coming back exactly where agents need them: capabilities → agent permissions/sandboxes, Plan 9 namespaces → containers, Datalog → CodeQL, Smalltalk image → notebooks/REPL-driven agents, Tandem fail-fast → retry/restart loops.

**For AI-era work the transfer is direct:** agent-written code raises change volume, which makes compatibility promises, executable specs and gated review *more* valuable, not less. Two live data points: curl ended its bug bounty on 2026-01-31 after AI-slop reports pushed the confirmed rate from >15% to <5% [S](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/); the Linux kernel now requires an `Assisted-by:` tag and forbids agents from adding `Signed-off-by` [P](https://docs.kernel.org/process/coding-assistants.html).

## Comparison table

### Part A — still running

| # | System | Born | Scale today | Key discipline (number) | AI-era lesson |
|---|---|---|---|---|---|
| A1 | SQLite | 2000 [S] | >1 trillion DBs [P] | 590:1 test:code, 100% MC/DC, LTS to 2050 [P] | test suite is the spec; agents edit against it |
| A2 | Linux kernel | 1991 [S] | servers, Android, cloud [S] | "no regressions" rule #1; revert first [P] | compat promise beats cleverness; `Assisted-by` |
| A3 | TeX / METAFONT | 1978 / 1990 freeze [S] | all of academic typesetting [S] | frozen; version → π; $327.68 bug checks [P] | freeze what works; pay for bug finds |
| A4 | POSIX + Unix utils | 1970s; POSIX 1988 [S] | every Linux/macOS/BSD box [S] | written standard; text streams | plain-text tools are the agent's native API |
| A5 | IBM Z (S/360 lineage), CICS, COBOL | 1964 [P] | banks, airlines, gov [S] | ISA problem-state compat ESA/390→z [P]; chain to S/360 [S] | ISA-level promise outlives every app |
| A6 | TCP/IP, DNS, SMTP, NTP (IETF) | 1981–1987 [S] | the Internet | rough consensus + running code [P] | require running code before standardizing |
| A7 | Git | 2005 [S] | de facto VCS [S] | content-addressed Merkle DAG [P] | immutable, hash-named artifacts for agent state |
| A8 | PostgreSQL | 1986 / 1996 [S] | major OSS RDBMS [S] | yearly major, 5-yr support, minors = fixes only [P] | separate feature and fix channels |
| A9 | OpenBSD / OpenSSH | 1995 / 1999 [S] | ssh on nearly every server [S] | privsep 2002, pledge 2015, unveil 2018 [P] | sandbox agents with pledge/unveil-style grants |
| A10 | BLAS / LAPACK | 1979 / 1992 [S] | under NumPy, R, MATLAB [S] | spec + reference impl + tuned impls [P] | split stable interface from fast impl |
| A11 | curl / libcurl | 1998 [S] | billions of installs [S] | no API/ABI break since 2006 [P] | add new, never break old |
| A12 | Lua | 1993 [P] | games, Lightroom [P] | ~32k lines of C, meta-mechanisms not features [P] | small core, extend via mechanism |
| — | Erlang/OTP | 1986 | link only | see sibling note §5 | — |

### Part C — set aside

| # | Idea | Era | Got right | Why set aside | Coming back as |
|---|---|---|---|---|---|
| C1 | Smalltalk | 1972–80 | live image, everything inspectable | image vs files, cost, licensing [S] | notebooks, live REPL agents |
| C2 | Lisp machines / REPL | 1970s–80s | whole system live, editable | cost; AI winter; commodity HW [S] | REPL-driven agents, Clojure/Emacs |
| C3 | Plan 9 | 1987–95 | per-process namespaces, 9P | Unix good enough; licensing [S] | containers, WSL2/virtio 9P [S] |
| C4 | Oberon / lean software | 1985–95 | whole OS one person can read | market rewards features | small-context, auditable agent code |
| C5 | Multics | 1965 | rings, security by design, PL/I | cost/complexity; Unix won [S] | memory-safe langs, CHERI [U] |
| C6 | Object-capabilities (KeyKOS, EROS, E) | 1966–2006 | authority = reference; no confused deputy | ACL incumbency | agent tool permissions, WASI, Capsicum [S] |
| C7 | Saltzer & Schroeder principles | 1975 | 8 design principles [P] | ignored, not rejected | agent harness design checklist |
| C8 | Tandem NonStop | 1976 | fail-fast + process pairs | cost; commodity clusters [S] | let-it-crash agents, retries |
| C9 | VMS clusters | 1983–84 | shared-everything HA, DLM [S] | DEC's decline | cloud HA, distributed locks |
| C10 | Burroughs B5000 | 1961 | HW for HLL, tags, no assembler [S] | IBM/RISC economics | CHERI, tagged memory [U] |
| C11 | Literate programming | 1984 | program as literature [P] | tooling friction, tangle/weave | notebooks, docs-as-prompt |
| C12 | Engelbart NLS | 1968 | augment intellect, outlines, collab [P] | too far ahead; team scattered [S] | collaborative agent workspaces |
| C13 | Xanadu / transclusion | 1960 | two-way links, versioned quotes [S] | never shipped at scale | content-addressed citations, RAG provenance |
| C14 | HyperCard | 1987 | end-user programming [S] | Apple neglect, killed 2004 [S] | LLM-built tools for non-programmers |
| C15 | Structured / projectional editors | 1981 | edit trees, not text [S] | text won; friction | tree-sitter, AST-aware agent edits [U] |
| C16 | Prolog / Datalog | 1972 | declarative queries, recursion | Fifth Gen hype collapse [S] | CodeQL, code-graph queries [S] |
| C17 | Forth / APL | 1968–71 / 1962 | tiny core; notation as thought | niche, steep learning [S] | DSLs, array langs in ML (NumPy) [U] |

Ratings and mappings are my judgement.

---

## Part A — still-running foundations

### A1. SQLite
- **What:** in-process SQL engine, single-file DB, public domain.
- **Scale:** ">1 trillion" databases in active use; every Android and iOS device, every Mac and Windows 10/11 install, all major browsers; probably second most deployed library after zlib [P](https://www.sqlite.org/mostdeployed.html).
- **Discipline:**
  - 155.8 KSLOC core vs 92,053.1 KSLOC test code → **590:1** [P](https://www.sqlite.org/testing.html).
  - **100% MC/DC** under TH3; 4 harnesses (TCL 51,445 cases; TH3 50,362 cases / ~2.4M instances; SLT 7.2M queries; dbsqlfuzz ~500M mutations/day); 248.5M tests in pre-release soak [P](https://www.sqlite.org/testing.html).
  - TH3 origin: first code 2008-09-25, 100% MC/DC 2009-07-25, built because "avionics manufacturers were expressing interest", to meet DO-178B [P](https://sqlite.org/th3.html).
  - Long-term support: "support SQLite through the year 2050"; C API and on-disk format "fully backwards compatible"; files bit-identical across 32/64-bit and endianness; US Library of Congress lists it as a recommended preservation format [P](https://www.sqlite.org/lts.html).
  - "open-source, not open-contribution": patches from "random people on the internet" not accepted; "do not be offended if we rewrite your patch from scratch" [P](https://www.sqlite.org/copyright.html).
- **Lesson:** a test suite this dense *is* the specification. Agent edits are safe in proportion to how much behaviour the suite pins. Also: a project may accept a patch as a *proposal* and rewrite it — a sane policy for LLM-generated PRs.

### A2. Linux kernel
- **What:** monolithic kernel; ~1991 [S].
- **Discipline:**
  - "'We don't cause regressions' is the first rule of Linux kernel development"; scope = userspace interfaces only, not in-kernel module API; >1% benchmark slowdown can count [P](https://www.kernel.org/doc/html/latest/admin-guide/reporting-regressions.html).
  - Torvalds: "If you break existing user space setups THAT IS A REGRESSION… NOT OK" (2017); "things that break other things ARE NOT FIXES. EVER." (2024); reverting is the preferred fix [P](https://www.kernel.org/doc/html/latest/process/handling-regressions.html).
  - Patch rules: "Separate each logical change into a separate patch"; describe the problem first; imperative mood; DCO `Signed-off-by` [P](https://www.kernel.org/doc/html/latest/process/submitting-patches.html).
  - AI rules: "AI agents MUST NOT add Signed-off-by tags. Only humans can legally certify the DCO"; human must review all AI code and take "full responsibility"; tag `Assisted-by: LLM [TOOL1] [TOOL2]` [P](https://docs.kernel.org/process/coding-assistants.html). (Earlier doc versions used `AGENT_NAME:MODEL_VERSION` [S](https://kernel.org/doc/html/v7.0/process/coding-assistants.html).)
  - Maintainer hierarchy via `MAINTAINERS` file and subsystem trees [S].
- **Lesson:** the compatibility boundary is explicit and narrow (userspace ABI), so everything inside it can churn. Agents need the same: name the frozen surface, let them refactor freely behind it. Provenance tags for AI help is already an upstream norm.

### A3. TeX and METAFONT
- **What:** Knuth's typesetting system (1978) and font system [S].
- **Discipline:**
  - Frozen 1990: "no further development of TeX; he will continue to fix any bugs"; version numbers converge to π (3.14, 3.141, …), METAFONT to e; at Knuth's death version becomes π [P](https://texfaq.org/FAQ-TeXfuture). Original: TUGboat 11(4), 1990 [S](https://TUG.org/TUGboat/tb11-4/tb30knut.pdf) (403 on fetch); "all 'bugs' will be permanent 'features'" [S].
  - Bug bounty in hex dollars: program bugs 0x$80.00 = $327.68; book errors $2.56; reports vetted by volunteers at tex-k@tug.org; Knuth's next review sessions planned for 2028, 2037, 2047 — intervals lengthen as bugs approach zero [P](https://www-cs-faculty.stanford.edu/~knuth/abcde.html).
  - Latest release: "TEX Version 3.141592653" (Knuth, "The TEX tuneup of 2021", *TUGboat* 42(1)) [P](https://tug.org/TUGboat/tb42-1/tb130knuth-tuneup21.pdf) (local copy `sources/tb130knuth-tuneup21.pdf`). Even on a tune-up, compatibility comes first: "Users can rest assured that I haven't 'broken' anything in this round of improvements." Serious bugs still earn checks: "0x$80.00 ($327.68)" [P].
- **Lesson:** "done" is a legitimate state. Freezing the core pushed all innovation into macro packages and engines (LaTeX, pdfTeX, LuaTeX) that build *on* it. For agents: declare modules frozen in CLAUDE.md; changes go to extension layers.

### A4. POSIX and Unix core utilities
- **What:** grep (1973), make (1976), awk (1977), sed, sh; codified as IEEE 1003.1 POSIX (1988; current edition 2024) [S].
- **Discipline:** a written interface standard over many implementations; tools composed via text streams (Unix philosophy — see sibling note §5 Unix philosophy row).
- **Lesson:** agents are best at text in / text out. Line-oriented, stable-flag CLIs are the most reliable tool surface for LLMs; prefer them over bespoke APIs. Not re-argued here — see sibling note.

### A5. IBM Z (System/360 lineage), CICS, COBOL
- **What:** S/360 announced 1964-04-07; "Programs for one System/360 computer ran on all"; "Every subsequent IBM mainframe is a descendant of the first System/360s"; S/360 cost $5B vs $2.5B annual revenue [P](https://www.computerhistory.org/revolution/mainframe-computers/7/161).
- **Discipline:** *Principles of Operation* (SA22-7832-13, 2022): "A high degree of compatibility exists at the problem-state level in going forward from ESA/390 to z/Architecture. Because the majority of a user's applications are written for the problem state, this problem-state compatibility is useful in many installations." It keeps "trimodal addressing" (24-, 31- and 64-bit modes), and BAL/BALR is "provided primarily for compatibility with System/370" [P] (local copy `sources/zArch-PoP-SA22-7832-13.pdf`). Note the manual says "a high degree", not the "unaffected" wording on [Wikipedia](https://en.wikipedia.org/wiki/Z/Architecture). The unbroken chain back to S/360 itself is [S]. The *Principles of Operation* manual is the contract every model implements [S].
- **Scale:** COBOL/CICS still run core banking and payment systems; widely cited figures (e.g. 220B lines of COBOL, 95% of ATM swipes, Reuters 2017) [U] — not verified at a primary source.
- **Lesson:** a written ISA-level contract let one 1964 decision protect 60 years of customer code. The same pattern for agents: write the contract (schema, CLI, file format) down as a document the agent reads, not as tribal knowledge.

### A6. IETF protocols: TCP/IP, DNS, SMTP, NTP
- **What:** IPv4/TCP RFC 791/793 (1981), SMTP RFC 821 (1982, now 5321), DNS RFC 1034/1035 (1987), NTP RFC 958 (1985, now 5905) [S].
- **Discipline:**
  - Clark 1992: "We reject: kings, presidents and voting. We believe in: rough consensus and running code" [P](https://www.rfc-editor.org/rfc/rfc7282.html). Rough consensus = all substantive technical objections addressed, not a vote count [P](https://www.rfc-editor.org/rfc/rfc7282.html).
  - IETF principles: open process, technical competence, volunteer core, rough consensus and running code, protocol ownership; >7,000 participants/year [P](https://www.ietf.org/about/introduction/).
  - Robustness/Postel and its 2023 revision RFC 9413 — covered in sibling note.
- **Lesson:** "running code" before "standard" maps to: no rule, skill or spec goes into a CLAUDE.md until it has been trialled on a real task. Rough consensus maps to review: one unresolved substantive objection blocks, approval counts do not.

### A7. Git
- **What:** VCS created by Torvalds in 2005 [S].
- **How it works:** "content-addressable filesystem"; object key = SHA-1 of `"<type> <size>\0" + content`; zlib-compressed under `.git/objects/xx/…`; three core objects blob, tree, commit [P](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects). Commits point to parents → Merkle DAG; any change to history changes every descendant hash [P](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects). SHA-256 object format exists as a transition [S].
- **Lesson:** immutable, hash-named artifacts make agent work auditable and cheap to roll back. Use Git itself as the agent's state store (worktrees, commits as checkpoints) instead of inventing one.

### A8. PostgreSQL
- **What:** Berkeley POSTGRES (1986, Stonebraker) → PostgreSQL (1996); MVCC concurrency [S].
- **Discipline:** new major "about once a year"; each major supported "5 years"; minors "at least once every three months" and contain "only… fixes for frequently-encountered bugs, low-risk fixes, security issues, and data corruption problems"; "minor upgrades [are] less risky than continuing to run an old minor version" [P](https://www.postgresql.org/support/versioning/). Patches reviewed on pgsql-hackers via CommitFests [S].
- **Lesson:** two channels, two risk levels: features only in majors, fixes only in minors. For agent-generated change: separate "behaviour change" PRs from "fix" PRs and gate them differently.

### A9. OpenBSD / OpenSSH
- **What:** OpenBSD (1995), OpenSSH (1999) [S]; OpenSSH is the default ssh on most Unix-likes [S].
- **Discipline (dates from project) [P](https://www.openbsd.org/innovations.html):** arc4random 1996; privilege separation in OpenSSH, March 2002 (Provos, Friedl); W^X 2003; ASLR by default 2003; `pledge()` 2015-07-19; `unveil()` 2018-07-13; immutable memory 2022.
- **Privsep paper:** splits a program so bugs in the unprivileged part "can no longer be abused to gain unauthorized privileges"; prevented known and then-unknown OpenSSH vulns [S](https://www.usenix.org/conference/12th-usenix-security-symposium/preventing-privilege-escalation) (Provos, Friedl, Honeyman, USENIX Security 2003).
- **Lesson:** `pledge` (declare the syscalls you need, then lose the rest) and `unveil` (declare the paths you see) are exactly the shape agent permissions want: the agent declares intent up front, the harness drops everything else. Secure-by-default beats opt-in hardening.

### A10. BLAS / LAPACK (Fortran numerics)
- **What:** BLAS (1979) and LAPACK (1992) [S]; LAPACK's goal: make EISPACK and LINPACK "run efficiently on shared-memory vector and parallel processors"; Fortran 90; latest 3.12.1, 2025-01-08 [P](https://www.netlib.org/lapack/).
- **Discipline:** BLAS is "a set of specifications"; a reference implementation exists but "its use is discouraged" vs tuned implementations [P](https://www.netlib.org/lapack/). Vendors (MKL, OpenBLAS, Accelerate) implement the same interface [S]. Underpins NumPy, R, MATLAB [S].
- **Lesson:** freeze the interface, compete on the implementation. The reference impl is the correctness oracle; fast impls are tested against it. Apply to agent rewrites: keep the slow reference, diff-test the agent's optimized version.

### A11. curl / libcurl
- **What:** URL transfer tool + library, 1998 [S].
- **Discipline:** "We do not break API or ABI compatibility… Seriously, we really do not and we work hard to provide alternatives that introduce new ways instead of breaking old"; held since 2006 after painful early bumps [P](https://curl.se/libcurl/features.html).
- **AI data point:** bug bounty (HackerOne, from April 2019) ended 2026-01-31; 87 confirmed vulns, >$100k paid; confirmed rate fell from ">15%" to "below 5%" in 2025 due to AI slop [S](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) (snippet; page not read). Current policy: no bounty; "Do not lazily paste massive, AI-generated explanations" [P](https://curl.se/docs/bugbounty.html).
- **Lesson:** add, never break. And the reviewer's time is the scarce resource; unverified AI output externalises cost onto maintainers. Agents must ship evidence (repro, failing test), not prose.

### A12. Lua
- **What:** embeddable scripting language, 1993; ~32,000 lines of C; interpreter + libs 293K on 64-bit Linux [P](https://www.lua.org/about.html).
- **Discipline:** "meta-mechanisms" instead of features; used in WoW, Angry Birds, Lightroom, Brazilian digital TV [P](https://www.lua.org/about.html).
- **Lesson:** a core small enough to read fully fits in an agent's context. Mechanism over policy keeps the core stable while users extend it.

---

## Part B — cross-cutting foundation patterns

| Pattern | Evidence (Part A) | AI-era application |
|---|---|---|
| **Compatibility is a promise, written down, ranked first** | Linux rule #1 [A2]; curl since 2006 [A11]; SQLite to 2050 [A1]; S/360 lineage [A5] | Put a "frozen surface" list in CLAUDE.md; any agent change touching it needs explicit approval |
| **Narrow, stable interface; churn behind it** | userspace ABI only [A2]; BLAS spec [A10]; SQLite file format [A1]; ISA [A5] | Let agents refactor internals freely; contract tests on the boundary |
| **Test suite / reference impl is the real spec** | SQLite 590:1, MC/DC [A1]; LAPACK reference [A10] | Agents edit against a pinned suite; spec = executable tests, not prose |
| **Freezing is allowed** | TeX → π [A3] | Mark modules done; route new work to extension layers |
| **Conservative, gated change** | revert-first [A2]; minors = fixes only [A8]; one logical change per patch [A2] | Small single-purpose agent PRs; separate fix vs feature; revert before debugging |
| **Small core, extend by mechanism** | Lua 32k LOC [A12]; Unix tools [A4]; TeX macros [A3] | Rules/skills: tiny core file + loadable extensions, not a growing monolith |
| **Plain text, inspectable artifacts** | Unix streams [A4]; RFCs; git objects [A7]; patches by email [A2] | Agent state and handoffs as text files in the repo, diffable |
| **Immutable, content-addressed history** | git [A7] | Checkpoint agent work as commits; hash-pin inputs |
| **Least privilege by default** | privsep, pledge, unveil [A9] | Deny-by-default tool permissions; agent declares needs |
| **Running code before standard** | IETF [A6] | Trial a rule/skill before adopting (sibling note's STE100 trial) |
| **Small group with taste guards the core** | Knuth [A3]; SQLite not open-contribution [A1]; maintainers [A2] | Human owns merge; agent output = proposal; human signs off (`Signed-off-by` only by humans [A2]) |
| **Provenance** | DCO, `Assisted-by` [A2] | Tag agent-authored commits; record model + tools |

**Lindy effect** (expected remaining life grows with age): consistent with Part A — every system is 20–60 years old and still the default — but it is an observation, not a cause [U]. The causes above are what make the age possible.

---

## Part C — neglected, set aside, forgotten

### C1. Smalltalk
- **Got right:** Ingalls (Byte 1981): "Personal Mastery: If a system is to serve the creative spirit, it must be entirely comprehensible to a single individual"; "Good Design: A system should be built with a minimum set of unchangeable parts"; uniform metaphor; "Reactive Principle: Every component accessible to the user should be able to present itself in a meaningful way for observation and manipulation" [P](https://www.cs.virginia.edu/~evans/cs655/readings/smalltalk.html). Kay: everything is an object; objects communicate by messages; Smalltalk is "a recursion on the notion of computer itself" (HOPL-II, 1993) [P](https://worrydream.com/EarlyHistoryOfSmalltalk/).
- **Set aside:** image-based world clashed with file/VCS tooling; commercial licensing and cost in the 1980s–90s [S].
- **Coming back:** live, inspectable environments: Jupyter notebooks, Pharo [S]; REPL-driven agents.
- **Lesson:** the Reactive Principle is a rule for agent tooling: every object an agent touches (config, process, DB row) should be inspectable in a uniform way. Agents work best on live, queryable state, not guessed state.

### C2. Lisp machines and the REPL/image
- **Got right:** whole OS in one live language, redefinable at runtime; REPL as the primary interface (MIT 1970s → Symbolics, LMI) [S].
- **Set aside:** expensive custom hardware; the late-1980s AI winter; commodity workstations caught up [S].
- **Coming back:** REPL-driven development (Clojure, Emacs Lisp); agents that evaluate expressions in a live process instead of rerunning whole programs [U].
- **Lesson:** a short eval loop is the cheapest verification an agent has. Give agents a REPL into the running system, not just "edit file, rerun suite".

### C3. Plan 9
- **Got right:** three principles: resources "named and accessed like files"; one protocol, 9P; per-process private namespaces; "the unusual properties of Plan 9 stem from the consistent, aggressive application of these principles" (Pike et al., 1995) [P](https://9p.io/sys/doc/9.html).
- **Set aside:** Unix was good enough and entrenched; restrictive early licensing [S].
- **Coming back:** Linux mount namespaces → containers; 9P used by WSL2 and QEMU virtio-9p [S]; `/proc` already partial [S].
- **Lesson:** a per-agent namespace (the agent sees only what was mounted for it) is cleaner than an allow/deny list over a global filesystem. MCP-style tool protocols resemble 9P's "one protocol for every resource" [U, my inference].

### C4. Oberon and "A Plea for Lean Software"
- **Got right:** Wirth, IEEE Computer 28(2), Feb 1995: "Software's girth has surpassed its functionality, largely because hardware advances make this possible"; Oberon showed a full OS + compiler + UI in a fraction of usual resources; quotes Reiser: "Software is getting slower more rapidly than hardware becomes faster" (Wirth's law) [P] (OCR of the scanned paper; local copies `sources/wirth.pdf`, `sources/wirth.ocr.txt`) (Xplore abstract via search; body not read).
- **Set aside:** market rewards features; Oberon had no compatibility story with DOS/Windows/Unix [S].
- **Lesson:** LLMs make code cheap to produce, so bloat is now the default failure. Measure lines added per feature; a whole subsystem should fit in one context window. (Ties to the user's engineering-discipline rule §2.)

### C5. Multics
- **Got right:** MIT/GE/Bell Labs, 1965; hardware protection rings, segmented memory, security designed in [S]. Karger & Schell (ACSAC 2002): PL/I made overflows rare — "a PL/I programmer would have to work very hard to program a buffer overflow error, while a C programmer has to work very hard to avoid programming a buffer overflow error" [S](https://www.Gwern.net/doc/cs/security/2002-karger.pdf) (snippet; PDF not read).
- **Set aside:** cost and complexity; Unix (built by ex-Multics people) won on simplicity [S].
- **Coming back:** memory-safe languages (Rust), hardware capabilities (CHERI) [U].
- **Lesson:** language choice is a security control. When an agent writes new code, default to a language where whole bug classes are impossible.

### C6. Capability-based security (KeyKOS, EROS, E, object-capabilities)
- **Got right:** authority travels with an unforgeable reference, not with the caller's identity. Hardy's *Confused Deputy* (OSR 22(4), 1988): a compiler with "home files license" overwrote the billing file `(SYSX)BILL` when a user named it as debug output — ACLs could not tell whose authority was in use; capabilities can [S](https://pdos.csail.mit.edu/6.1810/2004/readings/hardy88confused.pdf). Miller's thesis *Robust Composition* (JHU, 2006): object-capability discipline for composing "potentially malicious components"; E language and CapDesk as demos [S](https://papers.agoric.com/papers/robust-composition/abstract).
- **Set aside:** ACL/identity-based OSes were entrenched; capability OSes (KeyKOS, EROS) stayed research or niche [S].
- **Coming back:** Capsicum (FreeBSD), WASI, Fuchsia handles, OpenBSD pledge/unveil as a coarse cousin [S].
- **Lesson — the strongest one in Part C:** an LLM agent *is* a confused deputy. It holds the user's authority and takes instructions from untrusted text (web pages, issues, files). Prompt injection is the 1988 billing-file bug. Fix: pass the agent narrow capabilities (this repo, this API token scoped to this action), not ambient user authority.

### C7. Saltzer & Schroeder, "The Protection of Information in Computer Systems" (1975)
- **Got right:** eight principles: economy of mechanism; fail-safe defaults ("Base access decisions on permission rather than exclusion"); complete mediation ("Every access to every object must be checked for authority"); open design; separation of privilege; least privilege; least common mechanism; psychological acceptability [P](https://www.cs.virginia.edu/~evans/cs551/saltzer/).
- **Set aside:** never rejected, routinely ignored.
- **Lesson:** a ready-made review checklist for agent harnesses. Psychological acceptability matters most: permission prompts users click through by reflex fail that principle.

### C8. Tandem NonStop
- **Got right:** Gray, *Why Do Computers Stop* (Tandem TR 85.7, 1985): outages = administration 42%, software 25%, hardware 18%, environment 14%; "one out of 132 software faults was a Bohrbug, the remainder were Heisenbugs"; fail-fast modules either "function correctly or… detect the fault, signal failure and stop operating"; process pairs; transactions; "the key to high-availability is tolerating operations and software faults" [P](https://lasr.cs.ucla.edu/classes/239_1.fall00/papers/gray85.txt).
- **Set aside:** expensive proprietary HW; commodity clusters + replication replaced it; NonStop still sold by HPE [S].
- **Coming back:** Erlang "let it crash" (sibling note), Kubernetes restarts, idempotent retries.
- **Lesson:** most outages are operator error (42%). Agents operating infrastructure are operators — the riskiest category. Make agent actions fail-fast, transactional, and idempotent; restart rather than patch state.

### C9. VMS clusters
- **Got right:** VAXcluster announced 1983, VMS V4.0 1984; multiple machines as "a single system"; distributed lock manager (Kronenberg, Levy, Strecker, ACM TOCS 4(2), 1986) [S](https://research.cs.wisc.edu/areas/os/Qual/papers/vaxclusters.pdf). OpenVMS still maintained (VSI) [S].
- **Set aside:** DEC's decline; Unix/Windows clusters [S].
- **Lesson:** multi-agent work on a shared repo needs a lock manager in the VMS sense — explicit, named, hierarchical locks on files/tasks — not optimistic hope.

### C10. Burroughs B5000
- **Got right:** 1961; designed for ALGOL 60; no assembler — all system software in extended ALGOL; tagged words (later B6000: 3-bit tag; data cannot execute as code) [S](https://en.wikipedia.org/wiki/Burroughs_Large_Systems). Lineage still sold as Unisys ClearPath MCP [S].
- **Set aside:** IBM S/360 and later RISC economics [S].
- **Lesson:** enforce invariants below the layer that can get them wrong. For agents: enforce safety in the harness (sandbox, permission layer), not in the prompt.

### C11. Literate programming
- **Got right:** Knuth (Computer Journal, 1984): treat "a program as a piece of literature, addressed to human beings rather than to a computer"; WEB/CWEB [P](https://www-cs-faculty.stanford.edu/~knuth/lp.html). TeX itself is written in WEB [S].
- **Set aside:** tangle/weave toolchain friction; IDEs and inline comments won [S].
- **Coming back:** notebooks; docs-next-to-code; LLMs read prose + code together.
- **Lesson:** LLMs are the first audience that reads the whole literate program every time. Explaining *why* in prose adjacent to code is now directly useful context, not overhead.

### C12. Engelbart's NLS (1968)
- **Got right:** 1968-12-09 demo, "A Research Center for Augmenting Human Intellect": mouse, outline-structured documents, remote computing, live collaboration with teleconference [P](https://www.dougengelbart.org/content/view/209/).
- **Set aside:** decades ahead of hardware; SRI team dispersed (many to Xerox PARC) [S].
- **Lesson:** Engelbart framed computing as *augmenting* a human team, with structured documents as the shared medium. That is the right frame for agents: structured, addressable shared docs (outlines, IDs per block) beat chat logs.

### C13. Xanadu and transclusion
- **Got right:** Nelson, from 1960: two-way links, transclusion (quote = live reference to the original), versioning, attribution; Nelson on HTML: "ever-breaking links, links going outward only, quotes you can't follow to their origins, no version management" [S](https://en.wikipedia.org/wiki/Ted_Nelson).
- **Set aside:** never shipped at scale; the simple one-way Web won [S].
- **Lesson:** agent citations should be transclusions: quote + stable source pointer (URL + hash or commit), so claims can be followed back. This note's [P]/[S] markers are a weak form of the same idea.

### C14. HyperCard
- **Got right:** Atkinson, 1987-08-11; stacks of cards + HyperTalk; free on every Mac; non-programmers built real tools [S](https://en.wikipedia.org/wiki/HyperCard).
- **Set aside:** Apple stopped developing it (last 2.4.1, 1998), withdrawn 2004 [S].
- **Lesson:** end-user programming is back via LLMs. The HyperCard lesson is the *medium*: an inspectable, editable artifact the user owns. Generated tools should be readable and modifiable by their owner, not opaque output.

### C15. Structured / projectional editors
- **Got right:** Cornell Program Synthesizer (Teitelbaum & Reps, CACM 24(9), 1981): editor as text/tree hybrid; files hold the derivation tree, so syntax errors are impossible [S](https://research.cs.wisc.edu/wpis/abstracts/cacm81.abs.html). Later: JetBrains MPS [U].
- **Set aside:** text editing is faster for experts; tooling interop with plain text [S].
- **Coming back:** tree-sitter, AST-aware refactoring, code graphs (codegraph used in this workspace) [U].
- **Lesson:** agents editing ASTs or symbols (rename symbol, move function) produce fewer broken edits than string replacement. Prefer structure-aware tools for agent edits.

### C16. Prolog / Datalog
- **Got right:** Prolog (Colmerauer, 1972) [S]; Datalog = recursive declarative queries over facts.
- **Set aside:** Japanese Fifth Generation project (1982–92) built on logic programming and missed its goals; general Prolog had performance/cut pitfalls [S].
- **Coming back:** CodeQL: QL "compiles to Datalog and runs on a standard relational database"; static analyses that "scale to millions of lines of code" (Avgustinov et al., ECOOP 2016) [P](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECOOP.2016.2) (local copy `sources/Avgustinov-2016-QL-ECOOP.pdf`).
- **Lesson:** "find all callers that reach X without passing Y" is a Datalog query, not a grep. Give agents a query language over a code graph; it is deterministic where LLM reading is not.

### C17. Forth and APL
- **Forth:** Moore's early work dates from 1968 (Mohasco Industries), but "Moore developed the first complete, stand-alone implementation of Forth in 1971 for the 11-meter radio telescope operated by the National Radio Astronomy Observatory (NRAO) at Kitt Peak, Arizona"; tiny extensible core (Rather, Colburn, Moore, *The Evolution of Forth*, HOPL-II 1993) [P](https://www.forth.com/resources/forth-programming-language/) (full paper; local copy `sources/forth-programming-language.html`). Corrected 2026-10-04: earlier text merged 1968 and NRAO.
- **APL:** Iverson, *Notation as a Tool of Thought*, Turing lecture 1979, CACM 23(8) 1980 [S](https://www.eecg.utoronto.ca/~jzhu/csc326/readings/iverson.pdf).
- **Set aside:** niche syntax; steep learning; special keyboards (APL) [S].
- **Coming back:** array programming in NumPy and ML frameworks owes APL a lineage [U].
- **Lesson:** notation shapes what you can think. A compact DSL for a domain (a query language, a rules format) gives an LLM fewer ways to be wrong than open prose.

### Erlang/OTP
Link only: supervision trees and "let it crash" are in the sibling note.

---

## Top 10 lessons for AI-era software

1. **Write the compatibility promise down and rank it first** → CLAUDE.md "frozen surfaces" list (APIs, file formats, CLI flags); agent changes there need human approval (Linux, curl, SQLite).
2. **The test suite is the spec** → before letting an agent touch a module, pin its behaviour with tests; MC/DC-style coverage on critical paths (SQLite 590:1).
3. **Agent = confused deputy; give capabilities, not ambient authority** → scoped tokens, per-task repo/dir mounts, deny-by-default tool permissions (Hardy 1988, Miller 2006).
4. **Declare needs, then drop the rest** → pledge/unveil-style agent manifests: allowed commands + paths declared at start, harness enforces (OpenBSD).
5. **Humans sign, agents assist** → `Assisted-by:` trailer on agent commits; only a human adds sign-off/merge (Linux kernel 2026 doc).
6. **Evidence over prose** → agent bug reports and PRs must carry a repro or failing test; no unverified summaries (curl bounty ended over AI slop).
7. **Small, single-purpose, revertible changes** → one logical change per agent PR; revert first, debug after (Linux patch rules, PostgreSQL fix-only minors).
8. **Freeze what is done; extend by layers** → mark stable modules read-only for agents; new behaviour goes in plugins/skills (TeX → π, Lua meta-mechanisms).
9. **Query structure, don't grep text** → code-graph / Datalog-style queries and AST-aware edits for agents (CodeQL, structured editors, codegraph).
10. **Fail fast, restart clean, keep it lean** → agent ops are idempotent and transactional; restart over patching state; track lines added per feature (Gray: 42% of outages are operators; Wirth's lean software).

## Unverified / caveats

- **[U]** COBOL scale figures (220B lines, 95% ATM swipes) — widely repeated, Reuters 2017, primary not read.
- **[U]** CHERI, JetBrains MPS, tree-sitter mappings; NumPy–APL lineage; MCP–9P resemblance (my inference).
- **[U]** Lindy effect as an explanation — observation only.
- **Fetched later (2026-10-04, `../../bin/fetch-url`), copies in `sources/`:** Knuth TUGboat 11(4) (`tb30knut.pdf`); Hardy *Confused Deputy* (`ConfusedDeputy.html`, via Wayback); Miller thesis (`markm-thesis.pdf`, via Wayback); Karger & Schell 2002 (`classic-multics.pdf`); curl bounty-end post (`the-end-of-the-curl-bug-bounty.html`). Also VAXcluster paper (`vaxclusters.pdf`, Kronenberg et al.). User-supplied 2026-10-04: z/Architecture *Principles of Operation* SA22-7832-13 (problem-state compatibility quote [P]; "unaffected" wording not in it) and Avgustinov 2016 QL paper (quotes [P]). Checked against originals: Knuth "no further changes except to correct extremely serious bugs" and final version "TeX, Version π" [P]; curl "north of 15%" confirmed rate before, "Starting 2025 … below 5%" [P]. Other claims citing these docs not re-checked.
- **Fetched 2026-10-04 (batch 3):** Wirth *Plea* (cr.yp.to scan, OCR'd → quotes [P]); *The Evolution of Forth* full text (forth.com → 1971 NRAO date corrected).
- **[S] not read at primary:** Burroughs B5000, HyperCard, Xanadu, Cornell Synthesizer (ACM paywall; Wisconsin page is abstract only); COBOL Reuters graphic (JS-only page, no text).
- **[S]** Birth years for Linux, Git, curl, PostgreSQL, OpenBSD, POSIX, IETF RFC numbers — standard history, not re-fetched.
- Kernel `Assisted-by` format differs between doc versions (`AGENT_NAME:MODEL_VERSION` in v7.0 vs `LLM` in latest) — check the version you target.
- No source here measures any of these practices on LLM agents. Transfer is a hypothesis; trial before adopting (see sibling note's STE100 result).
