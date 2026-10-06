# Telecom reliability engineering: lessons for agent protocols

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Date: 2026-10-03 (run 2026-10-04). Markers: **[P]** primary-verified (text read in saved source), **[S]** secondary, **[U]** unverified / from memory.

## Question

What did telecom (Bell System ESS switches, SS7, ITU-T SDL/MSC/TTCN-3, ISO/IEC 9646, feature-interaction research) learn about availability objectives, fault-tolerant recovery, cascade failure, state-machine specs and conformance testing, and what carries over to agent protocols (MCP) and agent systems?

## Method

- Downloaded and grepped full BSTJ issues: Sept 1964 (No. 1 ESS special issue) and Sept 1977 (No. 4 ESS special issue) from bitsavers mirror.
- Primary AT&T statement on 1990-01-15 outage: "Technical background on AT&T's network slowdown", reproduced verbatim in RISKS 9.63 (via TELECOM Digest / AT&T Consultant Liaison Program).
- Calder et al. 2003 (Computer Networks 41) for feature interaction; ITU-T rec pages for Z.100/Z.120/Z.161/Q.700 status; MCP spec 2025-06-18 lifecycle page.
- Not fetched: Z.100/Z.120 PDF bodies, ISO/IEC 9646 text (paywalled), 5ESS AT&T Tech J, SS7 MTP recs Q.704 body, FCC reports. Those claims marked [U]/[S].
- Sources saved in `sources/` (PDFs + extracted `.txt`).

## Verdict

- The "2 hours down in 40 years" ESS objective is real and stated in BSTJ: No. 1 ESS maintenance plan (1964) and re-applied to No. 4 ESS (1977) [P]. ~3 min/yr ≈ 99.9994% (own arithmetic).
- They hit it by **design for recovery, not for correctness**: duplicated units, hardware match/check circuits, fault-recognition programs that pick a working configuration in ms, and an **escalating ladder of initialization phases** (save calls at low phases, tear down only at the top) [P].
- The 1990 collapse shows the dark side: the **recovery path itself was the propagation path**, the bug was in a *rarely exercised* recovery/state-update window, and it was deployed **fleet-wide with identical code** so redundancy gave no diversity [P].
- Spec/test side: telecom formalized behavior as communicating EFSMs (SDL), scenarios (MSC), and separately-standardized abstract test suites (ISO 9646 → TTCN-3) [P titles / U details]. MCP today has a prose lifecycle with MUST/SHOULD but no normative state machine and no standardized abstract conformance suite [P for spec text; U for "no official suite" as of 2026-10].
- Feature interaction (call waiting vs call-forward-busy) is the direct ancestor of tool/agent-capability interaction: features correct in isolation, broken in composition [P].

## Comparison

| Topic | Telecom practice | Evidence | Agent-era analogue | Gap |
|---|---|---|---|---|
| Availability objective | 2 h office downtime / 40 yr, apportioned to subsystems (CC ≤ ~1 h/40 yr) | BSTJ 43(5) Downing et al.; BSTJ 56(7) Ritchie & Tuomenoksa [P] | SLOs for agent runs / MCP servers | Rarely apportioned per component |
| Fault detection | Duplicated central control, cycle-level match circuits | BSTJ 43(5) [P] | Dual-run / judge-model cross-check | Costly; usually skipped |
| Recovery | Phases 1-4, escalating severity, triggers + phase history | BSTJ 56(7) Meyers et al. [P] | Retry → reset context → restart session → human | Usually flat retry |
| Overload signalling | "Send no new calls" to neighbors during 4-6 s recovery | AT&T 1990 statement [P] | Backpressure / 429 / cancellation | MCP: timeouts SHOULD, no busy signal |
| Cascade | Same flaw in all 114 4ESS DLNs; recovery msgs re-triggered it | AT&T statement [P]; 114 count [S] | Same model/prompt/SDK in every agent | Monoculture |
| Behavior spec | SDL (Z.100) EFSMs; MSC (Z.120) scenarios | ITU-T rec pages [P titles]; semantics [U] | MCP lifecycle prose + sequence diagram | No normative FSM |
| Conformance | ISO/IEC 9646: ATS, PICS/PIXIT; TTCN → TTCN-3 (Z.161, ETSI ES 201 873) | ISO scope [S]; Z.161 page [P]; PICS details [U] | MCP Inspector / SDK tests | No standardized ATS |
| Feature interaction | CW vs CFB; OCS vs CFB; FI workshops since 1992 | Calder 2003 [P] | Tools/skills/hooks composing badly | No detection discipline |

