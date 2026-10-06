# Widely used patterns not yet covered (2026-10-04)

Status: review
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: grok-4.7, via /research skill (SKILL.md sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878)
Contract: v0.1
Type: literature

## Question

The question is the P3 task text, copied verbatim in [PROTOCOL.md](PROTOCOL.md): for each of nine patterns suggested from memory, where it came from, what the primary source says, and what that means for agent work. Event sourcing, blameless postmortems, and the rule of three were to be reused from `2026-10-04-mistake-log`.

## Verdict

**Amendment 2026-10-04.** Boyd's *Essence of Winning and Losing* and *Release It!* second edition are now read. The two "not obtained" sentences below are superseded; see Amendments. The table's split still holds. Which lines to add to the config: [CONFIG.md](CONFIG.md).

**The memory list is nine real patterns, and three of its citations cover a different mechanism than the line they sit on.** Confidence is high for the sentences quoted below (each is in a saved file). It is lower for two gaps: *Release It!* was not obtained, so the circuit breaker is cited from Nygard's 2016 slides and from Fowler's 2014 account of the book; Boyd's 1995 sketch was blocked, so the OODA claim rests on the February 2005 edition of the 1987 briefing.

| Pattern as suggested [U] | Document that states it [P] | What that document says |
|---|---|---|
| Supervision trees and "let it crash" (Armstrong 2003). A supervisor restarts a failed worker. | Armstrong's 2003 thesis, pp. 106–107 and 118; OTP design principles, docs v29.1.1 | The worker does the job. If the programmer does not know how to correct an error, the process crashes and the supervisor restarts it or tries a simpler task. OTP still defines a supervisor as a process that can restart a worker. |
| Idempotency, retries with backoff, and sagas (Garcia-Molina & Salem 1987) | Three documents. Sagas: Garcia-Molina & Salem, SIGMOD '87. Idempotency: RFC 2068 §9.1.2 (January 1997). Backoff: Metcalfe & Boggs, Xerox CSL-75-7 (November 1975), §4.4 | A saga is a long-lived transaction split into steps, with a compensating transaction for each step that ran if the saga does not finish. An idempotent HTTP method has the same side effects for N identical requests as for one. Binary exponential backoff doubles the mean wait after each collision. The sagas paper's text contains none of the words for the other two. |
| Event sourcing and append-only logs | Fowler, "Event Sourcing", 12 December 2005 (reused) | Every change to application state is stored as an event, in order. State can be rebuilt by replaying the log. Serializing those events is one way to get an audit log; Fowler says ordinary logging can do that too. The page is marked as a draft. |
| Design by contract (Meyer). Preconditions, postconditions, invariants | Meyer, *Computer*, October 1992 | The precondition is what the caller must satisfy; the postcondition is what the routine ensures; a class invariant holds for every exported routine. Meyer credits Floyd, Hoare, and Dijkstra for assertions, and says the class-invariant form in object-oriented software is Eiffel's. |
| Blameless postmortems (Google SRE), a template for the mistake log | SRE chapter "Postmortem Culture: Learning from Failure" (reused) | A blameless write-up looks for contributing causes and assumes people acted on the information they had. The fix is to the system. An unreviewed postmortem "might as well never have existed." The chapter traces that stance to healthcare and avionics. |
| OODA loop (Boyd): observe, orient, decide, act | Boyd, *Organic Design for Command and Control*, February 2005 edition of the May 1987 briefing | The observation-orientation-decision-action process is the command-and-control loop. Orientation, built from heritage, culture, and previous experience, is "the most important part" and shapes observation, decision, and action. |
| Rule of three (Roberts, via Fowler): wait for the third repeat before abstracting | Fowler, *Refactoring* (1999), ch. 2 (reused; epub read again) | Don Roberts's guideline: do it, wince at the second copy, refactor on the third. It is about duplicated code. |
| Backpressure and circuit breakers (Nygard, *Release It!*). A downstream service slows or stops callers before it is overloaded | Nygard, GOTO Chicago 2016 slides; Fowler, 6 March 2014, on the book; Reactive Streams homepage, 2026-10-04 | Nygard's circuit breaker is the caller: after too many failures it stops making the call, then tries once after a cooling-off period. He treats a tight retry loop as harmful. Handshaking is a separate name in the same deck (put limits in the protocol). Reactive Streams defines back pressure as the receiver bounding how much data it will accept so it is not forced to buffer without limit. |
| Crash-only software (Candea & Fox, HotOS 2003) | Candea & Fox, HotOS IX, May 2003, p. 67 | The only stop is a crash, and the only start is recovery: stop=crash and start=recover. Components get one idempotent power-off switch and one idempotent power-on switch. |

