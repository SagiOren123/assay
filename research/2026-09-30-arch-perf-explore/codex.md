---
repo: openai/codex
url: https://github.com/openai/codex
clone_path: research/2026-09-30-arch-perf-explore/clones/codex
sha: 7219fd7
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# codex — arch/perf craft note

## Method

**Scope:** tool-call / turn-item pipeline (`ToolCall`, `ThreadItem`, executed-tool recorder) — not full product UI. Shallow + codegraph.

## 1. Boundary

Turns accumulate `ThreadItem` variants (messages, CommandExecution, McpToolCall, …) (`item.rs:236`). Tools receive `ToolCall` with emitter + payload (`tool_call.rs:132`).

## 2. Hot path

Model emits tool call → handler `handle`/`handle_call` → optional `TurnItemEmitter::emit_started/completed` → record in `ExecutedToolCalls` → function output item back into thread. Extensions publish `ExtensionTurnItem` without Core inspecting payloads (`:66-71`).

## 3. Seams

**Deep:** core tools + executed_tool_calls retention. **Glue:** app-server protocol / TUI. Importer uses semaphores for session migration (`session_importer.rs:92-93`).

## 4. Concurrency

Tokio async; Mutex on recorder state; Semaphore(1) for import/checkpoint; spawn_blocking for CPU prep (`:373`).

## 5. Structures & algos

Tagged ThreadItem enum; truncation_policy / response_byte_budget on tools; retained tool-call metadata with byte accounting.

## 6. Leverage

Rust enum protocol + TS schema gen; extension emitter seam so plugins don’t mutate foreign items.

## 7. Steal

**Reuse:** Typed turn items + host-owned emitter (Pass1 C2 seams). Bound tool response bytes. Serialize import with a permit.  
**Avoid:** Letting extensions mutate other extensions’ items; unbounded retained tool metadata.

## Gaps / open

Main agent scheduling loop / model client not fully traced this pass.
