# Sources index: 2026-10-03-agent-communication

`.txt` files next to each PDF/HTML are local text extractions (pdftotext / tag-stripped HTML) for grepping. They have the same provenance as the original.

| File | Source URL | What it is | Main points | Backs README claims |
|---|---|---|---|---|
| `finin-1994-kqml-acl.pdf` (+ `.txt`) | https://www.math.pku.edu.cn/teachers/linzq/teaching/stm/references/KQML%20as%20an%20Agent%20Communication%20Language.pdf | Finin, Fritzson, McKay, McEntire, "KQML as an Agent Communication Language", CIKM 1994 (doi:10.1145/191246.191322); course-site copy of the paper | Performatives = speech acts wrapped around opaque content, with :language/:ontology; ~2 dozen performatives in 7 categories; facilitators (broker/recruit/recommend/advertise); "not really a shared semantics, but a shared ontology" | Verdict 1; comparison KQML column; KQML body section; lessons 1, 9; Agent Card ≈ advertise |
| `singh-1998-acl.pdf` (+ `.txt`) | https://www.csc2.ncsu.edu/faculty/mpsingh/papers/mas/computer-acl-98.pdf | Munindar P. Singh, "Agent Communication Languages: Rethinking the Principles", IEEE Computer 31(12), Dec 1998; author's copy | Mental-agency semantics untestable ("read each other's minds"); compliance needs a public perspective; FIPA adopts Arcol semantics; 7-way communicative act taxonomy; social commitments/roles | Verdict 2, 4; "Why ACLs faded"; FIPA/Arcol inform conditions; act taxonomy; lessons 5, 11 |
| `grice-1975-lecture-notes-cohen.pdf` (+ `.txt`) | https://faculty.washington.edu/smcohen/453/GriceLogic.pdf | S. Marc Cohen (Univ. of Washington), course handout on Grice "Logic and Conversation" (1975). **Secondary**: quotes the primary | CP wording; four maxims with sub-maxims; four ways of infringing; definition of conversational implicature | Grice body section [S]; lessons 6, 7 |
| `a2a-spec-v1.0.html` (+ `.txt`) | https://a2a-protocol.org/latest/specification/ | A2A Protocol Specification, Latest Released Version 1.0.0 (Linux Foundation, page © 2026) | Message {messageId, contextId, taskId, role, parts, referenceTaskIds}; TaskState enum incl. REJECTED, INPUT_REQUIRED; AgentSkill fields; "Opaque Execution"; Appendix B on MCP; no KQML/FIPA/performative mentions | Verdict 3, 4; comparison A2A column; "borrowed/ignored" section; lessons 3, 4, 8, 9 |
| `mcp-spec-2025-11-25-overview.html` (+ `.txt`) | https://modelcontextprotocol.io/specification/2025-11-25 | Model Context Protocol specification overview, version 2025-11-25 | JSON-RPC 2.0, stateful; server features (resources, prompts, tools) and client features (sampling, roots, elicitation); consent; tool annotations "considered untrusted" | Verdict 3, 4; comparison MCP column; lesson 5 |
| `mcp-spec-2025-11-25-basic.html` (+ `.txt`) | https://modelcontextprotocol.io/specification/2025-11-25/basic | MCP base protocol overview, 2025-11-25 | Requests/responses/notifications; ID MUST NOT be null or reused; notifications MUST NOT get a response | Verdict 3; "borrowed: envelope" and "closed vocabulary" bullets |

## Not saved (fetch blocked): claims marked [S]/[U]

| Wanted | URL tried | Result |
|---|---|---|
| FIPA SC00037J Communicative Act Library | http://www.fipa.org/specs/fipa00037/SC00037J.pdf ; .html ; PUCPR mirror https://www.ppgia.pucpr.br/~fabricio/ftp/Aulas/Mestrado/AS/Aula3/SC00037J_FIPA_Performativas_Spec.pdf | fipa.org 403 (curl, browser UA, Wayback); WebFetch 403; mirror timed out. Unread |
| FIPA SC00061G ACL Message Structure | http://www.fipa.org/specs/fipa00061/SC00061G.pdf ; PUCPR mirror …/SC00061G_FIPA_ACL.pdf | Same. Unread; mandatory-performative claim from search snippet only [S] |
| FIPA SC00026H Request Interaction Protocol | http://www.fipa.org/specs/fipa00026/SC00026H.pdf | 403 / Unicamp mirror 404. Unread |
| Grice 1975 chapter; Austin 1962; Searle 1969 | none found open | Books/chapters; not fetched |
