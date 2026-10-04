---
repo: FFmpeg/FFmpeg
url: https://github.com/FFmpeg/FFmpeg
clone_path: research/2026-09-30-arch-perf-explore/clones/FFmpeg
sha: 6ae491a
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# FFmpeg — arch/perf craft note

## Method

**Scope:** libavcodec send/receive API (`avcodec_send_*` / `receive_*`) — not all demuxers. Shallow + codegraph.

## 1. Boundary

Decode: `avcodec_send_packet` (`decode.c:734`) → `avcodec_receive_frame`. Encode: `avcodec_send_frame` / `avcodec_receive_packet` (`encode.c:545+`).

## 2. Hot path

Send refs input into one `buffer_pkt`/`buffer_frame`; returns `EAGAIN` if still full (`:749-751`, `:556-557`). Receive pulls buffered output or calls codec/thread path (`decode_receive_frame_internal` / frame threads). NULL packet/frame starts draining (`draining_started` / `draining`).

## 3. Seams

**Deep:** per-codec FFCodec callbacks + hwaccel. **Glue:** AVCodecContext + AVCodecInternal buffers. Open allocates separate decode vs encode internal (`avcodec_open2`).

## 4. Concurrency

Optional `FF_THREAD_FRAME` / slice threads; frame-thread encoder path. API itself is typically one thread per context; EAGAIN coordinates producer/consumer.

## 5. Structures & algos

Single-slot input buffer; drain EOF semantics; FrameDecodeData post_process hooks; packet refcounting (`av_packet_ref`).

## 6. Leverage

Decoupled send/receive (vs old decode API); hwaccel post-process; audio last-frame padding rules.

## 7. Steal

**Reuse:** Explicit EAGAIN + single outstanding buffer (Pass1 C4). Separate open/close lifecycle from hot send/receive.  
**Avoid:** Blocking decode that mixes “feed” and “pull” without backpressure; ignoring drain EOF.

## Gaps / open

Specific codec (h264) internals / SIMD not opened.
