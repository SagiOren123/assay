# Codegraph: indexing and query model

Primary sources: local checkout `/home/sagi/gitClones/explore/codegraph` (v1.6.0 CLI on PATH; nested `codegraph-kernel/`), plus live `.codegraph/codegraph.db` samples and CLI (`codegraph --help`, `status`, `query`, `impact`).

MCP agent copy claims a SQLite symbol/edge/file graph, AST parse, ~1s write lag, and callers/callees/impact. This note maps those claims to concrete code and on-disk behavior.

---

## 1. What lives in `.codegraph/` / SQLite schema

### On-disk layout

Per-project data directory defaults to `.codegraph/` (override with env `CODEGRAPH_DIR` = single directory name, no separators) — `src/directory.ts`.

| Path | Role |
|---|---|
| `.codegraph/codegraph.db` | SQLite knowledge graph; presence of this file is what `isInitialized()` requires |
| `.codegraph/.gitignore` | Auto-written `*` + `!.gitignore` so DB/runtime files never commit |
| `.codegraph/daemon.sock` / `daemon.pid` / `daemon.log` | MCP shared-daemon runtime (created while `codegraph serve --mcp` / agent MCP runs) |

Observed on indexed projects (e.g. `deckgl-map`, `arm_grep`): mainly `codegraph.db` + `.gitignore`; daemon artifacts appear only while/after a daemon session.

Global `~/.codegraph/` is **not** a project index — it holds telemetry, update-check, beta signup, and a daemon registry (`daemons/`).

### Core tables

Canonical DDL: `src/db/schema.sql`. Schema version tracked in `schema_versions`; migrations through v9 in `src/db/migrations.ts` (`CURRENT_SCHEMA_VERSION = 9`).

**`nodes`** — one row per symbol (and per tracked file as `kind='file'`):

- Identity: `id` (hash of path + qualified name — see `Node` in `src/types.ts`), `kind`, `name`, `qualified_name`, `file_path`, `language`
- Span: `start_line`/`end_line` (1-indexed), `start_column`/`end_column` (0-indexed)
- Optional: `docstring`, `signature`, `visibility`, `is_exported`/`is_async`/`is_static`/`is_abstract`, `decorators`/`type_parameters` (JSON), `return_type` (v5 — for C++ receiver inference), `updated_at`

**`edges`** — relationships:

- `source`, `target` (FK → `nodes.id` CASCADE), `kind`, `metadata` (JSON), `line`, `col`, `provenance` (`tree-sitter` \| `scip` \| `heuristic` — TypeScript type in `src/types.ts`)
- Unique identity: `(source, target, kind, IFNULL(line,-1), IFNULL(col,-1))` (`idx_edges_identity`, migration v6)

**`files`** — tracked source files:

- `path` PK, `content_hash` (SHA-256 of contents — `hashContent` in `src/extraction/index.ts`), `language`, `size`, `modified_at`, `indexed_at`, `node_count`, `errors` (JSON), `generated` (v9 — index-time generated-file verdict)

