# Campaign status

States: `todo` → `cloning` → `indexing` → `writing` → `done` | `blocked` | `partial`

Defer/megas **complete** (scoped: one subsystem per repo, same 7Q). Promoted → [`custom/reference/arch-perf-patterns.md`](../2026-09-30-arch-perf-patterns/arch-perf-patterns.md) (C1–C10).

## Pass1 (complete)

| dir | state | note | notes |
|-----|-------|------|-------|
| ripgrep | done | ripgrep.md | sha 3fce3b5 |
| fzf | done | fzf.md | sha b1be3a8 |
| scrcpy | done | scrcpy.md | sha 19c1261 |
| uv | done | uv.md | sha 06fdf0c |
| alacritty | done | alacritty.md | sha d692748 |
| caddy | done | caddy.md | sha 5ee9a2d |
| redis | done | redis.md | sha b540ca4 |
| llama.cpp | done | llama.cpp.md | sha ca2e203 |

## Pass2 (complete)

Order: smaller/clear first; large runtimes/editors last with disk gate. All 19 notes written.

| dir | state | note | notes |
|-----|-------|------|-------|
| whisper.cpp | done | whisper.cpp.md | sha 6e4ab85 |
| imgui | done | imgui.md | sha 46ff5a7 |
| frp | done | frp.md | sha d20a232 |
| gin | done | gin.md | sha 43fe48e |
| Pake | done | Pake.md | sha c936f02 |
| vaultwarden | done | vaultwarden.md | sha 061694d |
| lazygit | done | lazygit.md | sha ff375b1 |
| hugo | done | hugo.md | sha ec69d0e |
| syncthing | done | syncthing.md | sha 05b6704 |
| tesseract | done | tesseract.md | sha db20f32 |
| ImHex | done | ImHex.md | sha f2d432d |
| ollama | done | ollama.md | sha 1abe35e |
| gpt4all | done | gpt4all.md | sha b666d16 |
| tauri | done | tauri.md | sha f040897 |
| rustdesk | done | rustdesk.md | sha a7f2260 |
| netdata | done | netdata.md | sha 92774df |
| deno | done | deno.md | sha 1b48a20 |
| bun | done | bun.md | sha bf42a52 |
| zed | done | zed.md | sha 15dc0e9 |

## Defer (complete)

Same 7Q + cites; **scope one subsystem** in Method (mega surfaces). Order: finishable-first; true megas last + disk gate.

| dir | state | note | scope / notes |
|-----|-------|------|---------------|
| protobuf | done | protobuf.md | sha 4e9f1c4; serialize/parse |
| git | done | git.md | sha a018953; pack/index |
| terminal | done | terminal.md | sha 4e2b8bd; paint thread |
| obs-studio | done | obs-studio.md | sha 2a4dfeb; output↔encoder |
| opencv | done | opencv.md | sha 70fd477; Mat/filter2D |
| bitcoin | done | bitcoin.md | sha e0f16ef; msgproc |
| PowerToys | done | PowerToys.md | sha 66ac051; FancyZones |
| FFmpeg | done | FFmpeg.md | sha 6ae491a; send/receive |
| codex | done | codex.md | sha 7219fd7; tool/turn |
| warp | done | warp.md | sha 7cef787; PTY→block paint |
| ragflow | done | ragflow.md | sha 9766c8c; retrieve/embed |
| TypeScript | done | TypeScript.md | sha 9adc871f; binder+checker |
| electron | done | electron.md | sha bc8e748; process/IPC |
| react-native | done | react-native.md | sha 245bbfa; Fabric mount |
| Ladybird | done | Ladybird.md | sha 3979c7f9; parse→layout→paint |
| godot | done | godot.md | sha cd9c5d5; Main::iteration frame |
| tensorflow | done | tensorflow.md | sha 6072d1fb; eager/executor |
| kubernetes | done | kubernetes.md | sha feb5375e; ScheduleOne cycle |
| go | done | go.md | sha f51739cf; G/M/P schedule |
| rust | done | rust.md | sha 78ae589ad; query/incr |
| linux | done | linux.md | sha 551c722f4; CFS/EEVDF |
