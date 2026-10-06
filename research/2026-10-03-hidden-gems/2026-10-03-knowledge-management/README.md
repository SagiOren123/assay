# Old-school knowledge management → lessons for agent memory

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

What did pre-digital and early-digital knowledge management (Luhmann's Zettelkasten, Bush's memex, Engelbart's augmentation framework, commonplace books, Nonaka & Takeuchi's SECI, corporate KM programs, NASA/IBM knowledge transfer, Wenger's communities of practice) get right and wrong? What carries over to LLM agent memory and an Obsidian vault: note atomicity, linking, and the gap between capture and reuse?

## Method

- Primary texts fetched and saved to `sources/`: Luhmann essay (English trans.), Bush 1945 (Atlantic, Wayback raw copy), Engelbart 1962 (Doug Engelbart Institute HTML), Bielefeld Luhmann-Archiv project folder, Wenger-Trayner intro, GAO-02-195 summary page, Storey & Barnett 2000 abstract (Open Research Online).
- Gaps filled by web search. Nonaka/Takeuchi, Hansen et al., Locke, IBM, and CAIB are not open-access or weren't fetched, so they are marked [S].
- Tags: **[P]** checked against saved primary text · **[S]** secondary or search-snippet only · **[U]** unverified or my own inference.
- Sibling notes: Engelbart NLS from a software angle → [`../2026-10-03-foundational-software/`](../../2026-10-03-foundational-software/). Tagging vocabularies → [`../2026-10-03-controlled-vocabularies/`](../2026-10-03-controlled-vocabularies/). Neither is repeated here.

## Verdict

- **The systems that worked made *write-time linking* the unit of work.** Luhmann linked each note into the network as he wrote it, recording back-links at the same time. Bush's essential feature was "tying two items together". A note with no links "will get lost in the card file" [P: Luhmann; Bush].
- **The systems that failed optimized *capture* (repositories, lessons databases).** Retrieval and use were left to chance. NASA's lessons system existed and reviewing it was mandatory, yet lessons were "not routinely identified, collected, or shared" [P: GAO-02-195]. Failure rates for KM initiatives are reported as high [S: Storey & Barnett 2000].
- **Tacit knowledge moves through people and practice, not documents** [S: SECI; P: Wenger]. Codifying everything is the classic KM mistake.
- **For agents:** store atomic, stably addressed notes. Link them at write time. Keep an entry index rather than a topic hierarchy. Measure *reuse*, not volume. Accept that some notes "seep away" [P: Luhmann].

## Comparison

| System | Unit | Organization | Retrieval | Capture→reuse bridge | Outcome | Src |
|---|---|---|---|---|---|---|
| Luhmann Zettelkasten (1952–97) | Slip; one side, octavo | Fixed number (`57/12a1`), branching, **no topic hierarchy** | Keyword register (4,000+ entries) + links + back-links | Linking while writing; ~"years to reach critical mass" | ~90k slips; basis of a huge body of work | [P] |
| Bush memex (1945) | Microfilm page/item | Associative trails built by the user | Follow a trail; trails shareable | Trail-building *is* the work; "trail blazers" profession | Never built; inspired hypertext | [P] |
| Engelbart (1962) | Statement/structure in a working record | H-LAM/T: human + Language, Artifacts, Methodology, Training | Rapid restructuring of the record | Co-evolve methods with tools | NLS (see sibling) | [P] |
| Commonplace book (Renaissance–19c) | Excerpt under a heading | Headings + index (Locke's method) | Index by heading/first letter | Rereading and rewriting | Personal; durable practice | [S] |
| SECI (Nonaka & Takeuchi 1995) | Tacit ↔ explicit knowledge | Socialization → Externalization → Combination → Internalization spiral | Social plus documents | Internalization step (learning by doing) | Very influential; critiqued as idealized | [S] |
| Corporate KM repository (1990s–2000s) | Document / "best practice" | Taxonomy + intranet DB | Search | Usually absent | Many failures | [S] |
| NASA LLIS | Lesson record | Database | Voluntary lookup, though review was mandated | Weak; "lack of time" | GAO 2002: no assurance lessons applied | [P] |
| Communities of practice (Lave & Wenger 1991; Wenger 1998) | People + shared practice | Domain + community + practice | Asking a colleague | Regular interaction | Durable; IBM-studied | [P]/[S] |

## Body

### Luhmann: Zettelkasten as a communication partner
- Source: Luhmann, "Kommunikation mit Zettelkästen. Ein Erfahrungsbericht", in Baier/Kepplinger/Reumann (eds.), *Öffentliche Meinung und sozialer Wandel*, 1981, pp. 222–228 [S: bibliographic details not checked]. English trans. by Manfred Kuehn, <https://luhmann.surge.sh/communicating-with-slip-boxes> (saved) [P].
- "It is impossible to think without writing" in any "networked (*anschlußfähig*) fashion" [P].
- **Against topic hierarchy:** he chose a "firm fixed place (*Stellordnung*)" over a topic order, because an outline "would bind us to a certain order for decades in advance" [P]. → stable IDs, not folder taxonomies.
- **Branching:** 57/12 → 57/13, or insert 57/12a, 57/12a1 at any word. "Internal growth" [P].
- **Links solve "multiple storage."** Where a note goes matters less once links exist. Record back-links "right away" [P].
- **Register:** keyword index, because "we cannot rely on our memory of numbers". Bibliography kept in a separate box [P]. Archive: 4,000+ register entries [P: Bielefeld project folder].
- **Network beats position:** "Every note … receives its quality only from the network of links and back-links." An unlinked note "will get lost" [P].
- **Critical mass:** "needs a number of years". Until then it is "a mere container from which we can retrieve what we put in" [P].
- **Surprise is the point:** information requires partners who "mutually surprise each other". Query with *problems* that relate heterogeneous things, not with keywords [P].
- **Accept loss:** "Some things will get lost (*versickern*)." There are "preferred centers, formation of lumps" [P].
- Scale: ~90,000 slips in two collections [P: Bielefeld folder]. Split roughly 24k (ZK I, ~1952–62) and 66k (ZK II, ~1963–96) [S]. Digital edition at niklas-luhmann-archiv.de; the site is JS-only and was not inspected [U]. Quote: „Ich denke ja nicht alles allein, sondern das geschieht weitgehend im Zettelkasten." [P: folder].

### Bush: "As We May Think" (Atlantic, July 1945)
- Saved: `sources/as-we-may-think.html` (Wayback raw copy of the Atlantic page; the live page blocked fetch) [P].
- Diagnosis: "Our ineptitude in getting at the record is largely caused by the artificiality of systems of indexing." The mind "operates by association" [P].
- "Selection by association, rather than indexing, may yet be mechanized" [P].
- Memex: "an enlarged intimate supplement to his memory" [P].
- "associative indexing … any item may be caused at will to select immediately and automatically another. This is the essential feature … The process of tying two items together is the important thing" [P].
- Trails "do not fade". A trail can be photographed out and passed to a friend "to be linked into the more general trail". He foresaw "a new profession of trail blazers" [P].
- Caveat: Bush's trails are *ordered paths* (narratives), not just pairwise links. Most modern PKM tools keep the links and lose the paths [U: my inference].

### Engelbart: "Augmenting Human Intellect: A Conceptual Framework" (SRI, 1962)
- Saved: `sources/augment-3906.html` (dougengelbart.org/pubs/augment-3906.html) [P].
- H-LAM/T: "Human using Language, Artifacts, Methodology, in which he is Trained" [P]. A tool's value only exists "relative to its use within a process". Treat it as a "system-engineering problem" [P].
- A flexible working record lets you "accommodate more complexity in the trails of thought" [P].
- "the development of 'artificial intelligence' has been going on for centuries" (augmentation framing) [P].
- Lesson: a memory store without a *methodology* plus *training* is half a system. NLS details → sibling note.

### Commonplace books
- Excerpting quotations under headings (*loci communes*), Renaissance humanist pedagogy through the 19th century. Locke's indexing method was published in French in 1686; the English translation, *A New Method of Making Common-Place-Books*, appeared in 1706 [S].
- Strength: rewriting while excerpting is itself processing. Weakness: organized by heading, so it has the same hierarchy problem Luhmann rejected [U: inference].

### Nonaka & Takeuchi: SECI
- *The Knowledge-Creating Company*, Oxford UP, 1995. Precursor: Nonaka, "A Dynamic Theory of Organizational Knowledge Creation", *Organization Science* 5(1), 1994 [S].
- Four conversions: Socialization (tacit→tacit), Externalization (tacit→explicit), Combination (explicit→explicit), Internalization (explicit→tacit). These form a spiral across individual, group, and organization levels [S].
- Built on Polanyi's tacit knowledge ("we can know more than we can tell", *The Tacit Dimension*, 1966) [S].
- Critique: idealized, Japanese-firm-specific, and hard to falsify [S/U].
- IT-era KM mostly automated only **Combination** (doc→doc). Agent RAG over notes repeats this [U: inference].

### Corporate KM programs and why they failed
- Storey & Barnett, "Knowledge management initiatives: learning from failure", *J. Knowledge Mgmt* 4(2):145–156, 2000. The abstract says many initiatives "fail" and that little attention is paid to why. Detailed case study [P: abstract, `sources/46437.html`]. The ">80% failure" figure attributed to them was not checked [U].
- Fahey & Prusak, "The Eleven Deadliest Sins of Knowledge Management", *California Mgmt Review* 1998: over-reliance on technology; "until you've affected someone's understanding … it's not knowledge" [S].
- Malhotra (2002/2004): KMS built on a "knowledge factory" paradigm become constraints under discontinuous change [S].
- Hansen, Nohria & Tierney, "What's Your Strategy for Managing Knowledge?", HBR 1999: *codification* (people→documents) vs *personalization* (people→people). Firms should pick one as dominant, roughly 80/20 [S].
- Recurring failure modes [S, synthesized]: technology-first, no time budgeted for capture, contribution not rewarded, stale content, no retrieval in the workflow, taxonomy imposed top-down.

### NASA
- GAO-02-195, *NASA: Better Mechanisms Needed for Sharing Lessons Learned*, Jan 2002 [P: `sources/gao-02-195.html`]:
  - Agency-wide Lessons Learned Information System that "managers are required to review on an ongoing basis" [P].
  - Yet "lessons are not routinely identified, collected, or shared" and there is "no assurance that lessons are being applied". Barriers include "lack of time to capture" [P].
  - Recommendation was implemented: KM strategic plan issued April 2002 [P].
- Columbia Accident Investigation Board (2003): "NASA's current organization has not demonstrated the characteristics of a learning organization" [S: search snippet, quote not checked in CAIB vol. 1].
- After Columbia: Chief Knowledge Officer office, APPEL Knowledge Services, practices such as Goddard's "Pause and Learn" (team reflection after milestones), case studies, storytelling forums [S].
- Lesson: a mandated database is not reuse. NASA moved from repository to *people + reflection rituals*.

### IBM and communities of practice
- Wenger-Trayner intro (2015, saved) [P]: "Communities of practice are groups of people who share a concern or a passion for something they do and learn how to do it better as they interact regularly." Three elements: **domain, community, practice**. Learning can be intentional or "incidental" [P].
- Origins: Lave & Wenger, *Situated Learning* (1991); Wenger, *Communities of Practice* (1998) [S].
- Lesser & Storck, "Communities of practice and organizational performance", *IBM Systems Journal* 40(4), 2001 (DOI 10.1147/sj.404.0831). Seven organizations studied. CoPs are engines of social capital (connections, trust, shared language), and four performance outcomes are named: faster ramp-up of new hires, faster response to customers, less rework / reinvention, and spawning new ideas [U: the four outcomes are recalled, not read in the paper].

## Top lessons for AI-era work

1. **Link at write time.** Agent memory writes must attach ≥1 typed link plus a back-link to existing notes. In Obsidian, new notes get `[[links]]` before saving, never orphans (Luhmann [P]).
2. **Stable IDs, not topic folders.** Key memories by immutable ID or path and let the hierarchy emerge through links and MOCs. In Obsidian, use flat or shallow folders and don't rename-to-reorganize (Luhmann *Stellordnung* [P]).
3. **Atomic but connectable.** One idea per note, small enough to be linked from "a particular word". For agents, chunk memory by claim, not by session transcript (Luhmann branching [P]).
4. **Maintain an entry index.** Keep a curated keyword register (MEMORY.md / index note) that points to IDs, because recall-by-number fails. Agents load the index, not the corpus (Luhmann register [P]).
5. **Store trails, not just edges.** Save ordered paths ("how I solved X": notes A→B→C) as shareable artifacts. In Obsidian, use a trail/MOC note per investigation (Bush [P]).
6. **Measure reuse, not capture.** Track how often a memory is retrieved *and changes an action*. Prune or merge cold notes. A big lessons DB nobody reads equals NASA LLIS (GAO [P]).
7. **Put retrieval in the workflow.** Surface memory at decision points automatically (hooks, pre-task lookup). A "required review" that depends on willpower fails (GAO [P]; KM failures [S]).
8. **Budget time for distillation.** "Lack of time to capture" kills KM. Schedule a post-task reflection step (NASA Pause and Learn [S]) that writes 1–3 atomic notes.
9. **Query with problems, not keywords.** Ask memory cross-cutting questions to get surprise. Embedding search is the mechanized form of Bush's "selection by association" (Luhmann, Bush [P]).
10. **Codification ≠ knowledge.** Agent notes capture explicit residue. Keep tacit context (why, judgment) in rationale lines, and keep humans in the loop for judgment (SECI, Hansen et al. [S]).
11. **Method and training matter as much as tool.** Document *how* the vault/memory is used (conventions, templates) next to the tool. Engelbart's LAM/T [P].
12. **Expect years to critical mass, and accept loss.** Don't judge a vault's value early. Let unlinked notes seep away rather than over-curate (Luhmann [P]).

## Unverified / caveats

- Luhmann 1981 bibliographic details (editors, pages) [S]. The English translation is by Kuehn, not an official edition. The essay text's "twenty-six years" is consistent with a ~1952 start.
- ZK I/II split (24k/66k) and date ranges come from a search snippet [S]. The ~90k total is [P].
- niklas-luhmann-archiv.de requires JS. Digital edition content was not inspected [U].
- SECI, Polanyi, Hansen et al. 1999, Fahey & Prusak 1998, and Malhotra: not read in the original [S].
- The ">80% KM failure" figure is widely repeated but its origin wasn't traced [U].
- CAIB "learning organization" quote not checked in the CAIB report [S]. NASA "Pause and Learn" [S].
- Lesser & Storck's four outcomes are recalled, not read [U].
- Commonplace / Locke dates [S].
- All "for agents" mappings are my inference [U]. Analogies, not empirical results.
