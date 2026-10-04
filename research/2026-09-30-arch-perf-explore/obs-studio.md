---
repo: obsproject/obs-studio
url: https://github.com/obsproject/obs-studio
clone_path: research/2026-09-30-arch-perf-explore/clones/obs-studio
sha: 2a4dfeb
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# obs-studio — arch/perf craft note

## Method

**Scope:** output ↔ video encoder wiring + mux handoff — not full UI/scene graph. Shallow + codegraph (1731 files).

## 1. Boundary

`obs_output_set_video_encoder` / `get_video_encoder` (`obs-output.c:1067-1134`) bind encoders to outputs. Encoded vs raw flagged (`OBS_OUTPUT_ENCODED`). Plugins (ffmpeg mux, VT) pull encoder from output.

## 2. Hot path

video_t frames → encoder (plugin) → packets → output/muxer (`ffmpeg_mux` builds CLI to ffmpeg-mux helper, `obs-ffmpeg-mux.c:267+`). Pause coordinates encoder pause mutexes + closest video timestamp (`obs_encoded_output_pause`).

## 3. Seams

**Deep:** `libobs` output/encoder/video-io. **Glue:** frontend Simple/AdvancedOutput; encoder plugins (x264, NVENC, VT). Multi-track video index `MAX_OUTPUT_VIDEO_ENCODERS`.

## 4. Concurrency

pthread mutexes on encoder pause; signal handlers for start/stop; encoder_refs on shared GPU mixes (`maybe_clear_encoder_core_video_mix`). Cannot swap video_t while encoder active (`obs-encoder.c:1195-1200`).

## 5. Structures & algos

Encoder groups; caption tracks per video encoder index; frame_rate_divisor overrides; preferred scaled size on default encoder index.

## 6. Leverage

Plugin ABI for encoders/outputs; optional external mux process; OS codecs (VideoToolbox) as plugins.

## 7. Steal

**Reuse:** Encode service separate from output transport (rustdesk-like C5). Refuse mid-flight encoder rebind (fail closed).  
**Avoid:** Mutating encoder graph while active; treating raw and encoded outputs as the same API without flag checks.

## Gaps / open

Actual `encode` callback / GPU rescale mix only partially seen; audio mixer path skimmed.