What would change this: a reading of *Release It!* itself, Boyd's 1995 "Essence of Winning and Losing" sketch, or the July 1976 CACM printing of the Ethernet paper. None of those three was in hand.

Agent consequences are inference and sit under "Lessons (inference)". They are not part of the confidence claim above.

## Method

Literature run, one batch for all nine, as the task allowed. The plan is [PROTOCOL.md](PROTOCOL.md). Every fetch and search is in [fetch-log.md](fetch-log.md).

**As run.** Armstrong's thesis, the OTP design-principles page, the sagas scan, the HotOS proceedings, and Meyer's 1992 article were fetched from the expected URLs. Boyd's 1995 brief was blocked; the 2005 edition of *Organic Design* was saved from the Wayback copy of the Boyd archive. RFC 2068 and the 1975 Ethernet report were fetched after search, because the sagas paper does not define those two ideas. Nygard's 2016 slide deck and Fowler's circuit-breaker page were fetched after search. The Reactive Streams homepage was fetched after search for the owner of "backpressure". The ACM landing page for the sagas DOI was saved from Wayback after a 403, and used for the venue. Fowler's event-sourcing page and the SRE chapter were copied from `2026-10-04-mistake-log/sources/` (same sha256, not re-fetched). The rule-of-three paragraph was read from the local *Refactoring* epub.

**Selection.** Kept the author's own statement, or the spec that defines the term, for each mechanism. Dropped Kleppmann and Newman without opening them: the origin documents were already in hand, and a textbook digest is a different task. Dropped Meyer's *Object-Oriented Software Construction* for the same reason; the 1992 article is his short statement and was fetched from his publication list. Dropped an unofficial full-text URL for *Release It!* without downloading it. Dropped implementations (no Hystrix, no Akka).

Text of the PDFs was taken with `pdftotext -layout`. The sagas file and Meyer's article are scans; quoted sentences were checked against that extract. Armstrong's extract mangles some ligatures ("often" can appear as "oden"); the sentences quoted here did not.

## Evidence

### Supervision and let it crash

Armstrong, thesis p. 106, §4.3.2 [P]: one process, the worker, does the job; another, the supervisor, observes it and corrects errors. "There is a clean separation of issues. The processes that are supposed to do things (the workers) do not have to worry about error handling."

p. 107, §4.4 [P]: "The philosophy is let some other process fix the error... The answer is let it crash." He distinguishes an exception the programmer has already decided how to handle (opening a missing file can be that) from an error, which is "when the programmer doesn't know what to do." In the `asm(jump)` example the defensive clause has nothing sensible to put in it, so the process exits. The defensive clause "detracts from the pure case."

p. 118, §5.2 [P]: if the worker "fails with a non-normal exit then the supervisor will assume that the task has failed and will initiate some error recovery procedure. The error recovery procedure might be to restart the worker or failing this try to do something simpler." Supervisors and workers form trees.

OTP design principles, documentation v29.1.1, section "Supervision Trees" [P]: workers perform the work; "Supervisors are processes that monitor workers. A supervisor can restart a worker if something goes wrong." The tree is "a hierarchical arrangement of code into supervisors and workers, which makes it possible to design and program fault-tolerant software."

### Sagas, idempotency, and backoff

Garcia-Molina and Salem, abstract of the scanned paper [P]: a long-lived transaction is a saga when it "can be written as a sequence of transactions that can be interleaved with other transactions." The system guarantees that "either all the transactions in a saga are successfully completed or compensating transactions are run to amend a partial execution." The ACM landing page titles the paper "Sagas | Proceedings of the 1987 ACM SIGMOD international conference on Management of data", DOI 10.1145/38713.38742, 1 December 1987, authors at Princeton [P]. A search of the scan's text extract found no idempotency, backoff, or retry.

RFC 2068, January 1997, §9.1.2 [P]: methods may have "the property of 'idempotence' in that (aside from error or expiration issues) the side-effects of N > 0 identical requests is the same as for a single request." GET, HEAD, PUT, and DELETE share it.

