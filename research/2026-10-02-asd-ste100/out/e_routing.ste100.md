# When to use codegraph and when to use graphify

## Default rule

Use **codegraph** for code questions. Use **graphify** only in these cases:

- The request names graphify explicitly.
- The corpus includes non-code material (docs, papers, images, video).
- The deliverable is an artifact (vault, HTML viz, report).

## When to use codegraph

Use codegraph only if the repository is indexed. A repository is indexed when a `.codegraph/` directory exists at the repository root.

In an indexed repository, use codegraph BEFORE you use grep or find, and BEFORE you read files. Do this when you must understand or locate code.

If there is no `.codegraph/` directory, do not use codegraph. Skip it entirely. The user decides if the repository gets an index.

### How to use codegraph

**MCP tool (when available):**

- Use `codegraph_explore`. It answers most code questions in one call.
- It returns the verbatim source of the relevant symbols.
- It also returns the call paths between the symbols. These paths include dynamic-dispatch hops that grep cannot follow.
- Put a file name or a symbol name in the query. The tool then returns the current source of that file or symbol, with line numbers.
- If the tool is listed but deferred, load it by name through tool search.

**Shell (always works):**

- Run `codegraph explore "<symbol names or question>"`.
- It prints the same output as the MCP tool.

## When to use graphify

The graphify skill is at `~/.claude/skills/graphify/SKILL.md`. It turns any input into a knowledge graph.

When the user types `/graphify`, load that skill before you do anything else.