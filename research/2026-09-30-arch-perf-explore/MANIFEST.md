# Pass1 manifest

Exact shallow clones for the calibration set. Working directory: this research folder.

| # | owner/name | clone dir | Read for |
|---|------------|-----------|----------|
| 1 | `BurntSushi/ripgrep` | `ripgrep` | parallel walk, ignore rules, mmap |
| 2 | `junegunn/fzf` | `fzf` | fuzzy algo + interactive CLI |
| 3 | `Genymobile/scrcpy` | `scrcpy` | protocol + low-latency path |
| 4 | `astral-sh/uv` | `uv` | Rust tooling parallelism / packaging hot path |
| 5 | `alacritty/alacritty` | `alacritty` | GPU terminal / Rust perf |
| 6 | `caddyserver/caddy` | `caddy` | modular Go server seams |
| 7 | `redis/redis` | `redis` | event loop + core structures |
| 8 | `ggml-org/llama.cpp` | `llama.cpp` | inference runtime / memory layout |

```bash
git clone --depth=1 https://github.com/BurntSushi/ripgrep.git clones/ripgrep
git clone --depth=1 https://github.com/junegunn/fzf.git clones/fzf
git clone --depth=1 https://github.com/Genymobile/scrcpy.git clones/scrcpy
git clone --depth=1 https://github.com/astral-sh/uv.git clones/uv
git clone --depth=1 https://github.com/alacritty/alacritty.git clones/alacritty
git clone --depth=1 https://github.com/caddyserver/caddy.git clones/caddy
git clone --depth=1 https://github.com/redis/redis.git clones/redis
git clone --depth=1 https://github.com/ggml-org/llama.cpp.git clones/llama.cpp
```

Clone-dir names are unique (`llama.cpp` ≠ `whisper.cpp`). Do not add these to `REPOS.md`.
