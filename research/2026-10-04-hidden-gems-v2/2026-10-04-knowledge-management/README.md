# Old-school knowledge management (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): old-school knowledge management — Zettelkasten, Bush's memex (1945), Engelbart's 1962 report, and IBM's knowledge-transfer practices — for agent memory and the Obsidian vault (`save-session` writes to `~/gitClones/codex/`). Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**Two practices have a primary trail across decades. Neither one adds a new `adopt` row. Adopt rows: 0.** Confidence: **medium**.

What stayed. The unit of work is a link made while the note is written. Bush (1945) calls tying two items together the essential feature of the memex, and a named trail does not fade [P: `as-we-may-think.txt` lines 91, 95]. Luhmann (imprint Opladen 1981, after 26 years of the box) records references and back-references at once, and a note that is not on the network is lost [P: `luhmann1981.txt` lines 43, 62, 130–131, 172–174]. The Bielefeld folder (PDF created 2016) still lists that cross-reference principle as one of four features of the same box [P: `Luhmann-Projekfolder.txt` lines 43–54]. The second practice: an artifact is not the system. Engelbart (1962) defines artifacts, language, methodology, and training, and a change matters only relative to its use in a process [P: `augment-3906.txt` lines 205–216, 295]. Gongla and Rizzuto (IBM Global Services, 2001, on a program started in 1995) say people, process, and technology work together at every stage [P: `gongla.txt` lines 64–66, 984–985].

What this config should do with that. Lessons 6–7 of the 2026-10-03 run (measure reuse; put retrieval in the workflow) are already the feedback loop: `/retro`, the SessionStart notice, and the append-only ledger. That decision is carried. The vault practices (old lessons 1–5) stay under the table for the separate review. IBM's knowledge networks are a practice for a large services firm.

Why medium: the linking claim and the method-with-tool claim each rest on saved primaries decades apart. The German file is an OCR scan, the English file is Kuehn's translation, and the IBM account is one five-year program plus a seven-firm study in the same journal issue. Applying any of this to Claude Code is inference. Assumption: a single-user setup, which is what the files show (one session-log path, one ledger, `/retro` user-invoked). What would change the verdict: the deferred vault review deciding that `save-session` must write links (those lessons would then be `adopt` rows on that skill), or a check that found the SessionStart hook unwired (it is wired).

## Method

PROTOCOL.md written 2026-10-04T22:20:09+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied Bush, the Engelbart HTML, and the Kuehn translation from the 2026-10-03 run and logged sha256. Fetched Gongla and Rizzuto from bitsavers, Lesser and Storck from providersedge, the Bielefeld folder from uni-bielefeld.de (sha256 matches the old PDF), and an OCR scan of the 1981 German essay from ckrybus.com. `bin/totext` on each.

**Selection.** Kept Bush 1945, Engelbart 1962, Luhmann's essay in German and English, the Bielefeld folder, and the two *IBM Systems Journal* 40(4) papers. Dropped the old run's GAO-02-195, Wenger-Trayner introduction, and Storey & Barnett abstract: they were on disk, and they are not the sources the question names. The Springer chapter page was not fetched; the imprint is on the scan.

Config check, read-only, hashed in the fetch log: `skills/save-session/SKILL.md`, `skills/retro/SKILL.md`, `hooks/feedback-surface.sh`, `~/gitClones/dotclaude/feedback/LEDGER.md`, `~/.claude/CLAUDE.md`, and `jq` keys plus hook command basenames of `~/.claude/settings.json`. The vault was not opened.

## Evidence

**Luhmann, the essay.** The scan's imprint reads H. Baier et al. (eds.), *Öffentliche Meinung und sozialer Wandel*, © Westdeutscher Verlag, Opladen 1981 [P: `luhmann1981.txt` lines 42–43]. The title on the scan is "Kommunikation mit Zettelkasten. Ein Erfahrungsbericht" [P: lines 3–4]. He reports 26 years with the box ("nach nunmehr 26 Jahren") [P: line 62]. The English says "more than twenty-six years" [P: `communicating-with-slip-boxes.txt` line 17]. Against a topic outline that would bind the order for decades, he uses a fixed place: every slip gets a number, and the number is never changed [P: lines 92–98]. Branching is internal (57/12, 57/12a, 57/12a1) [P: lines 105–113]. References solve multiple storage; back-references are written at the same time ("sogleich") [P: lines 119–131]. A keyword register is required because memory of the numbers fails [P: lines 133–140]. A note receives its quality from the network of references and back-references; a note off that network is lost in the box [P: lines 171–174]. Some notes seep away (*versickert*) [P: line 159]. The box needs years to reach critical mass; until then it is a container [P: lines 188–189]. Queries that set heterogeneous things in relation are the fruitful ones; a bare keyword such as "Picasso" isolates the new note [P: lines 201–208]. The Kuehn page says the same in English, including "twenty-six years," "right away," and "will get lost" [P: `communicating-with-slip-boxes.txt` lines 17, 31, 37, 57]. That page does not print the 1981 imprint.