## Body

### 1. Availability objectives (BSTJ, verified)

- Keister, Ketchledge, Vaughan, "No. 1 ESS: System Organization and Objectives", BSTJ 43(5) Sept 1964, p. 1841: new system "must at least be comparable to existing offices. This means outages of no more than a few minutes in 40 years" [P].
- Harr, Hoover, Smith, "Organization of the No. 1 ESS Stored Program", same issue, p. 1923: "In forty years of continuous operation, the total time the central processor may be out of service is measured in minutes" [P].
- Downing, Nowak, Tuomenoksa, "No. 1 ESS Maintenance Plan", same issue, p. ~1964: "To meet our dependability objective of 2 hours down time in 40 years for the system, the central control down time should not exceed approximately 1 hour in 40 years"; with duplication, CC needs MTBF 1200 h [P]. Note: two different numbers in same issue — "few minutes" (comparable to electromechanical offices / processor) vs "2 hours" (system objective). Popular quote conflates them.
- Ritchie & Tuomenoksa, "No. 4 ESS: System Objectives and Organization", BSTJ 56(7) Sept 1977, p. ~1019: "the current ESS objective of no more than 2 hours of office down time per 40 years was applied ... These objectives were then apportioned to the system components" [P].
- Lesson embedded: objective set at system level, then **budgeted down** to components; redundancy "provided primarily for dependability rather than to increase the traffic handling capacity" (Downing et al. p. ~1961) [P].

### 2. 1ESS / 4ESS / 5ESS fault tolerance and recovery

- 1ESS: central control, program store bus and program store "fully duplicated" (BSTJ 43(5), Downing et al.) [P]. Duplicate CCs exchange internal state; match circuits compare 24 bits per op, two matches per 5.5 µs cycle [P]. Check circuits → interrupt sequencer → "fault-recognition" programs that "determine quickly an operational system configuration, establish it ... and then return to call processing", typically "in a few milliseconds" [P]. Distinguishes **error** (not reproducible under program control) from **fault** (reproducible) [P]. Hardware "emergency-action" sequencer rearranges active/standby units even with a broken clock [P].
- 4ESS (BSTJ 56(7)): system-integrity layer with four initialization phases (Cieslak et al. p. 1116; Meyers, Routt, Yoder "Maintenance Software" pp. 1162-64) [P]:
  - Phase 1: assumes hardware + permanent memory good; reinit specific transient memory; **saves all calls**.
  - Phase 2: reconfigures peripherals, reinit all transient memory; saves stable calls.
  - Phase 3: "assumes nothing is good"; rebuilds processor core, verifies/reloads permanent memory; saves stable calls.
  - Phase 4: manual only; tears down all calls.
  - Triggers include sanity-timer timeout, excessive audits/interrupts, duplex failure, "excessive lower phases"; requests "can be escalated based upon the recent occurrence of other phases" [P].
  - Philosophy: "initializing memory as opposed to auditing and correcting memory. Initialization is generally faster and more effective" [P]. Phases last "1 second up to 1 minute" [P].
- Audits: routine data-structure audits that can escalate to a phase (Meyers et al. p. ~1160) [P].
- 5ESS: distributed (administrative module + switching modules), modular software; I did not read the AT&T Technical Journal 1985 5ESS issue [U]. Claims of 5ESS availability figures omitted.

### 3. SS7 signalling

- CCITT/ITU-T Q.700 "Introduction to CCITT Signalling System No. 7" (11/88, 03/93 in force) [P title/status]. Out-of-band common-channel signalling: call-control messages (e.g., ISUP IAM) travel on a separate packet network from voice trunks [U detail]. 4ESS already used CCIS (SS6 predecessor) in 1977 (BSTJ 56(7) p. 1116) [P].
- MTP level 3 (Q.704) defines link changeover/changeback, signalling-route management, congestion control [U — not read].
- Architectural point: control plane shared by all switches = shared fate. A fault in control-message handling crosses the whole network at control-plane speed [U as general claim; 1990 is the instance, P].

### 4. January 15, 1990 AT&T collapse (primary account)

