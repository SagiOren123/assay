#!/usr/bin/env bats
# fetch-url --log against a local HTTP server; no outside network. Run: bats bin/tests

setup_file() {
    export SITE="$BATS_FILE_TMPDIR/site"
    mkdir -p "$SITE"
    printf '%%PDF-1.4\n%%%%EOF\n' >"$SITE/doc.pdf"
    PORT="$(python3 -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1])')"
    export PORT BASE="http://127.0.0.1:$PORT"
    python3 -m http.server --bind 127.0.0.1 --directory "$SITE" "$PORT" >/dev/null 2>&1 3>&- &
    echo "$!" >"$BATS_FILE_TMPDIR/server.pid"
    for _ in $(seq 50); do curl -fs "$BASE/doc.pdf" -o /dev/null && return; sleep 0.1; done
    return 1
}

teardown_file() {
    kill "$(cat "$BATS_FILE_TMPDIR/server.pid")"
}

setup() {
    export WAIT=0 WAYBACK="$BASE/wayback"
    OUT="$BATS_TEST_TMPDIR/sources"
    LOG="$BATS_TEST_TMPDIR/fetches.md"
    mkdir -p "$OUT"
    FETCH="$BATS_TEST_DIRNAME/../fetch-url"
}

@test "saved fetch writes header and one direct row" {
    run "$FETCH" -o "$OUT" --log "$LOG" "$BASE/doc.pdf"
    [ "$status" -eq 0 ]
    [ "$(sed -n 5p "$LOG")" = "| Access time | URL | Method | Result |" ]
    [ "$(grep -c '^| 20' "$LOG")" -eq 1 ]
    grep -Eq "^\| [0-9-]{10}T[0-9:]{8}[+-][0-9:]{5} \| $BASE/doc.pdf \| direct \| saved \`$OUT/doc.pdf\` \|$" "$LOG"
}

@test "existing file logs a skip row and keeps one header" {
    "$FETCH" -o "$OUT" -l "$LOG" "$BASE/doc.pdf" 2>/dev/null
    run "$FETCH" -o "$OUT" -l "$LOG" "$BASE/doc.pdf"
    [ "$status" -eq 0 ]
    [ "$(grep -c '^| Access time' "$LOG")" -eq 1 ]
    grep -q "| skip | exists: \`$OUT/doc.pdf\`, not fetched |$" "$LOG"
}

@test "failed URL logs every attempt and exits 69" {
    run "$FETCH" -o "$OUT" -l "$LOG" "$BASE/missing.pdf"
    [ "$status" -eq 69 ]
    [ "$(grep -c '^| 20.* 404 |$' "$LOG")" -eq 3 ]
    grep -q '| direct | curl: (22)' "$LOG"
    grep -q '| browser-ua | curl: (22)' "$LOG"
    grep -q '| wayback | curl: (22)' "$LOG"
}

@test "pipe in a URL is escaped in its cell" {
    run "$FETCH" -o "$OUT" -l "$LOG" "$BASE/a|b.pdf"
    [ "$status" -eq 69 ]
    grep -qF "| $BASE/a\\|b.pdf | direct |" "$LOG"
}

@test "without --log nothing is written" {
    run "$FETCH" -o "$OUT" "$BASE/doc.pdf"
    [ "$status" -eq 0 ]
    [ ! -e "$LOG" ]
}

@test "--log in a missing directory is a usage error before any fetch" {
    run "$FETCH" -o "$OUT" -l "$BATS_TEST_TMPDIR/nope/fetches.md" "$BASE/doc.pdf"
    [ "$status" -eq 64 ]
    [ ! -e "$OUT/doc.pdf" ]
}
