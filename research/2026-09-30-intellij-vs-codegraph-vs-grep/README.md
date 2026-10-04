# IntelliJ indexing vs Codegraph vs Grep

Status: done
Date: 2026-09-30

**Verdict:** IntelliJ is *not* primarily an LSP client for its own languages. It builds an in-process PSI + persistent Map/Reduce indexes (file-based + stub). Codegraph builds an offline tree-sitter symbol/edge graph in SQLite for agents. Grep is text search with no symbols. They solve different layers of the same problem (locate code / understand structure).

Companion digests:
- [`intellij-indexing.md`](./intellij-indexing.md) — JetBrains Platform SDK (PSI, stubs, indexes, LSP)
- [`codegraph-indexing.md`](./codegraph-indexing.md) — local Codegraph source + schema

---

## 1. IntelliJ — what actually indexes

### LSP is secondary

JetBrains docs state explicitly that LSP is **added value**, not a replacement for native custom-language support ([Language Server Protocol](https://plugins.jetbrains.com/docs/intellij/language-server-protocol.html)). For Java (and other first-class languages), navigation, completion, refactoring, and find-usages ride on **PSI + indexes inside the IDE process**. An LSP server (when used) is a *separate process* that does its *own* parse/index; IntelliJ’s indexes do not replace that work.

### Pipeline (native)

```
VFS (virtual files)
  → Lexer / Parser → AST
  → PSI (Program Structure Interface — language-facing tree)
  → Stub tree (compact subset: externally visible declarations only)
  → Indexes
       ├─ File-based indexes  (Map/Reduce: key → files + values)
       └─ Stub indexes        (key → PSI elements, usually by name)
```

Sources: [Indexing and PSI Stubs](https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html), [File-Based Indexes](https://plugins.jetbrains.com/docs/intellij/file-based-indexes.html), [Stub Indexes](https://plugins.jetbrains.com/docs/intellij/stub-indexes.html), [PSI Performance](https://plugins.jetbrains.com/docs/intellij/psi-performance.html).

| Layer | What it stores | Query returns | Typical use |
|---|---|---|---|
| **Word / filename / filetype indexes** | Tokens, names, types over file content | Matching *files* | Text search, “files named X”, “all Java files” |
| **Stub tree** | Serialized beans: class/method/field names, modifiers — not statements/locals | Backing for PSI without full parse | Cheap “what does this file declare?” |
| **Stub indexes** | e.g. short class name → stub IDs | Matching *PSI elements* | Goto Class, completion candidates, “methods named foo” |
| **Full PSI / resolve** | Lazy AST when stubs aren’t enough; language-specific resolve caches | Exact definition, type, references | Rename, find-usages (true semantic), inspections |

**Dumb mode:** while indexes rebuild, features that need them are blocked (`DumbService` / `IndexNotReadyException`). Editing/VCS still work.

**Design intent:** keep only open-editor ASTs hot in memory; everything else answers through stubs/indexes, then jumps to full PSI only when needed ([PSI Performance](https://plugins.jetbrains.com/docs/intellij/psi-performance.html)). Stubs intentionally omit locals/statements — only *externally visible* declarations.

**Semantic depth:** Java (etc.) get compiler-quality resolve in-process. That is far beyond name tables: overload resolution, generics, classpath, module system.

No need to clone `intellij-community` for this picture — the Platform Plugin SDK docs are the owned primary source for the architecture. The community repo implements the same APIs at enormous size.

---

## 2. Codegraph — agent-oriented graph index

Primary source: local checkout `/home/sagi/gitClones/explore/codegraph` ([README “How It Works”](file:///home/sagi/gitClones/explore/codegraph/README.md), [`src/db/schema.sql`](file:///home/sagi/gitClones/explore/codegraph/src/db/schema.sql), [`src/resolution/`](file:///home/sagi/gitClones/explore/codegraph/src/resolution/)).

### Pipeline

```
Project files
  → Rust kernel + tree-sitter grammars (extract nodes + raw edges)
  → SQLite `.codegraph/codegraph.db` (nodes, edges, files, unresolved_refs, FTS5)
  → Resolution pass (imports, name match, framework synthesizers)
  → OS file watcher → adaptive debounce (300ms lone save / 2s bursts) → incremental sync
    (MCP “~1s lag” is a rounded SLA; real lag ≈ debounce + sync work)
```

| Table | Role |
|---|---|
| `nodes` | Symbols: functions, classes, methods, files, … with span, signature, visibility |
| `edges` | `calls`, `imports`, `extends`, `implements`, `contains`, `references`, synthesizer kinds; optional `provenance` (e.g. `heuristic`) |
| `files` | Hash, language, generated flag |
| `unresolved_refs` | Pending/failed refs for later rebind |
| `nodes_fts` | FTS5 over names/docstrings/signatures |

### Resolution quality (important)

Codegraph is **structural + heuristic**, not a language compiler:

- Import-path / qualified-name strategies when context is precise.
- Fuzzy **name matching** with ceilings for ubiquitous names (`init`, `update`, …) — see `name-matcher.ts`.
- Framework synthesizers (Next.js routes, RN bridges, Swift↔ObjC, callbacks, …) tagged `provenance:'heuristic'`.

Cross-file coverage is strong for agent “how does X reach Y?” questions; it is **not** IntelliJ-Java-grade type-aware resolve. Ambiguous same-named symbols can miss or pick the wrong target.

### Query shape

Built for agents: one `explore` call → relevant **verbatim source** + **call path** (including dynamic-dispatch hops) + blast radius. Not an interactive editor PSI.

---

## 3. Grep / ripgrep — text, not structure

| Property | Grep |
|---|---|
| Index | None required (optional silenceable ripgrep ignore rules) |
| Unit | Bytes / lines matching a pattern |
| Knows symbols? | No — `foo` hits comments, strings, and every overload equally |
| Call graph? | No — you reconstruct by reading |
| Freshness | Always current disk contents |
| Cost | Cheapest cold start; scales with corpus size per query |

Grep is the right tool for literal strings, unknown identifiers, config keys, and “show me every occurrence of this token.” It is the wrong tool alone for “who calls this method across interfaces / callbacks / frameworks.”

---

## 4. Side-by-side

| Dimension | IntelliJ (native) | Codegraph | Grep |
|---|---|---|---|
| **Primary consumer** | Human in IDE | Coding agent | Human or agent |
| **Parse** | Language plugins → PSI | tree-sitter (30+ langs) | None |
| **Persistent store** | Platform index storage + stubs | SQLite graph | None |
| **Lookup by name** | Stub indexes → PSI | `nodes` + FTS5 | Regex |
| **Lookup by word in file** | Word index → files | FTS / read source | Direct |
| **Call / use edges** | Resolve + find-usages (semantic) | Precomputed `calls` etc. (structural/heuristic) | Manual |
| **Locals / statements** | Full PSI when needed; **not** in stubs | Extracted if grammar emits them; not IDE-complete | Text only |
| **Type-aware resolve** | Yes (first-class langs) | Limited / heuristic | No |
| **While indexing** | Dumb mode | Partial/stale until sync | N/A |
| **LSP role** | Optional client to external server | Unrelated | Unrelated |
| **Typical “goto class”** | Stub index key = short name | `query` / FTS on `nodes` | `class Foo` regex (noisy) |
| **Typical “find usages”** | Resolved references | Incoming `calls`/`references` edges | Token grep |
| **Agent context packing** | Not designed for MCP one-shot | Designed for it | Agent must loop Read |

---

## 5. Mental model

```
                    structure awareness
                            ▲
                            │
              IntelliJ PSI+resolve ──────────┐
                            │                │ semantic depth
                     Codegraph graph ────────┤
                            │                │
                     Grep / ripgrep ─────────┘
                            │
                    ◄───────┴───────►
                 cold-start cost / simplicity
```

- Need **editor-grade rename / refactor / types** → IntelliJ (or a real language server’s own analysis).
- Need **agent one-shot structural context** across many languages → Codegraph.
- Need **literal text** or to verify an index miss → Grep.

They compose: IntelliJ (or LSP) for editing correctness; Codegraph for agent exploration; Grep as the escape hatch when indexes are wrong, stale, or the thing isn’t a symbol.

---

## Sources

- JetBrains: [Indexing and PSI Stubs](https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html), [File-Based Indexes](https://plugins.jetbrains.com/docs/intellij/file-based-indexes.html), [Stub Indexes](https://plugins.jetbrains.com/docs/intellij/stub-indexes.html), [PSI Performance](https://plugins.jetbrains.com/docs/intellij/psi-performance.html), [LSP](https://plugins.jetbrains.com/docs/intellij/language-server-protocol.html)
- Codegraph: `/home/sagi/gitClones/explore/codegraph/README.md`, `src/db/schema.sql`, `src/resolution/name-matcher.ts`
- Did **not** clone `JetBrains/intellij-community` (multi-GB); architecture is documented in the Platform SDK above.
