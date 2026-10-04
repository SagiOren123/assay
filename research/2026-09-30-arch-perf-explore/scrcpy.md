---
repo: Genymobile/scrcpy
url: https://github.com/Genymobile/scrcpy
clone_path: research/2026-09-30-arch-perf-explore/clones/scrcpy
sha: 19c1261d2e2cbf2b5e6a71a8b64cc1dd3ede06ac
indexed: codegraph
index_state: complete
wall_clock_min: 25
status: complete
---

# scrcpy — arch/perf craft note

## Method

Shallow clone + `codegraph init` (284 files, index up to date). Mixed C client (`app/`) + Java device server (`server/`). Explored via codegraph + targeted reads of `frame_buffer.c`, `demuxer.c`, `scrcpy.c`, `video_regulator.c`, `screen.c`.

## 1. Boundary

**Client:** `main_scrcpy` (`app/src/main.c:28`) parses CLI (`scrcpy_parse_args`) then enters `scrcpy()` orchestration in `app/src/scrcpy.c`.

**Device:** `Server.main` (`server/.../Server.java:212`) → `internalMain` / `scrcpy(Options)` starts capture/encode and opens sockets back to the client.

Work enters as ADB-pushed server + local SDL client; media enters the client as raw sockets demuxed by `sc_demuxer`.

## 2. Hot path

Device encode → `Streamer.writePacket` (`Streamer.java:68`) writes 12-byte frame meta + MediaCodec bytes over the FD.

Client: `sc_demuxer_start` (`scrcpy.c:836`) thread reads socket → packet source sinks → `sc_decoder` (FFmpeg) → frame sinks. For display: decoder → (optional `sc_video_regulator`) → `sc_screen_frame_sink_push` (`screen.c:452`) → single-slot `sc_frame_buffer_push` → UI thread consumes on `SC_EVENT_NEW_FRAME` (`screen.c:979` consume path).

First-frame / buffering: regulator can push ASAP when `first_frame_asap && clock.range == 1` (`video_regulator.c:216-218`), else queue and wait on PTS via `sc_clock_to_system_time` (`:74-75`).

## 3. Seams

**Deep (device):** capture/encode + `Streamer` protocol; control channel (`Controller.control`, `DeviceMessageSender` with bounded queue).

**Deep (client):** `sc_demuxer` / `sc_decoder` / `sc_frame_buffer` / `sc_clock` — media pipeline without UI policy.

**Glue:** `scrcpy.c` wires demuxer → decoder → regulator/screen/recorder/v4l2 via `sc_packet_source_add_sink` / `sc_frame_source_add_sink` (`scrcpy.c:533-559`). SDL event loop is the presentation glue.

## 4. Concurrency

Client uses SDL threads wrapped as `sc_thread` (`app/src/util/thread.h:20-44`); demuxers run on their own threads (`sc_demuxer_start`). Screen protects `sc_frame_buffer` with a mutex (`screen.c:452-455`). Device control sender is a dedicated Java thread with `ArrayBlockingQueue<>(16)` that **drops** on overflow (`DeviceMessageSender.java:14-23`). Non-recursive mutex asserts in debug (`thread.c:86-88`).

## 5. Structures & algos

- **Single-slot frame buffer** — `pending_frame` + `tmp_frame`; push swaps refs and marks unconsumed (`frame_buffer.c:88-143`). If a frame was already pending, screen counts a **skipped frame** and does not post another event (`screen.c:452-461`) — latest-wins latency policy.
- **12-byte packet header** with PTS + config/keyframe flags packed in high bits (`demuxer.c:165-170`, header comments `:227-250`).
- **`sc_clock`** maps device PTS to system time for optional buffering (`video_regulator.c:213`).
- **Bounded control queue** (capacity 16) with drop-on-full (`DeviceMessageSender.java:14-23`).

## 6. Leverage

**FFmpeg `AVFrame` refcounting** — `av_frame_ref` / `av_frame_move_ref` for zero-copy handoff between producer and UI (`frame_buffer.c:127-152`).

**ADB + localhost sockets** as the IPC fabric; MediaCodec on device, libavcodec on host — OS/process boundary instead of in-process shared memory.

**SDL** for cross-platform window/input/threads (`sc_thread_create` → `SDL_CreateThread`).

**CLOCK_MONOTONIC** via `clock_gettime` for ticks (`util/tick.c`).

## 7. Steal

**Reuse:** Latest-wins single-slot buffer between producer and UI (`sc_frame_buffer_push` + skip accounting in `screen.c:452-461`). Perfect for live previews / agent screen streams where stale frames are worse than drops.

**Avoid:** Unbounded queues between capture and display — scrcpy deliberately skips; a growing queue would add latency under load. Contrast with control path which bounds and drops messages (`DeviceMessageSender`).

## Gaps / open

- Exact MediaCodec encoder configuration / bitrate latency knobs on the Java side not fully traced.
- Audio path (`audio_regulator` / player) only noted, not deep-dived.
- OTG/USB alternate transport (`HAVE_USB`) not explored.
