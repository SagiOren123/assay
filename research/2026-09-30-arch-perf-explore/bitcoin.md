---
repo: bitcoin/bitcoin
url: https://github.com/bitcoin/bitcoin
clone_path: research/2026-09-30-arch-perf-explore/clones/bitcoin
sha: e0f16ef
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# bitcoin — arch/perf craft note

## Method

**Scope:** `ThreadMessageHandler` / `ProcessMessages` / `ProcessGetData` — not consensus validation. Shallow + codegraph.

## 1. Boundary

`CConnman::ThreadMessageHandler` (`net.cpp:3219`) under `g_msgproc_mutex` polls peers → `PeerManagerImpl::ProcessMessages` (`net_processing.cpp:5422`).

## 2. Hot path

Shuffle peer snapshot → per peer: drain getdata queue (`ProcessGetData`: batch TX, **one BLOCK per call**, `:2772-2805`) → orphan reconsider → `PollMessage` → `ProcessMessage`. Send path via `SendMessages`. Idle wait ≤100ms (`:3252-3256`).

## 3. Seams

**Deep:** net_processing peer state + mempool/chain lookups. **Glue:** CConnman sockets/transport. Msgproc mutex serializes application-level message handling.

## 4. Concurrency

Single msgproc thread (mutex); IO threads separate; `fPauseSend` backpressure; interrupt flag. Randomized peer order vs consecutive-connection attacks (`:3230-3233`).

## 5. Structures & algos

getdata request deque; NOTFOUND batching; block vs tx processing asymmetry (CPU disclosure fix comment `:2808-2810`); NodesSnapshot shuffle.

## 6. Leverage

Explicit backpressure on send buffer; interruptible processing; connection-type gates (block-relay-only skips tx getdata).

## 7. Steal

**Reuse:** Bound expensive work per wake (one block getdata) + queue erase progress (Pass1 C1/C4). Shuffle fair scheduling under a global processing lock.  
**Avoid:** Processing all queued blocks in one spin; ignoring pause/send buffer fullness.

## Gaps / open

Validation/script threads and IBD IBD download logic not scoped.
