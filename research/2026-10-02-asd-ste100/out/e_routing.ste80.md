Use **codegraph** as the default for code questions.

Use **graphify** only in these cases:
- The request names graphify explicitly.
- The corpus includes non-code material, such as docs, papers, images, or video.
- The deliverable is an artifact, such as a vault, an HTML visualization, or a report.

**When to use codegraph**

Use codegraph only if a `.codegraph/` directory exists at the repo root. That directory shows that CodeGraph indexed the repository. If the directory does not exist, skip codegraph completely. Indexing is the user's decision, so do not index the repository yourself.

In an indexed repository, use codegraph BEFORE grep, find, or file reading. Use it when you need to understand or locate code.

There are two ways to use it:
- **MCP tool**, when available: `codegraph_explore` answers most code questions in one call. It returns the verbatim source of the relevant symbols. It also returns the call paths between them, including dynamic-dispatch hops that grep cannot follow. If you name a file or symbol in the query, the tool reads its current source with line numbers. If the tool is listed but deferred, load it by name through tool search.
- **Shell**, which always works: run `codegraph explore "<symbol names or question>"`. It prints the same output as the MCP tool.

**When to use graphify**

Graphify turns any input into a knowledge graph. Its skill file is `~/.claude/skills/graphify/SKILL.md`. When the user types `/graphify`, load that skill before you do anything else.