**The archive, still describing that box.** The Bielefeld folder says the box's 90,000 slips sit in two collections and names four features: a non-hierarchical dynamic order, a numbering system, cross-references through the collections, and a keyword register of several thousand terms as the entry point. The worked example on the folder is one of over 4,000 register entries [P: `Luhmann-Projekfolder.txt` lines 21, 43–54]. The PDF's CreationDate is 7 December 2016 [P: `pdfinfo` in the fetch log]. This is the institution that keeps the box, restating the same technique. It is not a second person's independent trial.

**Bush, July 1945.** The saved Atlantic page names Vannevar Bush and carries `sailthru.date` 1945-07-01 [P: meta tags in `as-we-may-think.html`; extract `as-we-may-think.txt`]. Publication has run past the ability to use the record [P: line 26]. "Our ineptitude in getting at the record is largely caused by the artificiality of systems of indexing." An indexed item "can be in only one place, unless duplicates are used." The mind "operates by association" [P: lines 80–81]. The memex is "an enlarged intimate supplement to his memory," the desk he works at [P: lines 83–84]. "The process of tying two items together is the important thing" [P: line 91]. A trail is named, reviewed in order, and does not fade; it can be photographed and passed to a friend "to be linked into the more general trail" [P: lines 93–95]. Bush's object is that named path. Luhmann's object is a numbered slip, pointers in both directions, and a keyword register.

**Engelbart, October 1962.** SRI Summary Report AFOSR-3223, "Augmenting Human Intellect: A Conceptual Framework" [P: `augment-3906.txt` lines 75–79]. Four classes of augmentation means: artifacts, language, methodology, training [P: lines 205–216]. The system is "a trained human being together with his artifacts, language, and methodology" [P: line 219]. "Any potential change in language, artifact, or methodology has importance only relative to its use within a process" [P: line 295]. The research strategy's quickest gains are "(1) giving the human the minute-by-minute services of a digital computer" and "(2) developing the new methods of thinking and working that allow the human to capitalize upon the computer's help" [P: line 136]. A flexible working record lets you "accommodate more complexity in the trails of thought" [P: line 270]. That phrase is about composing and rearranging a draft. It is not Bush's shareable trail.

**IBM, 1995–2001.** Gongla and Rizzuto, both of IBM Global Services, write that in 1995 IBM Global Services started a knowledge-management program that depended on communities of practice [P: `gongla.txt` lines 10–23, 64–66, 1134–1156]. They call them knowledge networks: global, responsible for a domain, handling explicit intellectual capital (methods, processes, tools, reported experiences) and providing occasions to share tacit knowledge, with a small set of common roles, on Lotus Notes ICM AssetWeb [P: lines 96–115]. By the end of 2000 there were over 60 communities, over 76,000 professionals with access to AssetWeb, and about 20,000 who participated [P: lines 96–105]. Evolution stages: potential, building, engaged, active, adaptive. At the engaged stage a community tracks statistics on most-used intellectual capital [P: lines 152–157, 923–927]. "At any level in the evolution model, basic people, process, and technology factors work together" [P: lines 984–985]. Communities do not have to reach the later stages to contribute value [P: lines 975–976].

Lesser (IBM Institute for Knowledge Management) and Storck (Boston University) report a study of seven organizations, conducted through the IBM Institute, not a census of IBM's own networks [P: `CoP_and_Organizational_Performance.txt` lines 29–36, 647, 667–680]. Four outcomes they name: decreasing the learning curve of new employees, responding more rapidly to customer needs, reducing rework and preventing reinvention, and spawning new ideas [P: lines 362–368]. Shared repositories were "actively managed by the community," and taxonomies were part of that [P: lines 350–357, 379–394]. Tacit tips moved in stories, courses, and mentoring "that were not located in any community archive" [P: lines 410–422]. The four outcomes the 2026-10-03 run recalled and marked unread are these four sentences.

