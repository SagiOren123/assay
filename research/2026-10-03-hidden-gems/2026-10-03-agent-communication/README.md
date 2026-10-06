# Agent communication: Grice, speech acts, KQML/FIPA-ACL → A2A/MCP

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Date: 2026-10-04. Markers: [P] read in a saved primary copy in `sources/`; [S] secondary (lecture notes, search-engine snippet of the primary, or a primary quoting another); [U] unverified / written from memory. Source map: `sources/INDEX.md`.

## Question

Grice's cooperative principle, maxims, implicature; speech act theory (Austin, Searle: performatives, illocutionary force); ACLs KQML and FIPA-ACL (performatives, interaction protocols); why ACLs faded (mentalistic-semantics debate, Singh 1998); what A2A/MCP borrowed or ignored. Lessons for explicit message intent, implicature-free prompts, typed performatives in agent handoffs.

## Method

- Fetched + read: Finin et al. 1994 KQML paper [P], Singh 1998 IEEE Computer [P], A2A spec v1.0.0 [P], MCP spec 2025-11-25 overview + base protocol [P]. PDFs/HTML → text, grepped claims.
- Grice 1975: no open copy of the chapter found; used S. Marc Cohen's UW lecture handout quoting it → [S].
- Austin 1962, Searle 1969: books, not fetched → [U] except where Singh 1998 restates the act taxonomy [P for Singh's version].
- FIPA SC00037J / SC00061G / SC00026H: fipa.org 403 (curl, browser UA, Wayback, WebFetch); Unicamp mirror 404; PUCPR mirror timed out. Only search snippets of fipa.org pages → [S]; formal-model details [U].
- Note on numbering: the task brief swapped them. **SC00037 = Communicative Act Library; SC00061 = ACL Message Structure** [S: fipa.org titles in search results].
- Not done: MCP tools page (tool annotations detail), A2A "Life of a Task" docs, Labrou & Finin 1997 KQML semantics.

## Verdict

- **The idea that survived: put the act type outside the content.** KQML: "The performative signifies that the content is an assertion, a query, a command, or any other mutually agreed upon speech act" and the transport ignores content [P Finin 1994 §3]. FIPA: performative is the only mandatory field [S]. That separation is the transferable lesson.
- **What died: mentalistic semantics.** FIPA (via Arcol) defined acts by sender/receiver beliefs and intentions. Singh: such semantics "supposes, in essence, that agents can read each other's minds", so compliance is untestable; argued for public, commitment-based semantics [P Singh 1998]. Plus no killer app, heavy ontology dependence [U, general consensus].
- **A2A/MCP kept the envelope and the protocol state machine, dropped the performative vocabulary.** A2A Message = `messageId`, `role`, `parts`, optional `contextId`/`taskId`/`referenceTaskIds`; no act-type field [P]. Intent lives in free text. Act-like semantics moved into **task states** (`SUBMITTED, WORKING, INPUT_REQUIRED, AUTH_REQUIRED, COMPLETED, FAILED, CANCELED, REJECTED`) [P] ≈ FIPA request-protocol `agree/refuse/failure/inform` [U mapping]. MCP: JSON-RPC request/response/notification + typed primitives (tools, resources, prompts, sampling, elicitation, roots) [P]: a closed method set, i.e. performatives by another name, but for tool calls, not peer dialogue.
- **Singh's social-commitment view won by default.** A2A: "Opaque Execution… without needing to share their internal thoughts, plans, or tool implementations" [P]; MCP: tool annotations "considered untrusted" [P]. Neither presumes Gricean sincerity: both specify observable behavior only.
- **Gap for LLM handoffs:** the natural-language payload reintroduces Gricean implicature at the content layer. Fix in your own conventions: name the act + expected reply in a fixed header, write content to avoid needing inference.

## Comparison

| | Grice / speech acts | KQML (1994) | FIPA-ACL (2002) | A2A v1.0 | MCP 2025-11-25 |
|---|---|---|---|---|---|
| Unit | Utterance; illocutionary act | `(performative :content … :language … :ontology …)` [P] | Message; performative mandatory, others optional [S] | Message{role, parts} inside Task/context [P] | JSON-RPC request / result / error / notification [P] |
| Act typing | Implicit force, recoverable by hearer [S/U] | ~2 dozen reserved performatives, 7 categories (ask-if, ask-one, tell, achieve, subscribe, advertise, recruit, broker…) [P] | ~22 communicative acts (inform, request, propose, cfp, agree, refuse, failure…) [U count] | None on Message; task state carries outcome [P] | Method name (`tools/call`, `sampling/createMessage`…) [P basic; method names U] |
| Semantics | Cooperative presumption; implicature [S] | Informal in paper; KB-oriented ("virtual knowledge base") per Singh [P Singh] | Mentalistic (beliefs, intentions; from Arcol) [P Singh] [U formal detail] | Operational: lifecycle, MUSTs [P] | Operational: MUSTs on IDs, responses [P] |
| Sincerity | Quality maxim [S] | Not demanded [P Singh] | Required via preconditions [P Singh] | Opaque; not assumed [P] | Annotations untrusted [P] |
| Protocols | — | Facilitator patterns: broker, recruit, recommend, subscribe [P] | Interaction protocols (Request, Contract Net…) [U detail] | Task lifecycle + streaming/push [P] | Lifecycle (init/operate/shutdown) [U, page not read] |
| Discovery | — | `advertise`, facilitators [P] | Directory facilitator [U] | Agent Card + AgentSkill {id,name,description,tags,examples} [P] | Capability negotiation at init [U] |
| Fate | Live theory | Faded [U] | Faded; JADE-era research use [U] | Active (LF, v1.0.0) [P] | Active [P] |

## Body

### Grice: cooperative principle, maxims, implicature
- CP: "Make your conversational contribution such as is required … by the accepted purpose or direction of the talk exchange" [S Cohen handout quoting Grice].
- Maxims [S]: Quantity (be informative; not more than required), Quality (not false; not without evidence), Relation (be relevant), Manner (perspicuous: avoid obscurity, ambiguity; brief; orderly).
- Infringements: violate, opt out, clash, flout [S]. Conversational implicature: S says p, implicates q if S presumed cooperative, q needed to keep that presumption, S expects hearer able to work it out [S].
- Relevance to LLMs: an LLM reader assumes your prompt is cooperative and fills gaps by implicature, e.g. a mentioned-but-unexplained constraint gets treated as important (Relation). Everything conveyed only by implicature is unchecked [U, inference; not tested here].

### Speech acts: Austin, Searle
- Austin 1962: performatives ("I promise", "I name this ship") do rather than describe; locutionary / illocutionary / perlocutionary; felicity conditions [U, from memory].
- Searle 1969/1976: constitutive rules; taxonomy assertives, directives, commissives, expressives, declarations [U for Searle text]. Singh 1998 uses an extended seven-way version: assertives, directives, commissives, permissives, prohibitives, declaratives, expressives; plus "I hereby request…" stylized form [P Singh].
- Key point the ACLs took: a message's *force* (what it does) is separable from its *content* (what it is about) [P Finin 1994 §3].

### KQML (Finin, Fritzson, McKay, McEntire, CIKM 1994)
- From the DARPA Knowledge Sharing Effort; "both a message format and a message-handling protocol"; performatives "define the permissible 'speech acts'" [P].
- Layering: content in any language, wrapped; "All KQML implementations ignore the content portion of the message except to the extent that they need to recognize where it begins and ends" [P]. Optional `:language`, `:ontology` let middleware route without understanding content [P].
- Example: `(ask-one :content (PRICE IBM ?price) :receiver stock-server :language LPROLOG :ontology NYSE-TICKS)` [P].
- Performative categories (Fig. 8): query (evaluate, ask-if, ask-in, ask-one, ask-all), multi-response (stream-in, stream-all), response (reply, sorry), informational (tell, achieve, cancel, untell, unachieve), generator (standby, ready, next, rest, discard), capability (advertise, subscribe, monitor, import, export), networking (register, forward, broadcast, route) [P].
- Facilitators: broker, recruit, recommend, subscribe; `advertise` "justifies the subscriber's sending the monitor message" [P]. Ancestor of Agent Cards / MCP capability listing [U, own mapping].
- Admits "This is not really a shared semantics, but a shared ontology" [P]. Committee-defined across projects [P].

### FIPA-ACL
- SC00061G ACL Message Structure, Standard 2002-12-06; "The only element that is mandatory in all ACL messages is the performative", most messages also carry sender, receiver, content [S snippet of fipa.org].
- SC00037J Communicative Act Library, Standard 2002-12 [S]. Acts defined with feasibility preconditions (FP) and rational effects (RE) in SL modal logic (belief, uncertainty, intention); `inform` FP ≈ sender believes φ and does not believe receiver already knows; RE = receiver believes φ; RE not guaranteed [U, from memory]. Singh confirms the Arcol-style `inform` conditions: informer believes it, informed doesn't already, informer intends informed to believe [P Singh].
- Based on France Télécom's Arcol, "adopting the Arcol model and semantics, although it softens its performance conditions"; newer versions add interaction protocols, "a more promising line of thought" [P Singh sidebar].
- Interaction protocols (SC00026H Request: request → agree/refuse → inform-done/inform-result/failure; Contract Net) [U, fetch blocked]. Runtime: JADE [U].

### Why ACLs faded: Singh 1998 and after
- Mental agency: semantics in terms of beliefs/intentions "is impossible to make … work for agents that must be autonomous and heterogeneous … supposes … agents can read each other's minds" [P].
- Compliance: "If you cannot determine compliance, the standard is useless"; mentalistic semantics makes compliance depend on "how the design is documented" [P]. Fig. 2: you cannot tell whether an agent sincerely meant inform vs. request vs. commit [P].
- Over-constraint: Arcol's inform forbids telling Bob something he already believes, e.g. "Okay, so the price is $5" to close a negotiation [P]. KQML "designed for interoperation (although it failed)" [P].
- Remedy: social agency. Roles carry public commitments; compliance = obeying society conventions; analogy to object interface (behavior) vs state [P].
- Other causes often cited: heavy ontology prerequisite, no killer app, Web services/SOAP/REST won the plumbing [U, not sourced this run].

### What A2A and MCP borrowed / ignored
- **Borrowed, envelope:** IDs and threading (`messageId`, `contextId` "logically groups multiple related Task and Message objects", `referenceTaskIds`) [P A2A] ≈ KQML `:reply-with/:in-reply-to`, FIPA `conversation-id` [U field names for ACLs]. MCP: request IDs, MUST NOT reuse, responses MUST carry same ID [P].
- **Borrowed, discovery:** Agent Card with skills (id, name, description, tags, examples, I/O modes) [P] ≈ KQML `advertise` [P for KQML side].
- **Borrowed, protocol state:** A2A task states with terminal vs interrupted distinction; `REJECTED` = "agent has decided to not perform the task" [P] ≈ FIPA `refuse` [U]. Messages to terminal tasks fail with UnsupportedOperationError [P].
- **Borrowed, small closed vocabulary (MCP):** request/response/notification; notifications "MUST NOT" get a response [P] = typed act with typed reply expectation.
- **Ignored:** performative field on agent messages (A2A) [P: absent in Message table]; formal semantics of acts; shared ontology/content language (parts are text/file/data, LLM interprets) [P parts; U for "LLM interprets" as design intent].
- **Implicit Singh alignment:** opacity, untrusted annotations, user consent as the governing social rule [P MCP overview; P A2A].
- A2A's own split: MCP = agent→tools/resources; A2A = agents as "peers" delegating [P A2A Appendix B].

## Top lessons for AI-era work

1. **Name the act in a fixed slot.** Start each agent-to-agent message with `ACT: inform|request|propose|refuse|query` + `REPLY: none|ack|result`. Content follows. (KQML/FIPA separation [P].)
2. **Closed act vocabulary, ≤8 verbs.** Subagent prompts: pick from a list, no synonyms (matches the closed modal set in `../2026-10-03-legal-drafting/`).
3. **Every request has an enumerated outcome set.** Require subagents to end in one of `completed | failed | rejected | input-required`, mirroring A2A TaskState [P]. No silent partial success.
4. **Make refusal a first-class reply.** `REJECTED` / `refuse` lets an agent decline instead of fabricating [P A2A]. Put "you may answer REJECTED: <reason>" in prompts.
5. **Judge compliance by observable output, not claimed intent.** Singh [P]: verify the artifact/test, never trust "I checked it". Same for MCP tool descriptions: untrusted [P].
6. **Kill implicature in prompts.** If a constraint matters, state it plus why; if it doesn't, delete it, since mentioning it signals relevance (Relation maxim [S]). Avoid "maybe consider…" hedges an LLM reads as directives.
7. **Quantity both ways.** Handoffs: enough to act without re-asking, nothing extra (Grice Quantity [S]). Use a fixed template (SBAR/I-PASS, see `../2026-10-03-proven-legacy-standards/`).
8. **Thread IDs on every handoff.** Carry task/context IDs + reference prior task IDs (A2A `referenceTaskIds` [P]) so a lead can reconcile parallel subagents.
9. **Advertise capabilities as data.** Skill cards with examples (A2A AgentSkill [P]) beat prose "this agent can…" for routing.
10. **Readback for high-stakes requests.** Receiver restates act + target before acting (FIPA `agree` ≈ ICAO readback; [U mapping]).
11. **Don't rebuild FIPA.** No ontologies or modal-logic semantics; LLMs handle content; spend structure on the envelope and outcome states only (lesson of ACL fade [P Singh; U for wider causes]).

Related: `../2026-10-03-classic-multi-agent/` (Contract Net, blackboard; deferred ACLs to this note).

## Unverified / caveats

- Grice wording comes from Cohen's UW lecture handout, not the 1975 chapter (Syntax and Semantics 3, Cole & Morgan eds.) [S]. Get primary chapter or *Studies in the Way of Words* (1989).
- Austin 1962 (*How to Do Things with Words*) and Searle 1969 (*Speech Acts*) content is from memory [U]. Searle taxonomy is 1976 "A classification of illocutionary acts" (Language in Society) [U].
- All FIPA specifics except what Singh restates: blocked (fipa.org 403, mirrors dead). Count of 22 acts, FP/RE formulas, Request IP sequence, `conversation-id` / `reply-with` / `in-reply-to` names [U]. Mandatory-performative + dates [S search snippet].
- KQML `:reply-with` / `:in-reply-to` parameters: not seen in the grep of the 1994 paper [U].
- Reasons ACLs faded beyond Singh (Web services, ontology cost, no killer app) [U].
- Mappings A2A state ↔ FIPA acts, Agent Card ↔ advertise: my analogy, not claimed by either spec [U]. A2A spec does not cite KQML/FIPA (grep: no hits) [P].
- MCP: tools page, lifecycle page, method names not read this run [U].
- Lesson 6 (LLMs draw relevance implicatures from mentioned constraints): plausible, untested here [U].
