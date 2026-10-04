---
repo: syncthing/syncthing
url: https://github.com/syncthing/syncthing
clone_path: research/2026-09-30-arch-perf-explore/clones/syncthing
sha: 05b6704ef5080b8013c690b83b831d0dbedca5a0
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# syncthing — arch/perf craft note

## Method

Shallow clone + codegraph. Explored protocol Model / folder Serve-pull / API Serve.

## 1. Boundary

`cmd/syncthing` kong CLI → model service + connections + REST GUI (`lib/api`). Peer protocol: `Model` Index/Request/ClusterConfig (`lib/protocol/protocol.go:84-97`).

## 2. Hot path

ClusterConfig negotiate folders → Index/IndexUpdate exchange → folder `Serve` loop → `pull` (`folder.go`) fetches blocks via Request → write/verify. Encryption wrapper decrypts index before model (`encryption.go:61-68`).

## 3. Seams

**Deep:** `lib/model` (folder pullers, index handlers). **Deep:** `lib/protocol` wire + crypto. **Glue:** REST/API + static GUI; discovery/relay services.

## 4. Concurrency

Per-folder Serve goroutines; connection mux; index send mutex (`idxMut`). API http.Server with middleware stack (CSRF/auth/CORS).

## 5. Structures & algos

Block-index reconcile; puller interface (send-only vs send-receive); NFC path normalization on wire (`wireformat.go`); folder intro/deintro from ClusterConfig.

## 6. Leverage

Custom BEP protocol over TLS; optional encrypted folders; embedded GUI assets.

## 7. Steal

**Reuse:** Protocol adapter layers (wire-format → encryption → model) each doing one job (Pass1 C2). Folder-as-actor with pull scheduling.  
**Avoid:** Mixing path normalization / crypto / business model in one hop.

## Gaps / open

Block puller internals and DB schema not deep-dived; NAT/relay path noted only.
