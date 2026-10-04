# Repos to explore — design / arch / perf

Working campaign home: [`README.md`](README.md)

Craft harvest (architecture + performance), not catalog Verdict notes. Phase gates: do not start Pass1 dives, Pass2, Defer/megas, or synthesis without explicit OK. Megas are inventory-only under Defer.

Tier rules: **Pass1** calibration mid-size; **Pass2** finishable after method proven; **Defer** mega / huge surface; **Drop** listicle / teaching / already-trialled tool / no transferable arch-perf craft for this campaign. `codegraph` is Drop as study target; still required as indexer.

Every row from the original URL dump appears exactly once.

## Pass1 (8)

| owner/name | clone dir | URL | Read for |
|------------|-----------|-----|----------|
| BurntSushi/ripgrep | ripgrep | https://github.com/BurntSushi/ripgrep | parallel walk, ignore rules, mmap |
| junegunn/fzf | fzf | https://github.com/junegunn/fzf | fuzzy algo + interactive CLI |
| Genymobile/scrcpy | scrcpy | https://github.com/Genymobile/scrcpy | protocol + low-latency path |
| astral-sh/uv | uv | https://github.com/astral-sh/uv | Rust tooling parallelism / packaging hot path |
| alacritty/alacritty | alacritty | https://github.com/alacritty/alacritty | GPU terminal / Rust perf |
| caddyserver/caddy | caddy | https://github.com/caddyserver/caddy | modular Go server seams |
| redis/redis | redis | https://github.com/redis/redis | event loop + core structures |
| ggml-org/llama.cpp | llama.cpp | https://github.com/ggml-org/llama.cpp | inference runtime / memory layout |

## Pass2 (19)

| owner/name | clone dir | URL | Read for |
|------------|-----------|-----|----------|
| ggml-org/whisper.cpp | whisper.cpp | https://github.com/ggml-org/whisper.cpp | audio runtime; sibling to llama.cpp |
| ocornut/imgui | imgui | https://github.com/ocornut/imgui | immediate-mode UI architecture |
| dani-garcia/vaultwarden | vaultwarden | https://github.com/dani-garcia/vaultwarden | Rust service rewrite seams |
| syncthing/syncthing | syncthing | https://github.com/syncthing/syncthing | P2P sync / conflict |
| fatedier/frp | frp | https://github.com/fatedier/frp | reverse proxy / tunnel |
| jesseduffield/lazygit | lazygit | https://github.com/jesseduffield/lazygit | TUI app structure |
| gohugoio/hugo | hugo | https://github.com/gohugoio/hugo | static site pipeline |
| gin-gonic/gin | gin | https://github.com/gin-gonic/gin | Go HTTP framework seams |
| netdata/netdata | netdata | https://github.com/netdata/netdata | collectors / streaming metrics |
| WerWolv/ImHex | ImHex | https://github.com/WerWolv/ImHex | hex editor / pattern language |
| tesseract-ocr/tesseract | tesseract | https://github.com/tesseract-ocr/tesseract | OCR pipeline |
| tauri-apps/tauri | tauri | https://github.com/tauri-apps/tauri | desktop shell vs webview |
| denoland/deno | deno | https://github.com/denoland/deno | runtime / permissions |
| oven-sh/bun | bun | https://github.com/oven-sh/bun | runtime / tooling perf |
| zed-industries/zed | zed | https://github.com/zed-industries/zed | editor architecture |
| rustdesk/rustdesk | rustdesk | https://github.com/rustdesk/rustdesk | remote desktop protocol path |
| ollama/ollama | ollama | https://github.com/ollama/ollama | local model serve path |
| tw93/Pake | Pake | https://github.com/tw93/Pake | thin native wrappers around web |
| nomic-ai/gpt4all | gpt4all | https://github.com/nomic-ai/gpt4all | local LLM app / runtime glue |

## Defer (21)

Megas / huge product surfaces — do not open without an explicit phase-gate OK.

| owner/name | URL | Why deferred |
|------------|-----|--------------|
| torvalds/linux | https://github.com/torvalds/linux | mega kernel |
| microsoft/PowerToys | https://github.com/microsoft/PowerToys | large desktop product surface |
| openai/codex | https://github.com/openai/codex | large agent product surface |
| rust-lang/rust | https://github.com/rust-lang/rust | mega compiler/toolchain |
| obsproject/obs-studio | https://github.com/obsproject/obs-studio | large media product |
| warpdotdev/warp | https://github.com/warpdotdev/warp | large terminal product |
| FFmpeg/FFmpeg | https://github.com/FFmpeg/FFmpeg | mega media stack |
| git/git | https://github.com/git/git | large VCS core |
| golang/go | https://github.com/golang/go | mega language runtime |
| kubernetes/kubernetes | https://github.com/kubernetes/kubernetes | mega orchestrator |
| infiniflow/ragflow | https://github.com/infiniflow/ragflow | large RAG product |
| microsoft/TypeScript | https://github.com/microsoft/TypeScript | mega language toolchain |
| tensorflow/tensorflow | https://github.com/tensorflow/tensorflow | mega ML framework |
| react/react-native | https://github.com/react/react-native | large mobile framework |
| electron/electron | https://github.com/electron/electron | large desktop shell |
| godotengine/godot | https://github.com/godotengine/godot | mega game engine |
| microsoft/terminal | https://github.com/microsoft/terminal | large terminal product |
| opencv/opencv | https://github.com/opencv/opencv | mega CV library |
| bitcoin/bitcoin | https://github.com/bitcoin/bitcoin | large consensus/node stack |
| protocolbuffers/protobuf | https://github.com/protocolbuffers/protobuf | large serialization stack |
| LadybirdBrowser/ladybird | https://github.com/LadybirdBrowser/ladybird | mega browser |

## Drop (12)

Not craft targets for this campaign.

| owner/name | URL | Why drop |
|------------|-----|----------|
| avelino/awesome-go | https://github.com/avelino/awesome-go | listicle, not a codebase |
| rust-lang/rustlings | https://github.com/rust-lang/rustlings | teaching exercises |
| colbymchenry/codegraph | https://github.com/colbymchenry/codegraph | already trialled; use as indexer, not Pass study target |
| rtk-ai/rtk | https://github.com/rtk-ai/rtk | already trialled as tool |
| ultraworkers/claw-code | https://github.com/ultraworkers/claw-code | agent-adjacent; weak systems-craft fit |
| farion1231/cc-switch | https://github.com/farion1231/cc-switch | thin switcher utility |
| JuliusBrussee/caveman | https://github.com/JuliusBrussee/caveman | agent-adjacent novelty |
| ruvnet/RuView | https://github.com/ruvnet/RuView | agent-adjacent; unclear transferable core |
| openinterpreter/openinterpreter | https://github.com/openinterpreter/openinterpreter | product/agent loop; catalog-shaped |
| clash-verge-rev/clash-verge-rev | https://github.com/clash-verge-rev/clash-verge-rev | desktop proxy wrapper |
| unionlabs/union | https://github.com/unionlabs/union | niche chain stack |
| ventoy/Ventoy | https://github.com/ventoy/Ventoy | boot media tooling; niche |
