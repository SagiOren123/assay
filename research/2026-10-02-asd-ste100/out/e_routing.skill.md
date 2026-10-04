## Default rule

Use codegraph for code questions. Use graphify in only three cases:

1. The user request names graphify.
2. The corpus includes non-code files, such as docs, papers, images, or video.
3. The user wants an artifact, such as a vault, an HTML visualization, or a report.

## When to use codegraph

Use codegraph when the repository has a `.codegraph/` directory at its root. CodeGraph indexed that repository.

Use codegraph BEFORE you use grep, find, or file reads. Use it when you need to understand code or find code.

There are two ways to run it:

- **MCP tool** (when available): `codegraph_explore` answers most code questions in one call. It returns the verbatim source of the relevant symbols. It also returns the call paths between them, including dynamic-dispatch hops that grep cannot follow. Name a file or a symbol in the query to read its current source with line numbers. If the tool is listed but deferred, load it by name with tool search.
- **Shell** (always works): Run `codegraph explore "<symbol names or question>"`. It prints the same output as the MCP tool.

If the repository has no `.codegraph/` directory, do not use codegraph. The user decides whether to index the repository.

## When to use graphify

The graphify skill is at `~/.claude/skills/graphify/SKILL.md`. It turns any input into a knowledge graph.

When the user types `/graphify`, load that skill before you do anything else.