# IntelliJ Platform indexing (primary sources)

**Date:** 2026-09-30  
**Scope:** How IntelliJ IDEA / the IntelliJ Platform indexes files, functions, variables, and classes — from JetBrains Plugin SDK docs (and product help for shared indexes).  
**Local source:** No clone of `https://github.com/JetBrains/intellij-community` was found under `/home/sagi/` (search covered common clone paths and shallow `find`). JetBrains states the platform overlaps that repo; this note does not cite community source trees.  
**Bottom line:** First-party language support is **PSI + File-Based Indexes + Stub Indexes**, not LSP. LSP is an optional plugin API that talks to a **separate language-server process**; JetBrains documents it as added value, not a replacement for the Language API.

---

## 1. Verdict: PSI/indexes vs LSP

The platform’s “real power” is the **Program Structure Interface (PSI)**: parse files, build syntactic/semantic models, and **build indexes from that data**. That stack powers quick navigation to files/types/symbols, completion popup contents, find usages, inspections, and refactorings.

- Source: [The IntelliJ Platform](https://plugins.jetbrains.com/docs/intellij/intellij-platform.html)

Custom language support is documented as the canonical path (lexer → parser/PSI → references → find usages / go-to / completion). LSP is listed separately as an alternative for bringing language servers into the IDE.

- Source: [Custom Language Support](https://plugins.jetbrains.com/docs/intellij/custom-language-support.html) (see “See Language Server Protocol (LSP) for supporting language servers”)

On LSP explicitly: the **canonical Custom Language Support** still offers a wider range of IDE integration than presenting Language Server data. **“the LSP approach shouldn't be considered as a replacement for the existing language API, but rather as an added value.”**

- Source: [Language Server Protocol (LSP)](https://plugins.jetbrains.com/docs/intellij/language-server-protocol.html)

LSP integration is an extension for **commercial** IntelliJ-based IDEs; plugins using it are **not** available in IntelliJ IDEA open-source builds / Android Studio. Communication is with an external Language Server (StdIO / Socket); the IDE acts as the **client**.

- Source: [Language Server Protocol (LSP)](https://plugins.jetbrains.com/docs/intellij/language-server-protocol.html) (Supported IDEs; Basic Implementation / `createCommandLine`; LSP API refactoring notes that the IDE is the client)

**Implication for “how IntelliJ indexes Java/Kotlin/etc.”:** the IDE’s own languages use the in-process PSI + index pipeline below. An LSP-based plugin may get completion / find-usages / go-to via LSP requests (`textDocument/completion`, `textDocument/references`, `textDocument/definition`, …); any indexing those features need happens **inside the language server**, not via File-Based / Stub Indexes.

---

## 2. Layered model

End-to-end stack documented by the Plugin SDK:

```
Virtual File System (VirtualFile)
        ↓  (content accessed → Document)
Lexer (tokens)
        ↓
Parser → Abstract Syntax Tree (ASTNode)
        ↓
PSI tree (PsiElement / PsiFile)   ← semantic / IDE API surface
        ↓
Stub tree (compact subset of PSI for declarations)
        ↓
Indexes: File-Based Indexes  |  Stub Indexes
```

### 2.1 Virtual File System

VFS encapsulates file access (`VirtualFile`), tracks modifications, and can associate persistent data with files. It keeps an **application-level persistent snapshot** of contents requested through the VFS API, refreshed asynchronously from disk (native file watchers when available). All VFS access goes through that snapshot.

- Source: [Virtual File System](https://plugins.jetbrains.com/docs/intellij/virtual-file-system.html)

### 2.2 Documents

A `Document` is the editable Unicode text typically corresponding to a virtual file’s contents. Documents are created when something needs text (in particular, **to build the PSI for a file**). They are weakly referenced from `VirtualFile`.

- Source: [Documents](https://plugins.jetbrains.com/docs/intellij/documents.html)

### 2.3 Lexer

The lexer breaks file contents into tokens (`Lexer`). The IDE invokes it for syntax highlighting, **building the syntax tree**, and **building the word index** used for Find Usages (`DefaultWordsScanner` / words scanner).

- Source: [Implementing Lexer](https://plugins.jetbrains.com/docs/intellij/implementing-lexer.html)

### 2.4 Parser → AST → PSI

Parsing is two-step:

1. **AST** — `ASTNode` instances map directly to text ranges; bottom nodes are lexer tokens; edits on the AST update the document.
2. **PSI** — built on the AST; `PsiElement` / `PsiFile` add semantics and language-specific APIs (`ParserDefinition.createElement` / `createFile`).

- Source: [Implementing Parser and PSI](https://plugins.jetbrains.com/docs/intellij/implementing-parser-and-psi.html)

PSI is the layer “responsible for parsing files and creating the syntactic and semantic code model.”

- Source: [Program Structure Interface (PSI)](https://plugins.jetbrains.com/docs/intellij/psi.html)

A `PsiFile` is the root of a language-specific hierarchy; PSI is **project-scoped** (unlike application-scoped Virtual Files / Documents). PSI files are created on demand via `LanguageParserDefinitions` / `ParserDefinition.createFile`.

- Source: [PSI Files](https://plugins.jetbrains.com/docs/intellij/psi-files.html)

PSI elements explore internal structure for inspections, intentions, etc. (`PsiElement`).

- Source: [PSI Elements](https://plugins.jetbrains.com/docs/intellij/psi-elements.html)

### 2.5 Stub trees

A **stub tree** is a **subset** of the PSI tree for a file, stored in a **compact serialized binary format**. The PSI for a file can be backed by the **AST** (after parsing) or by a **stub tree deserialized from disk**; switching is transparent. Stubs typically hold only nodes needed to resolve **externally visible declarations** (methods, fields, … — not local variables / statements). Accessing text or non-stub nodes forces switch from stub backing to full AST.

Each stub is a bean (name, modifiers, parent/children pointers). Data in the stub tree must depend **only on that file’s contents**.

- Source: [Stub Indexes](https://plugins.jetbrains.com/docs/intellij/stub-indexes.html) (Stub Trees section)

Performance guidance: prefer stubs over loading full AST for resolve/highlighting; ideally only open editors hold AST in memory.

- Source: [PSI Performance](https://plugins.jetbrains.com/docs/intellij/psi-performance.html) (“Avoid Using Many PSI Trees/Documents”)

### 2.6 Indexes (two kinds)

The indexing framework locates elements quickly (files containing a word, methods with a name, …). Two main types:

| Kind | Built over | Query returns |
|------|------------|---------------|
| **File-Based Indexes** | File content | Matching **files** (+ optional values) |
| **Stub Indexes** | Serialized stub trees | Matching **PSI elements** |

Custom language plugins typically use **stub indexes**.

- Source: [Indexing and PSI Stubs](https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html)

---

## 3. File-based indexes (MapReduce → files)

Architecture: **Map/Reduce**. Each index has a key type and a value type.

- **Key** — what you look up later (e.g. a word).
- **Value** — data associated with the key (e.g. context mask: code / string / comment); may be `Void` when you only need “which files”.

**Index time:** given file content → map of keys found in the file → values.  
**Query time:** give a key → list of files where it occurs (+ values).

Implementation: extend `FileBasedIndexExtension` (`com.intellij.fileBasedIndex`), provide `DataIndexer`, key/value serializers, input filter, name, version. Access via `FileBasedIndex` (`getContainingFiles`, `processValues`, `getAllKeys`, …). Index access is **restricted in dumb mode**. Indexed data must depend **only on the input file**, not external files.

Standard examples useful to plugins: **Word Index** (via `PsiSearchHelper`), **FilenameIndex**, **FileTypeIndex**.

- Source: [File-Based Indexes](https://plugins.jetbrains.com/docs/intellij/file-based-indexes.html)

**Gists** (`VirtualFileGist` / `PsiFileGist`): lazy per-file disk cache when full MapReduce aggregation / eager whole-project indexing is unnecessary.

- Source: [Indexing and PSI Stubs](https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html) (Gists)

Indexing implementation tips from the same page: prefer lexer / **light AST** (`LighterAST`) over full AST when building indexes; `LightStubBuilder` for stubs.

- Source: [Indexing and PSI Stubs](https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html) (Avoid Using AST)

---

## 4. Stub indexes (name → PSI declarations)

While building the stub tree, plugins can sink keys into stub indexes. Unlike file-based indexes, stub indexes **do not store custom values** — the value is always a **PSI element**. Keys are typically strings (e.g. class names).

Implementation: `AbstractStubIndex` / `StringStubIndexExtension`, registered in `com.intellij.stubIndex`. Populate via `IStubElementType.indexStub(IndexSink)`. Query: `getAllKeys` / `processAllKeys`, and **`StubIndex.getElements()`** for PSI elements matching a key in a scope (example cited: `JavaAnnotationIndex`).

- Source: [Stub Indexes](https://plugins.jetbrains.com/docs/intellij/stub-indexes.html) (Stub Indexes / Accessing Stub Indexes)

---

## 5. Dumb mode during indexing

Indexing can be lengthy and runs in the background. While indexes are incomplete, the IDE restricts features to those that do not need indexes (basic editing, VCS, …). Restriction is managed by **`DumbService`**. Illegal index access surfaces as **`IndexNotReadyException`**.

- **Dumb mode** — index access not allowed  
- **Smart mode** — indexes built and ready  

API: query mode; delay work until smart; mark extensions/actions `DumbAware` / `DumbAwareAction` when they can run without indexes.

- Source: [Indexing and PSI Stubs](https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html) (Dumb Mode)

File-based index docs restate: access restricted during dumb mode.

- Source: [File-Based Indexes](https://plugins.jetbrains.com/docs/intellij/file-based-indexes.html) (Accessing a File-Based Index)

Completion items that do not depend on indexes (e.g. keywords) can be marked dumb-aware.

- Source: [Code Completion](https://plugins.jetbrains.com/docs/intellij/code-completion.html)

---

## 6. How IDE features actually use indexes

### 6.1 Find Usages

Multi-step; language plugins participate via `FindUsagesProvider` + `PsiNamedElement` / `PsiReference`.

1. **Word index build:** for every file, `FindUsagesProvider.getWordsScanner()` (often `DefaultWordsScanner` + lexer token sets) feeds words + context (code / comments / literals) into the consumer — this is the file-level word index path also mentioned under lexer / file-based word index.
2. User invokes Find Usages on a `PsiNamedElement` (or reference resolving to one); search uses the text from `getName()`.
3. For every file that **contains the searched words** (index hit), the IDE **builds the PSI tree**, walks it, and checks identifiers as `PsiReference` resolving to the target (and optionally comments/literals by name equality).

So Find Usages is **index-filter then PSI resolve**, not “stub index returns usages” alone. Narrow `getUseScope()` (e.g. locals) reduces files parsed.

- Source: [Find Usages](https://plugins.jetbrains.com/docs/intellij/find-usages.html)  
- Supporting: [Implementing Lexer](https://plugins.jetbrains.com/docs/intellij/implementing-lexer.html) (word index context); [File-Based Indexes](https://plugins.jetbrains.com/docs/intellij/file-based-indexes.html) (Word Index / `PsiSearchHelper`)

References / resolve (prerequisite for find usages, rename, and a path into completion) use `PsiReference.resolve()` to `PsiNamedElement` declarations; cross-file lookup may use indexes such as `FilenameIndex.getFilesByName()`.

- Source: [References and Resolve](https://plugins.jetbrains.com/docs/intellij/references-and-resolve.html)

### 6.2 Go to Class / Go to Symbol

Plugins implement `ChooseByNameContributorEx` and register `gotoClassContributor` / `gotoSymbolContributor`.

- `processNames(...)` — feed **all names in scope** for the dialog filter. Docs: **“Using Indexing and PSI Stubs to obtain matching candidates is highly recommended”**.
- `processElementsWithName(...)` — feed `NavigationItem` / `PsiElement` destinations for the selected name.

That is the stub-index-shaped pattern: **name → candidate PSI elements**, then navigate.

- Source: [Go to Class and Go to Symbol](https://plugins.jetbrains.com/docs/intellij/go-to-class-and-go-to-symbol.html)

Platform overview also attributes “quick navigating to files, types, and symbols” to PSI + indexes.

- Source: [The IntelliJ Platform](https://plugins.jetbrains.com/docs/intellij/intellij-platform.html)

### 6.3 Code completion

Two mechanisms:

1. **Reference completion** — `PsiReference.getVariants()` (often same scope walk as resolve / `PsiScopeProcessor`), for basic completion.
2. **Contributor-based** — `CompletionContributor` + patterns / `CompletionProvider` for full control (keywords, etc.).

Index dependence is feature-specific: non-index data can be dumb-aware; name/symbol completion that walks the project typically waits for smart mode and/or queries stub/file indexes inside contributors (indexes themselves are the Lookup mechanism described above; completion docs point at references and contributors rather than a single index API).

- Source: [Code Completion](https://plugins.jetbrains.com/docs/intellij/code-completion.html)  
- Source: [References and Resolve](https://plugins.jetbrains.com/docs/intellij/references-and-resolve.html) (completion as consumer of resolve machinery)

### 6.4 Performance posture for indexes

PSI getters recompute a lot; `getText()` / `getNode()` / `getTextRange()` can force AST. Prefer stubs, custom indexes, or gists over loading many full trees/documents.

- Source: [PSI Performance](https://plugins.jetbrains.com/docs/intellij/psi-performance.html)

---

## 7. Where LSP fits (secondary layer)

| Aspect | Native Language API | LSP API |
|--------|---------------------|---------|
| Model | In-process PSI + stubs + indexes | External Language Server process |
| Role | Canonical custom-language path | “Added value,” not a replacement |
| Availability | Platform / open-source capable | Commercial IntelliJ-based IDEs (not IDEA OSS / Android Studio) |
| Indexing | File-Based + Stub Indexes in the IDE | Server-side analysis; IDE consumes protocol results |
| Examples of features wired via LSP | — | Completion, definition, references, diagnostics, rename, symbols, … (versioned feature list) |

Server startup: plugin ensures a client/server descriptor and supplies `createCommandLine()` (e.g. StdIO). Status bar monitors Language Services. Logs under `#com.intellij.platform.lsp`.

- Source: [Language Server Protocol (LSP)](https://plugins.jetbrains.com/docs/intellij/language-server-protocol.html)

Find Usages / completion / go-to via LSP use protocol methods (e.g. `textDocument/references` from 2024.2, `textDocument/completion` / `textDocument/definition` from 2023.2, `workspace/symbol` / `textDocument/documentSymbol` from 2025.3) rather than `StubIndex` / word index.

- Source: [Language Server Protocol (LSP)](https://plugins.jetbrains.com/docs/intellij/language-server-protocol.html) (Supported Features)

---

## 8. Shared project indexes (distribution, not a third index type)

Separate from File-Based vs Stub: **shared indexes** are pre-built index artifacts (JDK and/or project) generated once and reused so later machines avoid full local reanalysis. The Plugin SDK indexing overview points at shared project indexes for bigger projects; product help describes download into the IDE system directory and merge with local indexing for the remainder.

- Source: [Indexing and PSI Stubs](https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html) (Shared Project Indexes)  
- Source: [Shared indexes (IntelliJ IDEA Help)](https://www.jetbrains.com/help/idea/shared-indexes.html)

---

## 9. Sources consulted

Primary Plugin SDK / Help pages used for claims above:

1. https://plugins.jetbrains.com/docs/intellij/intellij-platform.html  
2. https://plugins.jetbrains.com/docs/intellij/virtual-file-system.html  
3. https://plugins.jetbrains.com/docs/intellij/documents.html  
4. https://plugins.jetbrains.com/docs/intellij/implementing-lexer.html  
5. https://plugins.jetbrains.com/docs/intellij/implementing-parser-and-psi.html  
6. https://plugins.jetbrains.com/docs/intellij/psi.html  
7. https://plugins.jetbrains.com/docs/intellij/psi-files.html  
8. https://plugins.jetbrains.com/docs/intellij/psi-elements.html  
9. https://plugins.jetbrains.com/docs/intellij/psi-performance.html  
10. https://plugins.jetbrains.com/docs/intellij/indexing-and-psi-stubs.html  
11. https://plugins.jetbrains.com/docs/intellij/file-based-indexes.html  
12. https://plugins.jetbrains.com/docs/intellij/stub-indexes.html  
13. https://plugins.jetbrains.com/docs/intellij/find-usages.html  
14. https://plugins.jetbrains.com/docs/intellij/references-and-resolve.html  
15. https://plugins.jetbrains.com/docs/intellij/go-to-class-and-go-to-symbol.html  
16. https://plugins.jetbrains.com/docs/intellij/code-completion.html  
17. https://plugins.jetbrains.com/docs/intellij/custom-language-support.html  
18. https://plugins.jetbrains.com/docs/intellij/language-server-protocol.html  
19. https://www.jetbrains.com/help/idea/shared-indexes.html  

**Not used:** `intellij-community` source (no local clone). Secondary blog posts / third-party explainers intentionally omitted.

---

## 10. One-paragraph mental model

IntelliJ keeps project text in the **VFS/Document** layer, **lexes and parses** into **AST**, wraps that as **PSI**, and persists a declaration-oriented **stub** subset on disk. Background **indexing** builds MapReduce **file-based** maps (key → files) and **stub indexes** (key → PSI elements). While that runs, **dumb mode** blocks index-dependent features. **Find Usages** uses the **word index** to pick candidate files, then PSI reference resolve; **Go to Class/Symbol** is steered toward stub/index name lookups; **completion** uses reference variants and/or contributors (optionally indexes). **LSP** is a commercial-plugin bridge to an **out-of-process** server with its own analysis — layered on top of, not instead of, PSI indexing for the platform’s own languages.