Metcalfe and Boggs, CSL-75-7, November 1975, §4.4, report pp. 20–21 [P]: the sender starts with a mean retransmission interval of one slot. "Each time a transmission attempt ends in collision, the controller delays for an interval of random length with a mean twice that of the previous interval... This heuristic approximates an algorithm we have called Binary Exponential Backoff." As collisions increase, "retransmission traffic backs off to sustain channel efficiency." The report cites the algorithm to a 1974–75 talk, "paper in preparation" [P, their reference Metcalfe5]. The July 1976 CACM article was not fetched.

### Event sourcing

Fowler, 12 December 2005 [P]: "Capture all changes to an application state as a sequence of events." Every change is an event object stored "in the sequence they were applied for the same lifetime as the application state." From the log he lists complete rebuild (discard state and re-run the events), temporal query, and event replay. "One obvious form of return is that it's easy to serialize the events to make an Audit Log." He adds that a support person can walk the trail, and that "you could also do this with more regular logging mechanisms." The page says the material "is very much in draft form."

The mistake-log run already used this for the transcript-as-log design. This run does not change that.

### Design by contract

Meyer, *Computer*, October 1992, p. 42 [P]: preconditions and postconditions "apply to individual routines." "The precondition expresses requirements that any call must satisfy if it is to be correct; the postcondition expresses properties that are ensured in return by the execution of the call." The `put_child` contract is a table of client obligations and supplier obligations.

p. 44 [P]: "A class invariant is a property that applies to all instances of the class, transcending particular routines." Every creation procedure must yield an object that satisfies it, and every exported routine must leave it true if it was true on entry. "In effect, then, the invariant is added to the precondition and postcondition of every exported routine."

The same article's "Further sources" note [P]: the inspiration is program proving "pioneered by Floyd, Hoare, and Dijkstra." "The notion of class invariant comes directly from Hoare's data invariants." "The use of assertions in an object-oriented language... appear original to Eiffel." "Invariants... in the form of class invariants, appears to be new with Eiffel."

He separates the goal from the monitor [P, p. 42]: "The prime goal of this discussion is to find ways of writing reliable software — systems that work. The question of what happens when they do not work, although practically significant, comes only after achieving that more fundamental goal." Assertions "are monitored at runtime, depending on programmer wishes."

### Blameless postmortems

SRE chapter "Postmortem Culture: Learning from Failure" [P]: "Blameless postmortems are a tenet of SRE culture." A blameless postmortem "must focus on identifying the contributing causes of the incident without indicting any individual or team for bad or inappropriate behavior" and "assumes that everyone involved in an incident had good intentions and did the right thing with the information they had." "You can't 'fix' people, but you can fix systems and processes to better support people making the right choices when designing and maintaining complex systems." "Blameless culture originated in the healthcare and avionics industries where mistakes can be fatal." "An unreviewed postmortem might as well never have existed."

The mistake-log run already used the unreviewed-postmortem sentence and the "fix systems" sentence. This run adds the chapter's own definition of blameless and its healthcare/avionics attribution.

### OODA

Boyd, *Organic Design*, February 2005 edition, slide 26 [P]: "The process of observation-orientation-decision-action represents what takes place during the command and control process — which means that the O-O-D-A loop can be thought of as being the C&C loop." "The second O, orientation — as the repository of our genetic heritage, cultural tradition, and previous experiences — is the most important part of the O-O-D-A loop since it shapes the way we observe, the way we decide, the way we act."

The edition note [P] says this file recreates the last version Boyd presented, from a May 1987 print plus changes Boyd supplied until about 1991, edited by Chet Richards and Chuck Spinney. The 28 June 1995 brief "The Essence of Winning and Losing" was not saved (fetch blocked).

### Rule of three

Fowler, *Refactoring* (1999), ch. 2, "The Rule of Three" [P]: "Here's a guideline Don Roberts gave me: The first time you do something, you just do it. The second time you do something similar, you wince at the duplication, but you do the duplicate thing anyway. The third time you do something similar, you refactor." The epub index points at p. 58.

The mistake-log run already used this as a promotion threshold counted across sessions. That counting rule is an application, recorded there as inference on top of a heuristic.

### Circuit breakers, handshaking, and back pressure

Nygard, 25 May 2016 slides [P]: a retry loop around a remote call makes the user wait and, on the system side, "Ties up caller's resources, reducing overall capacity. If target service is busy, retries increase its load at the worst time." The circuit breaker "Wraps a 'dangerous' call. Counts failures. After too many failures, stop passing calls through. After a 'cooling off' period, try the next call." The states drawn are closed, open, and half-open. "Use Circuit Breakers together with Timeouts." "Circuit Breakers prevent Cascading Failures." Under timeouts he also says "Consider delayed retries." The deck names "Handshaking" next to circuit breakers, timeouts, and decoupling middleware as patterns that contain failure. Under unbounded result sets: "This is a breakdown in handshaking. The client knows how much it can handle, not the server." And: "Put limits in your application-level protocols." The text extract does not contain "backpressure" or "back pressure". The closing slide is signed "©Michael Nygard, 2007-2016".

