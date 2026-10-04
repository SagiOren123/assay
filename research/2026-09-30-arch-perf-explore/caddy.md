---
repo: caddyserver/caddy
url: https://github.com/caddyserver/caddy
clone_path: research/2026-09-30-arch-perf-explore/clones/caddy
sha: 5ee9a2d424dc37ea20911026b7bf876de8f122a8
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# caddy — arch/perf craft note

## Method

Shallow clone + `codegraph init` (376 files). Explored module system, `cmdRun`, `ServeHTTP`, route compile via codegraph.

## 1. Boundary

`cmd/caddy/main.go:40` → `caddycmd.Main()` (`cmd/main.go:66`) → `cmdRun` (`cmd/commandfuncs.go:188`) loads config (`LoadConfig` / resume) and calls `caddy.Load(config, true)` (`:283`). HTTP requests enter `caddyhttp.Server.ServeHTTP` (`modules/caddyhttp/server.go:551`).

## 2. Hot path

Request → `ServeHTTP` (timeouts/idle wrappers `:586-608`) → compiled route handler chain → middleware handlers → terminal handler (e.g. `FileServer`). Routes are **compiled once**: `Route.Compile` / `wrapMiddleware` (`routes.go:182`, `:190`, `:331`) builds nested `Handler` closures so the hot path is a function call chain, not reflective module lookup per request.

## 3. Seams

**Deep:** Module registry (`Module` / `Provisioner` in `modules.go:54-60`, `:296`) and `Context.loadModuleMap` (`context.go:335`) — config-time loading.

**Deep:** HTTP server + route compilation (`Server`, `Route`).

**Glue:** `cmd` + config adapters (Caddyfile → JSON modules). Standard module import side-effect registration (`modules/standard` blank import in `cmd/caddy/main.go:37`).

## 4. Concurrency

Go `net/http` server goroutines per connection (std model). Module provisioning at load time; request path is mostly lock-light handler calls. Idle read/write deadlines wrapped per request (`IdleTimeoutReader`/`Writer` in `ServeHTTP`). Signals trapped at startup (`TrapSignals` in `cmdRun`).

## 5. Structures & algos

- **Module map** — `map[string]json.RawMessage` loaded into `map[string]any` modules (`loadModuleMap`).
- **Middleware onion** — `wrapMiddleware` turns `MiddlewareHandler` into `Middleware` so `Compile` nests `next` handlers (`routes.go:328+`).
- **Route list** with matchers compiled ahead of serve.

## 6. Leverage

**Go interfaces + init-time registration** for plugins without a central switch. **Compile-time closure chaining** so per-request cost is direct calls. **JSON module objects** (`JSONModuleObject`) for config portability. Stdlib HTTP server for accept/loop.

## 7. Steal

**Reuse:** Provision/compile plugins at config load; keep request path as a prebuilt handler chain (`Route.Compile` + `wrapMiddleware`). Steal for agent HTTP/tool routers that currently reflect every call.

**Avoid:** Looking up module names from a map on every request — Caddy resolves names when loading config (`LoadModuleByID`), not in `ServeHTTP`.

## Gaps / open

- TLS automation / certificate management path not explored.
- Exact matcher specificity algorithm only referenced from httptype helpers.
- HTTP/3 / QUIC listeners not traced.
