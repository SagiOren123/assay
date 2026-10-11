Use **codegraph** by default for any code question. Use **graphify** only in three cases: the request explicitly names it, the corpus includes non-code material (docs, papers, images, video), or the deliverable is an artifact (a vault, an HTML visualization, or a report).

**When to use codegraph**

- Use it in a repository indexed by CodeGraph, meaning a `.codegraph/` directory exists at the repo root.
- Reach for it BEFORE grep/find or reading files when you need to understand or locate code.
- With the MCP tool, when available, `codegraph_explore` answers most code questions in one call. It returns the relevant symbols' verbatim source plus the call paths between them, including dynamic-dispatch hops that grep can't follow. Name a file or symbol in the query to read its current line-numbered source. If the tool is listed but deferred, load it by name via tool search.
- The shell always works: `codegraph explore "<symbol names or question>"` prints the same output.
- If there is no `.codegraph/` directory, skip CodeGraph entirely, because indexing is the user's decision.

**When to use graphify**

- Graphify is the skill at `~/.claude/skills/graphify/SKILL.md`, which turns any input into a knowledge graph.
- Use it when the request explicitly names graphify, when the corpus includes non-code (docs, papers, images, video), or when the deliverable is an artifact (vault, HTML viz, report).
- When the user types `/graphify`, load that skill before doing anything else.