From AT&T "Technical background on AT&T's network slowdown, January 15, 1990", reproduced in RISKS 9.63 (posted 1990-01-28/29) [P]:
- ~14:30 EST a New York 4ESS had "a minor hardware problem" → normal fault recovery → suspended new calls 4-6 s; sent neighbors "no new calls" messages [P].
- On resume it sent IAMs. Neighbors' **Direct Link Node** (DLN, the CCS7 front-end processor) began updating status map; "as the result of a software flaw, this DLN processor was left vulnerable to disruption for several seconds"; two IAMs within 1/100 s "caused some data to become damaged"; DLN taken out of service to reinitialize [P].
- Mate DLN took over, got hit by the same pattern, isolating the switch from CCS7; "effect cascaded through the network"; sustained by "the constant pressure of the traffic load" [P].
- Flaw introduced in **all** 4ESS switches via mid-December update meant to reach **backup signaling network more quickly** — a reliability feature [P]. "Rigorously tested in laboratory environments" [P].
- Mitigation: suspend signalling on backup links to cut message load; last link cleared 23:30 EST; next day rolled back to previous program, reproduced in lab, fixed [P]. Calling volume "less than a normal Monday" [P].
- Not in AT&T statement: the C `break`-inside-`if`-inside-`switch` bug story comes from a forwarded private email in RISKS 9.69 and a student paper [S]; "114 switches", "~50% of calls failed", "$60M" from press/secondary [S].
- Shape of failure: (a) bug in rare recovery/state-transition window; (b) recovery broadcast is the trigger; (c) duplicated processor runs identical code → common-mode; (d) fleet-wide synchronous rollout; (e) operators lacked a model of the mechanism ("we had to infer what was happening by looking at the signaling messages") [P].

### 5. SDL (Z.100) and MSC (Z.120)

- ITU-T Z.100: SDL; 11/88 version "Replaces Recommendations Z.100 to Z.104 and Rec. X.250"; current Z.100 (06/21) "Overview of SDL-2010" [P].
- Z.120 Message Sequence Chart; in force 02/11; Annex B formal semantics (04/98) [P].
- SDL models systems as agents (blocks/processes) = communicating extended finite state machines with asynchronous signals over channels, per-process input queues; unexpected signals are implicitly consumed (discarded) unless saved [U — from memory, Z.100 body not read]. The "save" construct is exactly the missing behavior in the 1990 bug (second message should have been deferred) [U analogy; secondary account S].
- MSC: scenario/trace notation for requirements and test purposes, complements SDL [U].

### 6. Conformance testing: ISO/IEC 9646, TTCN-3

- ISO/IEC 9646-1:1994 "Conformance testing methodology and framework — Part 1: General concepts": methodology for testing conformance of products to OSI protocol specs; proformas for suppliers to state supported capabilities [S via ISO/SCC catalog summaries].
- Concepts: abstract test suite (ATS) independent of implementation; PICS (protocol implementation conformance statement: which options you claim) and PIXIT (extra info for testing); test purposes; verdicts pass/fail/inconclusive [U — standard not read].
- TTCN-3: ITU-T Z.161 "TTCN-3 core language" (formerly Z.140; in force 10/23) [P]; ETSI ES 201 873 series [U]. Used for 3GPP/ETSI conformance suites [U].
- Point: telecom separated **spec**, **claimed option set** (PICS), and **abstract test suite**, all standardized; interop by certification not by "works with the reference client" [U as characterization].

### 7. Feature interaction

- Calder, Kolberg, Magill, Reiff-Marganiec, "Feature interaction: a critical review and considered forecast", Computer Networks 41 (2003) 115-141 [P]:
  - Features "usually developed and tested in isolation"; combining them causes "behavioural modifications" [P].
  - Call waiting + call-forward-on-busy: one must be compromised [P]. Originating call screening (A blocks C) vs B's CFB to C: one user's feature defeated [P]. Different features activate at different call stages and locations [P].
  - Three research lines: software-engineering approaches, formal methods, on-line (run-time) techniques; FI Workshops since 1992 [P].
- Cameron, Griffeth, Lin, Nilson, Schnure, Velthuijsen, "A feature interaction benchmark for IN and beyond", IEEE Commun. Mag. 31(3) 1993 [S citation via search]; core cause: features' intended behavior not clearly specified [S].

### 8. MCP spec today (for contrast)

MCP spec 2025-06-18 "Lifecycle" [P]:
- Phases initialization → operation → shutdown; client MUST send `initialize`; `initialized` notification; SHOULD NOT send non-ping requests before handshake.
- Version negotiation: server answers same or its latest; client SHOULD disconnect if unsupported.
- Capability negotiation; both MUST "only use capabilities that were successfully negotiated" (~PICS).
- Timeouts: SHOULD set per request, SHOULD send cancellation, SHOULD enforce max timeout even with progress notifications.
- No shutdown message; no defined overload/busy signal; state machine given as sequence diagram, not normative EFSM [P from page].

## Top lessons for AI-era work

