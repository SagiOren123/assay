---
repo: protocolbuffers/protobuf
url: https://github.com/protocolbuffers/protobuf
clone_path: research/2026-09-30-arch-perf-explore/clones/protobuf
sha: 4e9f1c4
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# protobuf — arch/perf craft note

## Method

**Scope:** C++ lite parse/serialize hot path (`MessageLite` + `CodedInputStream` + `WireFormatLite`) — not the whole multi-language mega. Shallow clone + codegraph (2424 files).

## 1. Boundary

Bytes in: `MessageLite::ParseFromArray` / `ParseFromString` (`message_lite.cc:432-434`) → templated `ParseFrom<kParse>(…)`. Bytes out: `SerializeToArray` / `SerializePartialToArray` (`:636-643`).

## 2. Hot path

Array/string → `CodedInputStream` (flat buffer ctor sets `current_limit_ == size`, `coded_stream.h:1642-1660`) → tag loop / generated table parse → `WireFormatLite` field readers. Serialize: `ByteSizeLong` then write tags+payload via `WireFormatLite::*ToArray` helpers (`generated_message_util.cc`).

## 3. Seams

**Deep:** wire codec (`WireFormatLite`, coded streams, TC tables). **Glue:** protoc codegen + language runtimes (Java/PHP/C# mirror the same CodedInputStream limits). Arena / ClassData for message lifetime.

## 4. Concurrency

Parse path is typically single-threaded per message; recursion_budget / total_bytes_limit on the stream (`coded_stream.h:1633-1635`) bound adversarial input. No shared mutable stream across threads.

## 5. Structures & algos

Tag = field_number << 3 | wire_type (`kTagTypeBits = 3`); varints; recursion + byte limits (pushLimit/popLimit); unknown field set; arena allocation; table-driven parse (MpMessage / tctable).

## 6. Leverage

Zero-copy input streams + flat array fast path (`IsFlat()`); `ABSL_PREDICT_FALSE` size checks; write-to-array avoiding intermediate strings; Cord/string_view field helpers.

## 7. Steal

**Reuse:** Explicit size + recursion budgets on untrusted binary parsers (Pass1 C1). Flat-buffer path that never touches a stream object.  
**Avoid:** Unbounded nested message parse; serializing without a size check into a caller buffer.

## Gaps / open

TC table / upb path only noted; Java StreamDecoder buffering not compared line-by-line.
