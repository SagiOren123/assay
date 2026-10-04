The agent should default to **codegraph** for code questions. It should use **graphify** only in these cases:

- The request explicitly names graphify.
- The corpus includes non-code material such as docs, papers, images, or video.
- The deliverable is an artifact such as a vault, an HTML visualization, or a report.

**When to use codegraph**

- Use it in repositories indexed by CodeGraph, meaning a `.codegraph/` directory exists at the repo root.
- Use it BEFORE grep/find or reading files, when you need to understand or locate code.
- With the MCP tool, when available, `codegraph_explore` answers most code questions in one call. It returns the relevant symbols' verbatim source plus the call paths between them, including dynamic-dispatch hops that grep can't follow.
- Naming a file or symbol in the query reads its current line-numbered source.
- If the MCP tool is listed but deferred, load it by name via tool search.
- The shell always works: `codegraph explore "<symbol names or question>"` prints the same output.
- If there is no `.codegraph/` directory, skip CodeGraph entirely, because indexing is the user's decision.

**When to use graphify**

- Graphify is documented at `~/.claude/skills/graphify/SKILL.md` and turns any input into a knowledge graph.
- When the user types `/graphify`, the agent must load that skill before doing anything else.