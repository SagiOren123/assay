Use codegraph for code questions. This is the default.

Use graphify in only three cases:
1. The user's request names graphify.
2. The corpus includes non-code material: docs, papers, images, or video.
3. The deliverable is an artifact: a vault, an HTML visualization, or a report.

**When to use codegraph**

Use codegraph in a repository that CodeGraph indexed. A `.codegraph/` directory at the repository root shows this. Use codegraph BEFORE you use grep, find, or file reads to understand or locate code.

If the repository has no `.codegraph/` directory, do not use CodeGraph at all. Indexing is the user's decision.

**How to use codegraph**

- MCP tool, when available: call `codegraph_explore`. It answers most code questions in one call. It returns the verbatim source of the relevant symbols and the call paths between them. The call paths include dynamic-dispatch hops that grep cannot follow. Name a file or symbol in the query to read its current source with line numbers. If the tool is listed but deferred, load it by name with tool search.
- Shell, which always works: run `codegraph explore "<symbol names or question>"`. It prints the same output.

**How to use graphify**

The skill file is `~/.claude/skills/graphify/SKILL.md`. It turns any input into a knowledge graph. When the user types `/graphify`, load that skill before you do anything else.