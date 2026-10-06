# Capability-based security → LLM agents

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Run date: 2026-10-04. Sibling notes: [`../2026-10-03-foundational-software/`](../../2026-10-03-foundational-software/README.md) (brief section C6, not repeated here), [`../2026-10-03-automation-human-factors/`](../2026-10-03-automation-human-factors/README.md) (approval fatigue).

Markers: **[P]** primary-verified this run (local copy in `sources/` or sibling `sources/`) · **[S]** secondary · **[U]** unverified / from memory.

## Question

What did the capability lineage (Dennis & Van Horn → KeyKOS/EROS → E/object-caps → Capsicum, CHERI, seL4, WASI) get right, why did ACL/ambient-authority systems win anyway, and how does it map onto LLM agents: prompt injection as confused deputy, capability handoff to subagents, Willison's "lethal trifecta", DeepMind's CaMeL?

## Method

- Read primary sources and saved them to `sources/`: Hardy 1988, Miller thesis 2006, Miller/Yee/Shapiro "Capability Myths Demolished" 2003, Capsicum (Watson et al. USENIX Sec 2010), CHERI (Woodruff et al. ISCA 2014), seL4 (Klein et al. SOSP 2009) + sel4.systems/About, WASI README + `docs/Capabilities.md`, cap-lore KeyKOS notes, Willison "lethal trifecta" + CaMeL posts, CaMeL arXiv 2503.18813v2.
- Hardy + Miller thesis read from `../2026-10-03-foundational-software/sources/`, not refetched.
- Failed: Dennis & Van Horn 1966 at ACM DL (HTTP 403 on all three fetch tiers). Known only through Miller's citation. KeyKOS OSR paper at cis.upenn.edu: 404, Wayback miss too. EROS paper: not attempted.
- Grepped extracted text for each claim cited here. Did not read any paper end to end.

## Verdict

**Capabilities are the right model for agents, and the field is rediscovering them under other names.** Prompt injection is Hardy's confused deputy, structurally the same bug. The agent holds the user's ambient authority, and an untrusted party chooses what it designates. ACLs can't fix that, because the check asks *who is running*, not *whose request this is* [P: Hardy 1988; Myths 2003]. The workable fixes all bundle designation with authority (scoped handles, per-task grants) and keep untrusted data out of control flow. CaMeL does exactly that, and it is the only scheme here with a provable guarantee: 77% of AgentDojo tasks solved with provable security, vs 84% undefended [P: CaMeL abstract]. Capabilities lost on history: incumbency, the myths, and adoption cost. They did not lose on merit [P: Myths; Capsicum §1; U for the full history]. The agent stack can still pick its foundation today. MCP and tool permissions are being designed now.

## Comparison

| System | Year | Unit of authority | Key idea | Deployment fate | Agent analogue |
|---|---|---|---|---|---|
| Dennis & Van Horn | 1965 TR / CACM 1966 | capability in a C-list [U] | "Programming Semantics for Multiprogrammed Computations": unified permissions + program behavior [P via Miller thesis p.57] | paper; seeded the lineage | the model itself |
| Hardy, Confused Deputy | OSR 22(4) 1988 | — | compiler with "home files license" overwrote `(SYSX)BILL` [P] | the canonical argument | prompt injection with tool access |
| KeyKOS (Tymshare → Key Logic) | ~1975+ | key (capability) | pure-cap OS. Directories etc. built *on* caps. "capabilities must be the foundation" [P: Hardy 1988; cap-lore KK] | niche commercial | — |
| EROS → CapROS/Coyotos | 1990s–2000s | capability | KeyKOS successor, different tradeoffs [P: cap-lore KK]. Persistence, fast IPC [U] | research | — |
| E / object-capabilities (Miller) | thesis 2006 | object reference | POLA via reference passing. Authority ≠ permission. Key-centric vs name-centric designation [P: Miller §3, §8] | E niche. Ideas live on in JS (SES/Agoric) [U] | subagent = object you hand references to |
| Capsicum (FreeBSD) | 2010 | file descriptor + rights mask | `cap_enter` → no global namespaces, irreversible, inherited by children. Rights only narrow [P §2.1] | shipped in FreeBSD [P "planned for FreeBSD 9"; on by default from 10 U] | "capability mode" agent: only pre-opened handles |
| CHERI | ISCA 2014 → Arm Morello [U] | hardware capability (tagged fat pointer) | unforgeable pointers via tagged memory. Hybrid with paging [P] | prototypes, Morello board [U] | — (memory safety of the host) |
| seL4 | SOSP 2009 | kernel capability (CSpace) | 8,700 lines C + 600 asm, machine-checked functional correctness. All kernel objects via caps [P] | deployed in defence/automotive [U]. Security proofs now on AArch64 [P: About page] | verified small TCB enforcing the policy |
| WASI | 2019– [U] | link-time imports + runtime handles | Wasm has no syscalls. *All* I/O is a granted capability. Attenuate by linking a wrapper component [P: Capabilities.md] | production (Wasmtime etc.) [U] | tool = imported capability, wrapper = attenuation |
| CaMeL (DeepMind) | arXiv 2503.18813, 2025 | per-value metadata ("capabilities") | P-LLM writes plan code. Q-LLM parses untrusted data, no tools. Interpreter tracks data flow, enforces policy at tool calls [P] | research prototype (open source) [P] | the direct application |

