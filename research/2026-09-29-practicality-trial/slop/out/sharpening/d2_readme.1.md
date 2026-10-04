## Installation

logtrim requires Rust 1.78 or newer. Install it with Cargo:

```sh
cargo install logtrim
```

## Quick start

Pipe a CI log into `logtrim` to reduce it to the failing sections:

```sh
logtrim < ci.log
```

By default, logtrim keeps 20 lines of context around each failure. Use `--context N` to set a different number of lines:

```sh
logtrim --context 5 < ci.log
```

logtrim exits with code 1 when it finds failures, so scripts and CI steps can branch on the result:

```sh
if ! logtrim < ci.log > trimmed.log; then
  echo "Failures found, see trimmed.log"
fi
```