**`unresolved_refs`** — extraction emits pending cross-refs; resolution deletes on success or marks `status='failed'` with `name_tail` for later sync retry (`schema.sql` comments; lifecycle #1240).

**Search / vocab helpers:**

- `nodes_fts` — FTS5 over `name`, `qualified_name`, `docstring`, `signature` (content=`nodes`)
- `name_segment_vocab` — camelCase→word segments for NL query bridging (`identifier-segments.ts` / schema comments)
- `project_metadata` — e.g. `index_state` (`indexing`\|`complete`\|`partial`\|`failed`), `indexed_with_version`, `indexed_with_extraction_version`, discovery tallies

### Live edge/node mix (samples)

| Project | Edge kinds (counts) | Notes |
|---|---|---|
| `deckgl-map` (TS/TSX, 143 files) | contains 1517, imports 1332, references 1015, calls 854, instantiates 14 | Complete index, extraction_version 25 |
| `arm_grep` (~3k files) | calls 82058, contains 58332, imports 25111, instantiates 20409, references 9678, extends 6170, decorates 566 | JVM-heavy mix; nodes dominated by `method`/`class` |

Node kinds (type union): `src/types.ts` `NODE_KINDS` — `file`, `module`, `class`, `struct`, `interface`, `trait`, `protocol`, `function`, `method`, `property`, `field`, `variable`, `constant`, `enum`, `enum_member`, `type_alias`, `namespace`, `parameter`, `import`, `export`, `route`, `component`, `union`.

---

## 2. How indexing works

Pipeline overview (README “How It Works” + `CodeGraph.indexAll` in `src/index.ts`):

```
scan → parse/extract → store → resolve refs → link (dynamic/synth) → maintain WAL/FTS
```

Progress phases (`IndexProgress` in `src/extraction/index.ts`): `scanning` | `parsing` | `storing` | `resolving` | `linking`.

### Full project scan

1. **`initGrammars()`** then **`scanDirectoryAsync(root)`** — walks the tree with `buildScopeIgnore`: built-in ignore dirs (`node_modules`, `dist`, `.git`-adjacent caches, `vendor`, Android `res/{layout,values,…}`, etc. — `DEFAULT_IGNORE_DIRS` / `DEFAULT_IGNORE_PATTERNS` in `src/extraction/index.ts`) plus project `.gitignore`, optional `codegraph.json` include/exclude/extension overrides (`src/project-config.ts`).
2. Skip files larger than **1 MB** (`MAX_FILE_SIZE`).
3. Detect frameworks once from the scanned file list (`detectFrameworks`).
4. Parse in a **worker pool** (`ParseWorkerPool` / `parse-worker.ts`): recycle every 250 files (WASM heap never shrinks); per-file timeout via `CODEGRAPH_PARSE_TIMEOUT_MS`.

### Parsers: tree-sitter + Rust kernel

- **Portable path:** `web-tree-sitter` WASM grammars — `src/extraction/tree-sitter.ts`, language extractors under `src/extraction/languages/`, plus special-case extractors (Vue, Svelte, Astro, Razor, CFML, Liquid, MyBatis, …).
- **Native kernel:** `codegraph-kernel/` (Rust, napi `cdylib`, `tree-sitter` crates) — one JS boundary crossing per file; languages gate-routed in `src/extraction/kernel/index.ts` (`DEFAULT_ROUTED`: TS/JS/Java/Python/Go/C/C++/Rust/C#/Ruby/PHP/Swift/Kotlin/…). Files with parse ERRORs defer to WASM (error-recovery parity). Kill switch: `CODEGRAPH_KERNEL=0`.
- Kernel wire contract shares `NODE_KINDS` / `EDGE_KINDS` array order with TS (`src/extraction/kernel/layout.ts` comments in `types.ts`).

Per-file extraction yields:

- Structural **nodes** + intra-file edges that are already known (especially **`contains`**, some local links)
- **`unresolvedReferences`** for calls/imports/extends/etc. that need a project-wide target (`ExtractionResult` in `types.ts`)

### Store + resolve (cross-file edges)

`indexAll` (`src/index.ts`):

1. Mark `index_state=indexing`; clear name-segment vocab; bulk FTS/index modes for fresh DBs.
2. Orchestrator stores nodes/edges/files and pending `unresolved_refs`.
3. Re-init resolver + `runPostExtract()` (framework cross-file finalization).
4. **`resolveReferencesBatched`** — turns pending refs into real edges (`phase: resolving`).
5. Post-pass: `resolveChainedCallsViaConformance`, `resolveDeferredThisMemberRefs`, synthesizers (callbacks, routers, …) — `phase: linking`.
6. WAL maintenance; stamp versions; set `index_state` to `complete` or `partial` if discovered ≠ accounted files.

CLI: `codegraph init` / `codegraph index` = full rebuild; `codegraph sync` = incremental hash/mtime reconcile (`SyncResult` / `definitionDelta` for re-resolving names whose definitions moved).

---

## 3. Edge kinds

Canonical list — `EDGE_KINDS` in `src/types.ts`:

| Kind | Meaning |
|---|---|
| `contains` | Parent→child (file→class, class→method) |
| `calls` | Function/method call |
| `imports` | File/module import |
| `exports` | File exports a symbol |
| `extends` | Inheritance |
| `implements` | Interface/protocol conformance |
| `references` | Generic reference (incl. function-as-value with `metadata.fnRef`) |
| `type_of` | Variable/parameter type |
| `returns` | Function return type |
| `instantiates` | `new` / construction |
| `overrides` | Method override |
| `decorates` | Decorator/annotation |
| `navigates` | Router push → route/screen (Expo etc.) |

There is **no** separate `inherits` kind — inheritance is `extends` + `implements`.

Unresolved ref kinds reuse `EdgeKind` plus `function_ref` (`ReferenceKind` in `types.ts`).

---

## 4. How query / explore / callers / callees / impact work

### CLI surface (v1.6.0)

`codegraph query|explore|context|node|callers|callees|impact|files|…` — see `codegraph --help`. Explore/node mirror MCP tools.

### Search (`query` / FTS hybrid)

`ContextBuilder.findRelevantContext` (`src/context/index.ts`):

1. Extract symbol-like tokens from the query
2. Exact name lookup (`findNodesByExactName`) + optional **segment-vocab seeds** (camelCase bridging)
3. Co-location boost when multiple query symbols hit the same file
4. FTS / text channels, then graph traversal from seeds (`traversalDepth`, `maxNodes`, `minScore`)

`codegraph query` is the thin CLI over symbol search (locations/scores; JSON optional).

### Explore (`codegraph explore` / `codegraph_explore`)

Primary agent tool — `handleExplore` in `src/mcp/tools.ts`:

1. Normalize query spelling; pin explicit file paths out of the query
2. `findRelevantContext` (searchLimit 8, traversalDepth 3, maxNodes 200)
3. Inject pinned-file symbols; glue callers/callees **within already-surfaced files**
4. **Named-symbol seeding** so every tokenized name’s definition enters the subgraph
5. Rank/budget files; emit verbatim line-numbered source + **Flow** section
6. Flow path finder: `src/graph/named-symbol-flow.ts` — longest chain among named symbols (`mode: 'named'`), riding synthesized dynamic-dispatch edges; shared with the UI Flow API

Default MCP tool set is **explore-only** (`DEFAULT_MCP_TOOLS`); callers/callees/impact/search remain defined but opt-in via `CODEGRAPH_MCP_TOOLS`.

### Callers / callees

`GraphTraversal.getCallers` / `getCallees` (`src/graph/traversal.ts`):

- Walk incoming/outgoing edges of kinds: **`calls`, `references`, `imports`, `instantiates`, `navigates`**
- Default depth 1; recursive up to `maxDepth`
- `instantiates` treated as constructor call so class construction sites appear as callers (#774)

### Impact

`getImpactRadius` (`src/graph/traversal.ts`):

- Follow **incoming** dependency edges up to `maxDepth` (CLI default depth 2; method default 3)
- For container kinds (`class`, `interface`, …), first expand **`contains` children** at the same depth (methods inside the class)
- Exclude climbing via `contains` on the upward pass (would explode to siblings — #536)
- CLI `codegraph impact -d N <symbol>` returns affected symbol list (verified on `deckgl-map` for `MapView`)

### Node / context

- `node`: one symbol’s source + caller/callee trail, or file-as-Read with dependents (`tools.ts` descriptions)
- `context`: task-oriented packaging of `findRelevantContext` + code blocks (`src/context/`)

---

## 5. Resolution quality: name matching vs semantic resolve

**Not a compiler / LSP semantic model.** Cross-file binding is a staged heuristic resolver after AST extraction.

Orchestration — `ReferenceResolver.resolveOne` path in `src/resolution/index.ts`:

1. Pre-filters (built-ins, claimed framework refs, …)
2. Dedicated **`function_ref`** path (import → `matchFunctionRef`; `this.member` gated to enclosing class)
3. JVM FQN import shortcut
4. Framework resolvers (Nest, Next, Expo, Laravel, React, Vue, Go, … under `src/resolution/frameworks/`) — high confidence (≥0.9) short-circuits
5. **Import-based** resolution (`import-resolver.ts`, path aliases, workspace packages, Go modules)
6. **Name matching** (`name-matcher.ts`): exact name, qualified-name suffix, directory proximity, receiver/method strategies, dotted/scoped call chains; ambiguous same-name ceiling (`CODEGRAPH_AMBIGUOUS_NAME_CEILING`, default 500) refuses fuzzy pick among ubiquitous names
7. Synthesizers for callbacks, routers, ObjC/Swift bridges, etc. (`callback-synthesizer.ts`, `*-router-synthesizer.ts`, …)

Edges carry `provenance` (`tree-sitter` vs `heuristic`). MCP server instructions state explicitly:

> Cross-file resolution is best-effort name matching; ambiguous calls may return multiple candidates.

(`src/mcp/server-instructions.ts`)

Same-file structure (contains, many locals) comes from the AST; cross-file calls/imports/extends are **best-effort bind-by-name/import**, enriched by framework patterns — not TypeScript `tsc` / rustc / javac symbol tables.

---

## 6. Sync / watcher behavior

### Watcher (`src/sync/watcher.ts`)

- **macOS/Windows:** one recursive `fs.watch(root, {recursive:true})` (FSEvents / ReadDirectoryChangesW) — O(1) descriptors
- **Linux:** one inotify watch **per directory** (not per file), capped (`CODEGRAPH_MAX_DIR_WATCHES`); `ENOSPC` → partial watch warning; `EMFILE`/`ENFILE` → degrade auto-sync
- Scope matches indexer ignores (`buildScopeIgnore`)
- Adaptive debounce:
  - Default **2000 ms** quiet window (`options.debounceMs ?? 2000`)
  - ≤2 pending files → **300 ms** quick sync (`QUICK_SYNC_QUIET_MS`)
  - Override: `CODEGRAPH_WATCH_DEBOUNCE_MS` in `[100, 60000]` (`src/mcp/engine.ts` `parseDebounceEnv`)
  - ≥500 pending files → full scan-diff instead of scoped sync
- After debounce, sync callback re-extracts changed files and re-resolves; `definitionDelta` forces re-resolution of affected names project-wide (CG-33)

### MCP / daemon

Daemon log (e.g. `deckgl-map/.codegraph/daemon.log`): starts watcher (“graph will auto-sync on changes”), query worker pool, idle timeout. Shared via `.codegraph/daemon.sock`.

Staleness UX: explore responses can banner pending files or disabled auto-sync (`server-instructions.ts`). Queries via `projectPath` to a second project may have **no live watcher** — drift flagged per file.

### “~1s lag” claim vs code

| Source | Claim |
|---|---|
| MCP instructions | “index lags writes by ~1s” |
| README | Lone save: watcher fires **300ms**, sync work often **&lt;1s**; default debounce window **2s** for larger bursts |
| Code | Default debounce 2000ms; quick path 300ms; sync duration separate |

So **~1s is a rounded agent-facing SLA**, not a single timer. Real lag ≈ debounce (0.3–2s+) + incremental sync time (scales with change set, not whole repo when scoped).

Manual fallback: `codegraph sync`, or git hooks (`src/sync/git-hooks.ts`). Watch can be disabled (`watch-policy.ts`, sandboxes, `CODEGRAPH_NO_DAEMON=1`).

---

## Takeaways for IntelliJ vs Codegraph vs grep

| Dimension | Codegraph |
|---|---|
| Store | Local SQLite graph under `.codegraph/codegraph.db` |
| Extract | Tree-sitter AST (Rust kernel for gate-passed langs; WASM fallback) |
| Cross-file links | Post-pass name/import/framework heuristics, not IDE PSI/typecheck |
| Query UX | Explore = FTS/name seeds + graph glue + verbatim source + named flow |
| Freshness | OS file watcher + debounced incremental sync (not instant; ~sub-second to a few seconds) |
| vs grep | Structure + call/import edges + flow; weaker than true semantic resolve on ambiguous names |
| vs IntelliJ | Faster agent-oriented retrieval; shallower than IntelliJ’s language-service resolve |

---

## Key source map

| Concern | Path |
|---|---|
| `.codegraph/` layout | `src/directory.ts` |
| SQLite DDL | `src/db/schema.sql`, `src/db/migrations.ts` |
| Node/edge kinds | `src/types.ts` |
| Scan / index orchestrator | `src/extraction/index.ts` |
| Tree-sitter extract | `src/extraction/tree-sitter.ts`, `languages/*` |
| Rust kernel | `codegraph-kernel/`, `src/extraction/kernel/*` |
| Full index + resolve phases | `src/index.ts` (`indexAll`, `sync`) |
| Resolution | `src/resolution/index.ts`, `name-matcher.ts`, `import-resolver.ts` |
| Callers/callees/impact | `src/graph/traversal.ts` |
| Explore flow | `src/mcp/tools.ts` (`handleExplore`), `src/graph/named-symbol-flow.ts` |
| Hybrid search | `src/context/index.ts` |
| Watcher | `src/sync/watcher.ts`, `src/mcp/engine.ts` |
| Agent-facing docs | `src/mcp/server-instructions.ts`, `README.md` |
