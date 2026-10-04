---
repo: rustdesk/rustdesk
url: https://github.com/rustdesk/rustdesk
clone_path: research/2026-09-30-arch-perf-explore/clones/rustdesk
sha: a7f2260
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# rustdesk — arch/perf craft note

## Method

Shallow clone + codegraph (530 files). Explored `start_server` / ServiceTmpl / Connection.

## 1. Boundary

Host `start_server` (`src/server.rs:649+`) — IPC + RendezvousMediator + media services. Peer sessions are `Connection` objects subscribed to named `Service`s (video/audio/input/clipboard).

## 2. Hot path

Authorize connection → subscribe to video/input services (`Service::on_subscribe`) → capturer/encoder produces frames → `send_video_frame_shared` fans out `Arc<Message>` to subscribers (`service.rs:231-242`) → stream to peer. Input path reverse via `tx_input`.

## 3. Seams

**Deep:** `scrap` capture/hwcodec; video_service / audio_service. **Deep:** Connection state machine (auth, permissions, file transfer). **Glue:** Flutter UI + platform IPC (`ipc::start`).

## 4. Concurrency

Tokio for networking/IPC; per-service OS threads (`JoinHandle` in ServiceInner); RwLock around subscriber maps; hibernate when no subscribers (`HIBERNATE_TIMEOUT`).

## 5. Structures & algos

Service registry `HashMap<name, Box<dyn Service>>`; snapshot-on-subscribe for late joiners (`need_snapshot` / `new_subscribes`); shared Arc messages for fan-out.

## 6. Leverage

scrap + optional hwcodec; rendezvous for NAT; Flutter for UI; uinput/Wayland platform adapters.

## 7. Steal

**Reuse:** Pub/sub Service with Arc fan-out and hibernate-when-idle (Pass1 C4/C5). Separate capture/encode service from connection auth.  
**Avoid:** Encoding once per subscriber; keeping capturer hot with zero viewers.

## Gaps / open

Exact video encode pipeline / bitrate adapt not opened; relay path skimmed.
