---
repo: dani-garcia/vaultwarden
url: https://github.com/dani-garcia/vaultwarden
clone_path: research/2026-09-30-arch-perf-explore/clones/vaultwarden
sha: 061694d0cb3bbf5d4c7e920c892824f0020cff83
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# vaultwarden — arch/perf craft note

## Method

Shallow clone + codegraph. Explored `main` / `launch_rocket` / `DbConn` / cipher sync.

## 1. Boundary

Rocket HTTP API compatible with Bitwarden clients. Entry: `main` → DB pool → `launch_rocket` (`src/main.rs:563`). Handlers take `DbConn` + `Headers` via rockets request guards.

## 2. Hot path

Request → auth Headers → handler → `DbConn` (semaphore + diesel pool, `db/mod.rs:235-251`) → model ops → optional `Notify` push (`send_cipher_update` / batch `SyncCiphers` on multi-move, `ciphers.rs:1662-1674`).

## 3. Seams

**Deep:** `db/models` + diesel queries. **Deep:** cipher/org access policy. **Glue:** Rocket routes (`api/core`, `api/admin`); web-vault static check at boot.

## 4. Concurrency

Async Rocket; `DbConn` wraps pooled conn + **OwnedSemaphorePermit** so concurrent DB work is explicitly capped (`database_timeout`). `run_blocking` for sync diesel get.

## 5. Structures & algos

JWT issuers per purpose (`auth.rs`); cipher sync data structures; favorites/archives as side tables; TODO noted for N+1 on bulk move (`ciphers.rs:1651`).

## 6. Leverage

Rocket + diesel; rustls; Bitwarden protocol compatibility as the product boundary.

## 7. Steal

**Reuse:** Bound DB concurrency with a semaphore *outside* the pool acquire (Pass1 C4). Batch notify on multi-item ops instead of N pushes.  
**Avoid:** Unbounded `pool.get` under request storms; per-item push storms on bulk edits.

## Gaps / open

WebSocket/push transport details; SSO path only noted.