## Body

### 1. Core concepts (what the lineage actually claims)

- **Ambient authority:** the process acts "with the full power of the user" [P: Capsicum §1]. "All widely-deployed operating systems today ... work on this principle" [P: Miller thesis §3]. Solitaire can delete any file you can [P: same].
- **POLA:** grant "only the authority it needs to do its job". Miller uses *authority* (effects possible, including indirectly via others) over Saltzer-Schroeder *privilege* [P: Miller §3 fn1, Part II intro]. Static sandbox policies fail because "the least authority needed ... changes as execution progresses". Authority must be granted just-in-time [P: Miller §3]. **This is the agent problem exactly:** you don't know the tool set a task needs up front.
- **Designation + authority bundled:** `cat < file` (shell opens and passes the fd) is key-centric. `cp src dst` (program opens by name with *its own* authority) is name-centric, and confused-deputy prone [P: Miller §3, the cp/cat example]. Capsicum is built on this: a sandboxed process gets fds, not paths [P §2].
- **Confused deputy:** the compiler couldn't be fixed by name checks. The name "SYSX" didn't exist when its code was written, and BILL "is not the only sensitive file" [P: Hardy 1988]. The fix is structural, not a blocklist. Blocklists are the 1988 version of "guardrails".
- **Myths that killed adoption:** Equivalence (ACLs ≡ caps), Confinement (caps can't confine), Irrevocability (caps can't be revoked). All false for pure object-caps. Revocation = caretaker/forwarder object [U for the forwarder mechanism detail; P that the myths are refuted]. The myths were "cited as reasons to avoid adopting capability models" [P: Myths abstract/intro]. ACLs lack defense against confused deputies "inherent in ambient authority systems" [P: Myths conclusion].

### 2. Why ACLs won historically

