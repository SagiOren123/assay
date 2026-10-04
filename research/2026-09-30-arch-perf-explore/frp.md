---
repo: fatedier/frp
url: https://github.com/fatedier/frp
clone_path: research/2026-09-30-arch-perf-explore/clones/frp
sha: d20a232996007dfe6ab425abc0a39a3ae9a0889b
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# frp — arch/perf craft note

## Method

Shallow clone + codegraph. Explored client proxy work-conn path and server `Control.GetWorkConn`.

## 1. Boundary

`frpc` / `frps` CLIs → `startService` (`cmd/frpc/sub/proxy.go:138`) / server control admit. Runtime: client registers proxies; server accepts user conns.

## 2. Hot path

User hits frps → `Control.GetWorkConn` pulls/requests a pooled work connection (`server/control.go:595-636`) → `StartWorkConn` → client `BaseProxy.InWorkConn` → `HandleTCPWorkConnection` (`client/proxy/proxy.go:170`) wraps (encrypt/compress) and `libnet.Dial` to local service, then joins streams.

## 3. Seams

**Deep:** `client/proxy` / `server/proxy` + msg transport. **Deep:** `Control` lifecycle/state machine. **Glue:** cobra cmd + config v1 Completers/validators.

## 4. Concurrency

Goroutines per control worker, heartbeat, and work connections. Work-conn **channel pool** with timeout (`GetWorkConn` select/default + `UserConnTimeout`). Lifecycle mutex on control state transitions (`admit`/`Start`).

## 5. Structures & algos

Work-connection pool (`workConnCh`); proxy factory registry; message dispatcher handlers; rate limiter on base proxy; optional plugin short-circuit before local dial.

## 6. Leverage

Go net + optional QUIC/KCP (xtcp); encryption/compression wrappers on work conn; recycle callbacks for compressed streams.

## 7. Steal

**Reuse:** Pool expensive reverse tunnels and replenish asynchronously (`GetWorkConn` request-on-empty + replace). Ties to Pass1 C4 (bounded resources under load).  
**Avoid:** Dialing a fresh control/work path per user connection without pooling.

## Gaps / open

UDP/XTCP NAT hole path only noted; metrics plugin path not traced.