Fowler, 6 March 2014 [P]: "In his excellent book Release It, Michael Nygard popularized the Circuit Breaker pattern." Fowler's mechanism matches the slides: monitor failures, trip at a threshold, further calls return an error and do not call the supplier, until reset. The book itself was not read.

Reactive Streams homepage, as served 2026-10-04 [P]: a standard "for asynchronous stream processing with non-blocking back pressure", so that "the receiving side is not forced to buffer arbitrary amounts of data." The page does not mention Nygard.

### Crash-only software

Candea and Fox, HotOS IX, May 2003, proceedings p. 67 [P]: "Crash-only programs crash safely and recover quickly. There is only one way to stop such software — by crashing it — and only one way to bring it up — by initiating recovery." "A crash-only system is defined by the equations stop=crash and start=recover." The paper requires "a single idempotent 'power-off switch' and a single idempotent 'power-on switch'" so that components "only need to know how to recover from one type of failure." Recovery code "is exercised every time the system starts up."

The saved PDF is the whole HotOS IX proceedings. This paper begins at p. 67.

## Lessons (inference)

Each item applies a [P] claim above to agent work. None of these was measured in this run.

1. **Put the restart policy in the parent.** Basis: Armstrong pp. 106–107 and 118, and the OTP supervision-tree paragraph. A worker agent that cannot correct an error should exit with the error. The parent decides restart, a simpler task, or stop. A worker that swallows the error has taken the supervisor's job.