Gongla's note 7 points to Azzarello, Haack, Schoeps, and Smith, *SIM Network* (December 1996), for the start of intellectual-capital management, and note 12 points to Huang, *IBM Systems Journal* 37(4), 1998, for ICM AssetWeb. Neither paper was fetched. The 1995 date and the AssetWeb name used above are in Gongla's own text.

## Lessons (inference)

Each one applies a [P] claim above to this setup. None of these is something Bush, Luhmann, Engelbart, or IBM wrote about agents.

1. A session note or a rule that nothing points to, and that nothing later reads, has the fate Luhmann gives an unconnected slip and Bush gives a record nobody can get at. The config's existing answer is the feedback loop, which counts recurrences and then drops or records a decision. It does not count retrievals of vault notes.
2. A new store without a method and a moment when the method runs is the half-system Engelbart and Gongla both refuse. `save-session` is the method for the session log. `/retro` plus the SessionStart hook is the method for the loop.
3. IBM's transfer path is other practitioners in a shared domain, with an actively managed repository beside the conversation. A single-user config has no such community. The explicit residue it can keep is the session log and the ledger.

## Fit with the user's config

`INTEGRATION.md` already adopted knowledge-management lessons 6–7 as the feedback loop and left lessons 1–5 for a separate vault review. Those decisions are carried. Decision cells are empty for the user.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Count whether a stored lesson is used, and keep the list short enough that someone reads it. | The record outruns use [P: Bush line 26]. Engaged-stage communities publish most-used intellectual capital [P: Gongla lines 923–927]. An unlinked note is lost; some notes seep away [P: Luhmann lines 159, 172–174]. | `retro/SKILL.md:9` "A feedback loop only works if someone reads it." `:21` append one ledger row, "Never edit or delete existing rows." `:27` "A short list that gets read beats a long one that doesn't." `LEDGER.md:3` "Append-only. One row per decision taken in `/retro`." The table has a header and no decision rows. | skip — already adopted, INTEGRATION lessons 6–7. Not re-opened. | 0 | |
| 2 | Surface the record at the start of work, and ship the store with a method. | The memex is the desk he works at [P: Bush lines 83–84]. Minute-by-minute services plus the methods that use them [P: Engelbart lines 136, 295]. People, process, and technology together [P: Gongla lines 984–985]. | `feedback-surface.sh:2` "SessionStart(startup)"; `:27` prints open candidates and names `/retro`. `settings.json` SessionStart matcher `startup` runs `feedback-surface.sh` (`jq`, command basename only). `save-session/SKILL.md:6` writes `~/gitClones/codex/Claude/Sessions/YYYY-MM-DD.md`; `:15` append, never overwrite. `retro/SKILL.md:4` `disable-model-invocation: true`. | skip — the hook and the two skills are the adopted loop plus the session-log method. | 0 | |

Vault practices left for the separate review named in `INTEGRATION.md` (old lessons 1–5): link at write time, stable numbers rather than topic folders, one idea per note, a keyword register, and ordered trails. `save-session` does not mention links or ids (`rg -n -i '\[\[|wikilink|back-?link|stable|zettel|orphan|atomic|trail' ~/gitClones/dotclaude/config/skills/save-session/SKILL.md` — no hits). This run did not open the vault. IBM knowledge networks, common roles, and tacit exchange among practitioners apply to a large services firm, not to a line in this config. `~/.claude/CLAUDE.md` and `config/rules/*.md` have none of these words (`rg -n -i 'zettel|memex|obsidian|wikilink|slip box|knowledge management|retro|ledger' ~/gitClones/dotclaude/config/rules ~/.claude/CLAUDE.md` — no hits). `autoMemoryEnabled` is false (`jq`); `sandbox` is absent.

## Unverified / caveats