- **Incumbency/compatibility:** UNIX has "less fine-grained access control than capability systems, but [is] very widely deployed". Capsicum's whole pitch is an *adoption path* inside UNIX [P: Capsicum abstract]. Lesson: you win by retrofitting caps into the incumbent, not by replacing it.
- **Misconceptions:** see Myths above [P].
- **Retrofitted sandboxing cost:** compartmentalising Chromium took "hundreds of lines ... to, in one case, 22,000 lines of C++", and every platform's sandbox had flaws [P: Capsicum §1].
- **Hybrid half-measures:** "Some systems tried to add capabilities to the traditional mechanisms and sometimes suffered more from the combined disadvantages" [P: Hardy 1988].
- **Hardware capability machines were slow/complex (iAPX 432, Plessey 250, CAP)** → caps got a reputation for being costly. Hardy claims the opposite for KeyKOS: smaller and faster than ACL equivalents [P for Hardy's claim; U for the hardware history].
- **Identity is what admins and auditors understand.** User/group/role maps onto orgs and compliance [U, my inference]. Willison: "I still haven't fully figured out AWS IAM" [P: CaMeL post]. Even the ACL route has a usability tax.

### 3. Mapping to LLM agents

**3a. Prompt injection = confused deputy.** Deputy = agent. Client = whoever authored text in its context (web page, issue, email, tool output). Authority = the user's tokens/filesystem/shell. Hardy's compiler got a *file name* from the client and used *its own* license. The agent gets an *instruction* from the page and uses the *user's* credentials. CaMeL names the cause: untrusted data must "never impact the program flow" [P: CaMeL abstract]. Willison traces it to concatenating trusted and untrusted text "into the same token stream", the same anti-pattern as SQL injection [P: Willison CaMeL post]. Claim that it's *identical* to Hardy: my framing [U as a published equivalence; Myths/Hardy support the structure P].

**3b. Lethal trifecta** (Willison, 2025-06-16; primary for his own term) [P]: (1) access to private data, (2) exposure to untrusted content, (3) ability to communicate externally. "If your agent combines these three features, an attacker can easily trick it". MCP is singled out because it "encourages users to mix and match tools from different sources" [P]. Guardrails catching "95% of attacks" are "a failing grade" [P]. Capability reading: the trifecta is ambient authority over three resource classes at once. POLA says no single principal (agent context) should hold all three. Break any leg per task.

**3c. Capability handoff to subagents.** Object-cap rule: a child gets only references the parent explicitly passes. "Only connectivity begets connectivity" [U wording; concept P in Miller Part II]. Attenuation: wrap a capability in a narrower forwarder [P: WASI link-time attenuation via wrapper component; Capsicum rights "must be a subset of the original rights" §2.2]. Agent translation: a subagent should start in "capability mode" (Capsicum `cap_enter`: no global namespace, irreversible, inherited [P]) with explicitly passed handles (a dir, one repo, a scoped token), never the parent's full tool list or env vars. Most agent harnesses today pass inherited ambient env/tools by default [U, not surveyed].

**3d. CaMeL design** [P throughout, arXiv 2503.18813v2]:
- Builds on Willison's 2023 Dual-LLM pattern: Privileged LLM plans, Quarantined LLM sees untrusted data with no tools.
- Dual-LLM alone still leaks: an injected Q-LLM can corrupt the *data flow* (e.g. which doc, which recipient) while control flow is safe.
- CaMeL: P-LLM emits pseudo-Python. A custom interpreter runs it, keeps a data-flow graph, and attaches capabilities (provenance + allowed readers) to every value. Policies are checked at each tool call. Violations are blocked or go to user approval.
- Inspired by CFI, access control, and IFC (Denning 1977). "CaMeL does not rely on model behavior modification".
- Results: 77% tasks with provable security vs 84% undefended (AgentDojo).
- Limits: no defense against text-to-text attacks (misleading summaries, injected phishing links). Side channels are real (indirect dependency, exceptions, timing; §7). Not fully autonomous. Users must write and maintain policies → "user fatigue" [P paper; Willison post].
- Note: CaMeL's "capabilities" are closer to **IFC labels on values** than to object-capability references. The paper says "capability" in the "standard security definition" [P]. That it blends IFC with caps is my reading [U].

**3e. Where the analogy breaks** [U, analysis]:
- An LLM is not a deterministic deputy. You can't audit its code for "uses its own authority on client-supplied names". Every input is a potential designation. So the fix must live *outside* the model (interpreter, kernel, harness), as in CaMeL / Capsicum / seL4's small TCB.
- Capabilities stop *unauthorized* effects, not *authorized-but-wrong* ones (CaMeL's text-to-text gap). They complement evaluation; they don't replace it.

## Top lessons for AI-era work

1. **Agent = deputy, so never run it on ambient user authority.** Give per-task scoped tokens and mounted dirs, not your shell env/keychain [Hardy; Capsicum].
2. **Bundle designation with authority.** Pass the agent a handle (open fd, pre-scoped API client), not a name it opens with broad creds. The `cat <` style beats `cp` [Miller §3].
3. **Break the trifecta per context.** Any session that reads untrusted content gets either no private data or no egress (network allowlist, no email/HTTP tools) [Willison].
4. **Subagents start in capability mode.** Empty tool set + explicitly passed, attenuated handles. Irreversible within the subtree [Capsicum `cap_enter`].
5. **MCP tools are imports, so attenuate by wrapping.** Front each MCP server with a proxy exposing a narrowed surface (read-only, one repo, one channel), as WASI does via link-time wrapper components [WASI Capabilities.md].
6. **Untrusted text must not steer control flow.** Plan from the trusted prompt only. Parse untrusted data in a tool-less quarantined model whose outputs are values, not instructions [CaMeL; Dual LLM].
7. **Track provenance on values and enforce at the sink.** Check "may this data go to this recipient" at tool-call time, not at prompt time [CaMeL].
8. **Blocklists/guardrails are Hardy's name-check fix.** They fail on the next unforeseen name. Treat 95% detection as a fail [Hardy; Willison].
9. **Keep the enforcer small and outside the model.** Harness/sandbox/interpreter is the TCB. Verify it, don't prompt it [seL4; CaMeL].
10. **Don't push policy-authoring onto users.** Approval prompts decay into rubber-stamping. Ship robust defaults and escalate rarely [CaMeL §limits; Willison; sibling automation-human-factors].
11. **Win by retrofit.** Add capability mode to the existing harness (fd-passing, scoped tokens) rather than waiting for a pure-cap agent OS [Capsicum adoption-path argument].

## Unverified / caveats

- **Dennis & Van Horn 1966** not read (ACM DL 403). Title/date via Miller's thesis citation [DH65], which dates it 1965 (MIT TR). The CACM 9(3) 1966 venue, the C-list terminology, and "spheres of protection" are [U].
- **KeyKOS architecture paper** (Hardy, OSR 1985) not fetched (404 + Wayback miss). KeyKOS facts come only from Hardy 1988 + cap-lore notes.
- **EROS** specifics (Shapiro et al., SOSP 1999; persistence, IPC speed) [U]. Only cap-lore's lineage statement is [P].
- **CHERI → Arm Morello**, deployment status [U]. Only the ISCA 2014 model is [P].
- **seL4 deployment** (defence/automotive) [U]. Saved About page is JS-heavy, and only its headings were confirmed.
- **Capsicum default-on in FreeBSD 10** [U]. Paper says "planned for FreeBSD 9".
- **WASI dates** and production runtimes [U]. The capability model text is [P].
- **History of hardware capability machines** (iAPX 432 etc.) being slow [U].
- **"Only connectivity begets connectivity"** exact wording and caretaker revocation mechanism [U]. Not located in this run's greps.
- **Agent-harness defaults** (inherit env/tools) not surveyed [U].
- **Equating prompt injection with confused deputy** is this note's synthesis [U as citation], though well supported structurally.
- **CaMeL numbers** are from v2 (24 Jun 2025) on AgentDojo only. Results on other benchmarks were not checked.
- Extraction was grep-based. Claims sit near the grepped lines, but the surrounding context was skimmed, not studied.