2. **Split side effects into three cases.** Basis: the sagas abstract, RFC 2068 §9.1.2, and Metcalfe & Boggs §4.4. If repeating the call leaves the same result as once, it may be retried. If collisions or overload are why it failed, the wait should grow (Nygard's slides also say a tight retry loop adds load, and they allow "delayed retries"). If the step already committed and the rest of the job will not finish, the response is a compensating action for that step, which is the saga, and a retry of the whole job is a different operation.

3. **The log is the state you can rebuild.** Basis: Fowler 2005, complete rebuild and the audit-log paragraph. This repeats the mistake-log lesson for a wider use: an agent audit trail is the event sequence, and a summary is a view rebuilt from it. Fowler's draft notice means the page is his statement, not a finished spec.

4. **A subagent brief can carry a contract.** Basis: Meyer, October 1992, the client/supplier table. The brief states what the caller must provide (precondition) and what "done" guarantees (postcondition). An invariant is a condition every step of that agent must leave true, for example "the tree still builds." Meyer treats writing those conditions as the point, and runtime checking as optional. Calling this a cheaper stand-in for a proof is this run's inference; the article presents it as a way to write reliable software, and it points at Hoare for the underlying assertions.

5. **A mistake-log entry names the missing information and the system change.** Basis: the SRE chapter's definition of blameless, plus the sentence that an unreviewed postmortem might as well not exist (already used in the mistake-log run). The template is: what was known at the time, what the system allowed, what will be changed in a rule, hook, or tool. A note that only says the agent was wrong does not match the chapter.

6. **Orientation is the step the loop is about.** Basis: Boyd, slide 26. Comparing an agent to a four-box "observe, orient, decide, act" checklist drops the sentence in which orientation shapes the other three. For an agent, orientation is the rules, the repo, and the prior transcript, applied to the new observation before the next action. A loop that acts on the latest message alone has skipped the part Boyd marks as most important.

7. **The third copy is a refactor trigger, and it is a guideline.** Basis: Fowler ch. 2. The mistake-log run's "three sessions, then a script or a rule" is an extension of Roberts's line about duplicated code. This run agrees with that run: the number is a heuristic he attributes to Roberts, not a measured threshold.

8. **Bound the sender and stop calling a failing dependency; those are different knobs.** Basis: Nygard's circuit-breaker slides, his handshaking lines, and the Reactive Streams sentence. When a tool or API is failing, the agent stops calling it (circuit breaker) instead of retrying in a loop. When the limit is how much work the receiver can take — review queue, context, a downstream process — the receiver says how much it will accept (back pressure / handshaking). The task's picture of a downstream service slowing its callers before overload matches the second, and the Reactive Streams wording matches the receiver. It does not match the circuit breaker, which is the caller's refusal after failures.

9. **Recovery is the normal start.** Basis: Candea & Fox, p. 67, stop=crash and start=recover, and recovery exercised on every start. A separate "repair the crashed session" path is the extra mechanism the paper argues against, once start-up already rebuilds from the log. Joining that to Fowler's rebuild-from-events is this item's inference, not a claim either paper makes about agents.

## Unverified / caveats

- The "use" lines in the task (orchestrating agents, side effects, mistake-log storage, and the rest) were memory [U] on 2026-10-04. The Lessons section is the check. It is inference.
- *Release It!* was not read. An unofficial full-text URL turned up in search and was not fetched. Nygard's 2016 slides and Fowler's attribution are what this run has. The slides may omit distinctions the book draws.
- Boyd's 1995 sketch was not obtained (host returned HTML; Wayback did too). The 2005 edition is an editors' reconstruction of the 1987 briefing, which the edition note states. Claims about the later diagram are [U] and unused.
- The Ethernet document read is Xerox CSL-75-7 (November 1975), not the July 1976 CACM paper. The report itself says the backoff heuristic approximates an algorithm in a talk whose paper was in preparation.
- Idempotence as a mathematical term is older than RFC 2068. This run cites the HTTP definition the task's "safe to retry" use depends on, and does not cite a pre-HTTP primary.
- The sagas PDF is a scan. The abstract sentences quoted were readable in the extract; smaller type in the body was not used. The SIGMOD venue is from the ACM landing page (Wayback), not from a masthead on the scan. Proceedings page numbers were not taken from that HTML.
- Meyer's 1992 scan has broken spacing. The quoted definitions were checked in the extract. The second edition of *Object-Oriented Software Construction* was not opened.
- Armstrong quotes avoid the ligature-damaged words in the extract. A quote that needed "often" or "different" was not used.
- The Reactive Streams page, as saved, has no version and no date.
- Nygard's handshaking slides are only partly in the text extract (a name in the pattern list, plus the unbounded-result-sets lines). A diagram-only definition would have been missed.
- Search rows in the fetch log were written at 21:23:24; the queries were issued earlier, in the windows stated there. One local-input time (the epub) is placed in a gap because the keystroke time was not captured.
- Setup reads of `research/CONTRACT.md` and `research/TASKS.md` happened before `PROTOCOL.md` was written. No source was fetched before it.

## Reproduce

1. Read `PROTOCOL.md` and this file. Model for this run: grok-4.7, research skill sha256 `5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878`.
2. Sources are in `sources/`. URLs and the failed Boyd 1995 fetch are in `fetch-log.md`. Re-fetch with `bin/fetch-url` only to replace a file; do not add the r-5.org book URL.
3. The rule-of-three sentence is in `programming_books/Refactoring Improving the Design of Existing Code.epub`, member `OEBPS/html/ch02.html`, sha256 `1bbec4f65bbe3b0803c5ae1efea6b24e990afd07d05157115185c4efa633bad0`.
4. Check the quoted sentences against those files.

Same result means the verdict table still holds: Armstrong's let-it-crash is a supervisor restarting a worker that does not know how to handle the error; sagas, HTTP idempotency, and binary exponential backoff are three mechanisms with three documents; Fowler 2005, the SRE chapter, and *Refactoring* ch. 2 match the reuse; Meyer's 1992 article states preconditions, postconditions, and class invariants and credits Hoare for the invariant; Boyd's briefing makes orientation the part that shapes the other three; Nygard's circuit breaker is the caller stopping, and Reactive Streams back pressure is the receiver bounding the sender; Candea and Fox define crash-only as stop=crash and start=recover. Wording can differ (ACM: differences "should not change the main claims").

## Deviations

- **2026-10-04, during the run.** Planned one run for all nine. Done as one run.
- **2026-10-04.** *Release It!* was on the fetch list. No legitimate full text was obtained. Used Nygard's 2016 slides and Fowler's 2014 page. Did not save the unofficial book PDF the search returned.
- **2026-10-04.** "The Essence of Winning and Losing" (1995) failed on direct, browser UA, and Wayback. Used the Organic Design edition instead.
- **2026-10-04.** Idempotency and backoff were on the plan as "fetch the owning primary if the sagas paper does not define them." It does not. Fetched RFC 2068 and CSL-75-7.
- **2026-10-04.** Backpressure was not in the Nygard slides. Fetched the Reactive Streams homepage.
- **2026-10-04.** Did not open the three local books named as optional corroboration (Meyer 2nd ed., Kleppmann, Newman).
- **2026-10-04.** ACM DL returned 403. The venue comes from the Wayback HTML of that DOI.
- **2026-10-04.** `CONTRACT.md` and `TASKS.md` were read before `PROTOCOL.md` existed, in order to find the task and the contract. The protocol timestamp still precedes the first fetch-log row.

## Amendments

### 2026-10-04, same day, after `Status: done`

Who: grok-4.7, this session, after the user supplied two local PDFs. The old text above is left in place. This entry supersedes every sentence that says the 1995/1996 Boyd sketch or *Release It!* was not obtained, including the "What would change this" paragraph and the matching bullets under Unverified / caveats.

**Added sources.** `sources/essence-of-winning-and-losing.pdf` (sha256 `71a8d21cae7a2265901605f4038d2591cc4fb54f4c1f723241b449d208ba9ad4`), September 2012 edition of Boyd's brief. The edition note says the first edition was dated 28 June 1995 and the last appeared in January 1996. *Release It!* second edition (Pragmatic Bookshelf, copyright 2018, 366 pages) was read from the user-supplied file and not copied into the repo; sha256 `02f377af78896cc71d242fe306c526ebe399606010f71fd4b5dcf65256d4269b`. The filename says PDFDrive. pdfinfo names Nygard and the Pragmatic Bookshelf.

**Boyd [P].** Printed p. 1: without OODA loops "we can neither sense, hence observe... nor decide as well as implement actions." Printed p. 3, under the sketch: "orientation shapes observation, shapes decision, shapes action, and in turn is shaped by the feedback and other phenomena coming into our sensing or observing window." "The entire 'loop' (not just orientation) is an ongoing many-sided implicit cross-referencing process of projection, empathy, correlation, and rejection." This agrees with Organic Design slide 26 and adds the feedback arrow and the "not a sequence" claim, which the 1987 text had only in prose.

**Nygard, chapter 5 [P].** Circuit breaker, book pp. 95–98: it "differs from retries, in that circuit breakers exist to prevent operations rather than reexecute them." Closed, open, half-open, as on the 2016 slides. "Don't do it if it hurts... stop calling it!" Let It Crash, pp. 108–110: he attributes the name to Erlang. The goal is to get back to the clean startup state. It needs a crash boundary, fast replacement, a supervisor (who "is not the service consumer"), and automatic reintegration. "Don't crash monoliths." A supervisor that restarts a child in a tight loop "fork-bombs the server"; the supervisor should crash itself if restarts are too dense. Handshaking, pp. 111–112: "letting the server protect itself by throttling its own workload" by rejecting work. "Circuit Breaker is a stopgap you can use when calling services that cannot handshake." Create Back Pressure, pp. 120–122: an unbounded queue sends response time toward infinity (he cites Little's law). A bounded queue can block the producer, which "is a kind of flow control." "Back Pressure creates safety by slowing down consumers." Apply it inside a system boundary.

**What this does to the verdict.** The split stands. The book is where those four patterns are stated separately, which the 2016 slides only partly showed (no "back pressure" in the slide text). Lesson 8 is confirmed, and it gains the book's own pairing: handshaking is the server refusing work, the circuit breaker is what the caller does when the server cannot refuse, and back pressure is the queue slowing the producer. Lesson 1 gains his warning that the supervisor and the caller are different roles, and that a restart loop is itself a failure.

**Config.** Compared with the live dotclaude files the same evening. Marks are in [CONFIG.md](CONFIG.md). Nothing was written into the config.

## Relation to earlier runs

Extends `2026-10-04-mistake-log` on event sourcing, the SRE chapter, and the rule of three. Those three quotes match what that run used. This run does not change that run's verdict (harness capture, review as the bottleneck, rule of three counted across sessions).

New coverage for supervision, sagas, HTTP idempotency, binary exponential backoff, design by contract, Boyd's O-O-D-A briefing, Nygard's circuit breaker, Reactive Streams back pressure, and crash-only software.

The task says the circuit-breaker item continues `2026-10-03-hidden-gems/2026-10-03-queueing-littles-law`. This run does not re-check that run's measurements. Lesson 8 is the connection: a bound set by the receiver, and a caller that stops hitting a failing dependency, are separate from each other.