- [S] The ckrybus PDF is an OCR scan (Paper Capture, 2012), not the publisher's file. Umlauts are broken. The imprint line, the page numbers 224–227, *Stellordnung*, the 57/12 example, *sogleich*, *versickert*, and the critical-mass sentence are readable. Springer was not fetched, so the DOI and the plural title "Zettelkästen" used on that site are not [P] here. The scan's own title line is singular, "Zettelkasten."
- [S] Kuehn's English page does not state 1981, the German title, or the editors. It is [P] for the English words and [S] for fidelity wherever the OCR is garbled. The claims cited above were checked against both.
- [U] That the copied Atlantic HTML and the Engelbart HTML still match the live URLs. Neither was re-fetched. The Atlantic canonical URL is inside the saved file. The Engelbart file has no canonical tag; the URL is the 2026-10-03 INDEX entry, and the report number and date are on the page.
- [U] The providersedge PDF of Lesser and Storck is a third-party host. The pages, copyright line, and author notes are in the file. The IEEE original was not fetched.
- [U] Azzarello et al. 1996 and Huang 1998, cited by Gongla for the start of the program and for AssetWeb. Not fetched. The sentences used above are Gongla's.
- The Bielefeld folder does not date itself in the text. The 2016 date is the PDF CreationDate. It does not give the 24,000/66,000 split the old run marked [S]; this run does not repeat that split.
- The ledger mechanism is in place and has no decision rows yet, so this run did not watch a reuse count happen. That does not reopen the adopted loop.
- `autoMemoryEnabled: false` is a product switch. None of the primaries speak to it.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the three HTML files named in `fetch-log.md` from `research/2026-10-03-hidden-gems/2026-10-03-knowledge-management/sources/`, or fetch the URLs in `sources/INDEX.md` with `bin/fetch-url -o <run>/sources`. Fetch the four PDFs from the INDEX URLs the same way. A 403 from the sandbox is what the first attempt saw; the retry with network saved them.
3. `bin/totext` on the HTML and the PDFs. Confirm: Bush lines 26, 80–81, 83–84, 91, 95; Engelbart lines 75–79, 136, 205–216, 295; Luhmann German lines 42–43, 62, 92–98, 130–131, 159, 172–174, 188–189; Gongla lines 64–66, 96–115, 923–927, 984–985; Lesser lines 362–368, 350–351, 410–422; Bielefeld lines 43–54.
4. Re-read `~/gitClones/dotclaude/config/skills/retro/SKILL.md`, `save-session/SKILL.md`, `config/hooks/feedback-surface.sh`, and `jq` hook basenames of `~/.claude/settings.json`. Same result means: (a) linking-while-writing and "the artifact is not the system" are the two practices with primary evidence across decades; (b) lessons 6–7 are already the feedback loop and stay skip; (c) zero new `adopt` rows, with vault lessons 1–5 left under the table. Wording can differ.

## Deviations

- Planned to copy every old source that had a URL. Done for Bush, Engelbart, and the Kuehn page. GAO-02-195, the Wenger-Trayner introduction, and the Storey & Barnett abstract were left in the old folder. They do not carry a claim about the four named sources.
- Planned a fetch of Bush and Engelbart only if the copies were missing. Both were on disk, so they were copied, not re-fetched.
- The Bielefeld PDF was fetched from the university URL found by WebSearch. The sha256 matches the 2026-10-03 file.
- First `fetch-url` of the three PDFs at 2026-10-04T22:21:10+03:00 returned 403 inside the sandbox. The retry with network, started 2026-10-04T22:21:41+03:00, saved them. providersedge needed the browser User-Agent; bitsavers and uni-bielefeld.de saved on the direct try.
- The German essay was not in the protocol's copy list as a separate file. It was fetched after the English page turned out not to state the 1981 imprint. That is a source added during the run, not a change to the question.
- WebSearch calls were logged in two batches, each marked as in hand before the next `fetch-url` start, not with a `date` stamp on each call.
- `feedback/LEDGER.md` is not in the assay repo. The file read is `~/gitClones/dotclaude/feedback/LEDGER.md`.
- The session prompt said to set `Status: done` after `check-run` passed. The contract, as it stands at the end of this run, says an agent that finishes sets `review`, and `done` needs a `Reviewed by:` line that this run does not have. Header is `review`.

## Amendments

None.

## Relation to earlier runs

Extends `../../2026-10-03-hidden-gems/2026-10-03-knowledge-management/` on the slip box, the memex, and Engelbart, and replaces its unread IBM paragraph. The 1981 imprint (Baier et al., Westdeutscher Verlag, Opladen) is now in a saved scan; that run had marked the bibliographic details unchecked. Lesser and Storck's four outcomes, which that run recalled and marked unread, are the four sentences in the saved paper. NASA, SECI, commonplace books, and the CAIB sentence are not used. Agrees with `INTEGRATION.md`: lessons 6–7 stay the feedback loop, lessons 1–5 stay a vault review, and this run adds no `adopt` row.