1. **Set a system availability budget, then apportion it** (ESS 2 h/40 yr → CC 1 h) — give each MCP server/tool a failure budget derived from the agent task SLO, not ad hoc retries.
2. **Escalating recovery ladder with history** (4ESS phases 1-4) — agent harness: retry call → reset tool session → re-`initialize` MCP → restart agent with checkpoint → human; escalate on recent-recovery count, not single error.
3. **Reinitialize beats repair** (4ESS: init memory rather than audit-and-correct) — on corrupted agent context, rebuild from durable state rather than ask the model to patch its own context.
4. **Preserve "stable calls" at low recovery levels** — recovery should keep completed/committed work (files, tool results) and only drop in-flight steps.
5. **Recovery traffic is a cascade vector** (1990) — MCP reconnect/`list_changed`/retry storms need jitter, rate limits, and a defined "busy/do-not-send" signal; spec lacks one today.
6. **Test the rare transitions, not the happy path** — conformance suites for MCP should fuzz message timing during initialize, reconnect, cancellation and capability change.
7. **Specify deferred vs discarded messages** (SDL save vs implicit consume) — MCP should state normatively what a peer does with requests arriving in each lifecycle state. [U: SDL "save" semantics are from memory, not read in Z.100]
8. **Redundancy without diversity is not redundancy** (mate DLN, same code) — fallback agent/model/tool should differ in implementation, or failover just replays the bug.
9. **Staged rollout, not fleet-wide** (mid-December update to all switches) — roll new prompts/skills/MCP server versions by canary; keep instant rollback (AT&T reverted next day).
10. **Normative state machine + MSC scenarios + abstract test suite** — publish MCP lifecycle as an EFSM, example traces as MSC-style sequences, and a PICS-like capability claim checked by an independent ATS.
11. **Feature interaction = tool/skill composition** — treat hooks, skills, tools as features; test pairwise combinations; declare intended behavior (CW vs CFB ≈ two tools both claiming a trigger).
12. **Build an operator model of the mechanism before the incident** — AT&T engineers had to infer behavior from message traces; agent systems need trace logs at protocol-message granularity.

## Unverified / caveats

- RISKS 9.63 is a relay of AT&T's text, not an AT&T-hosted document; treated [P] because verbatim and attributed. No FCC report on the 1990 event located.
- C `break` bug narrative: forwarded email (RISKS 9.69) + 1995 student paper; never confirmed in AT&T statement [S].
- "114 switches", "50% calls failed", "$60M lost", "~50M calls blocked": press/secondary [S].
- SDL semantics (EFSM, implicit consumption, save), MSC role, ISO 9646 PICS/PIXIT/ATS details, TTCN-3 ETSI numbering, Q.704 MTP functions: from memory [U].
- 5ESS architecture/availability: not read [U].
- BSTJ page numbers for some quotes approximate (pdftotext ordering) — marked "~".
- "No official MCP conformance suite" as of 2026-10: not verified [U].
- Cameron et al. 1993 content: search snippet only [S].

## Related

- [2026-10-03-proven-legacy-standards](../../2026-10-03-proven-legacy-standards/) — Erlang supervision (descendant of ESS-style escalation), Postel / RFC 9413.
- [2026-10-03-foundational-software](../../2026-10-03-foundational-software/) — IETF process, TCP/IP.

## Sources (saved in `sources/`)

- `BSTJ_V43N05_196409_Part_1.pdf` / `bstj43.txt` — https://bitsavers.mirrorservice.org/magazines/Bell_System_Technical_Journal/BSTJ_V43N05_196409_Part_1.pdf
- `BSTJ_V56N07_197709.pdf` / `bstj56-7.txt` — https://bitsavers.mirrorservice.org/magazines/Bell_System_Technical_Journal/BSTJ_V56N07_197709.pdf
- `risks-9-63.*` — https://catless.ncl.ac.uk/Risks/9/63 (AT&T statement)
- `risks-9-69.*` — https://catless.ncl.ac.uk/Risks/9/69 (C break email, WSJ Feb 1990)
- `att_collapse.html` — https://users.csc.calpoly.edu/~jdalbey/SWE/Papers/att_collapse (Wayback copy; student paper, secondary)
- `fiwcomnet.pdf` / `calder2003.txt` — https://www.cs.stir.ac.uk/~mko/fiwcomnet.pdf
- Not saved: ITU-T rec pages https://www.itu.int/rec/T-REC-Z.100/en, .../T-REC-Z.120/en, .../T-REC-Z.161/en, .../T-REC-Q.700/en; MCP https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle; ISO https://www.iso.org/standard/17473.html
