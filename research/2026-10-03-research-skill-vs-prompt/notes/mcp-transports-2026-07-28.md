# MCP transports: revision 2026-07-28 vs 2025-11-25

Researched 2026-10-03. Primary sources only. Abbreviations for sources:

- [T26] https://modelcontextprotocol.io/specification/2026-07-28/basic/transports
- [HTTP26] https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
- [STDIO26] https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio
- [CL26] https://modelcontextprotocol.io/specification/2026-07-28/changelog
- [T25] https://modelcontextprotocol.io/specification/2025-11-25/basic/transports
- [SEP2575] https://modelcontextprotocol.io/seps/2575

## Does revision 2026-07-28 exist?

Yes. The spec site serves it at [T26], the changelog states it lists changes since 2025-11-25 ([CL26]), and the GitHub repo's `schema/` directory has a `2026-07-28` folder (https://github.com/modelcontextprotocol/modelcontextprotocol/tree/main/schema; seen only via a fetch summary, not read in detail).

## Structure change

- 2025-11-25: one page containing stdio, Streamable HTTP and custom transports ([T25]).
- 2026-07-28: [T26] is an overview and the bindings are split into separate pages, stdio ([STDIO26]) and Streamable HTTP ([HTTP26]). A transport is defined as a "binding": framing, delivery, request metadata, cancellation, termination. Message semantics are identical on every transport ([T26]).
- Directions: bindings carry client requests/notifications to the server and server responses/notifications to the client. Servers do not initiate JSON-RPC requests and clients do not send JSON-RPC responses ([T26]).

## How stdio works (2026-07-28)

Source: [STDIO26] unless noted.

- Client launches the server as a subprocess; the server reads JSON-RPC from `stdin` and writes to `stdout`. Messages are newline-delimited and MUST NOT contain embedded newlines.
- Server MAY log UTF-8 to `stderr`; client MAY capture/forward/ignore it and SHOULD NOT treat it as an error signal. Nothing but valid MCP messages may go on stdout/stdin.
- Client writes only requests and notifications (MUST NOT write responses). Server writes responses, request-related notifications (progress, message) and `subscriptions/listen` notifications, correlated via `_meta` `io.modelcontextprotocol/subscriptionId`. Server MUST NOT write JSON-RPC requests to stdout; server-to-client needs use `InputRequiredResult` (MRTR).
- Metadata is inline in the body (`_meta.io.modelcontextprotocol/*`); there is no header layer.
- Cancellation: client MUST send `notifications/cancelled` with the request ID (single shared channel, no per-request stream).
- Shutdown: client SHOULD close the server's stdin, wait, then force-terminate (SIGTERM then SIGKILL on POSIX; TerminateProcess/Job Objects on Windows). Servers SHOULD exit promptly on stdin EOF. Server MAY initiate shutdown by closing stdout and exiting.
- Unexpected termination: client SHOULD restart; because the protocol is stateless, in-flight requests are lost and can be retried, and `subscriptions/listen` streams must be re-established.
- Backward compat: a client supporting modern and legacy (`initialize`) versions SHOULD probe with `server/discover` first. A `DiscoverResult` means modern. A recognized modern error such as `UnsupportedProtocolVersionError` means modern but a different version (do not fall back). Any other error or a timeout means legacy, so fall back to `initialize`; the fallback MUST NOT key on one specific error code.
- The stdio framing (newline-delimited JSON-RPC over a reliable byte stream) is explicitly reusable for Unix sockets/TCP custom transports ([T26], [STDIO26]).

## How Streamable HTTP works (2026-07-28)

Source: [HTTP26] unless noted.

- Single MCP endpoint (e.g. `https://example.com/mcp`) that MUST support POST. (GET is no longer required; see below.)
- Every client JSON-RPC message is its own HTTP POST. Client MUST send `Accept` listing both `application/json` and `text/event-stream`. Body is a single request or notification; client MUST NOT send JSON-RPC responses.
- Notification: server returns `202 Accepted` with no body, or an HTTP error (e.g. 400). The page notes the core protocol defines no client-to-server notifications over Streamable HTTP in this revision, and header requirements for notification POSTs are not defined.
- Request: server MUST reply with either `application/json` (one object) or `text/event-stream` (a SSE stream scoped to that request). Client MUST support both.
- On an SSE response stream the server MAY send request-related notifications (`notifications/progress`, `notifications/message`) before the final response, MUST NOT send independent JSON-RPC requests, and SHOULD end the stream after the final response. Servers SHOULD send `X-Accel-Buffering: no`; long-lived streams are encouraged to emit SSE comment keep-alives.
- Server-to-client interactions (sampling, elicitation, roots) are embedded as `inputRequests` in an `InputRequiredResult`; the client retries the original request with `inputResponses` (MRTR, SEP-2322).
- Change notifications: client POSTs `subscriptions/listen`; the response is a long-lived SSE stream carrying only opted-in notification types. Progress/message notifications do not go on it.
- Cancellation: closing the SSE response stream MUST be treated by the server as cancellation; the server MUST NOT send further messages for it.
- Security: servers MUST validate `Origin` (403 if present and invalid), SHOULD bind to localhost when local, SHOULD authenticate.
- Request metadata mirrored into headers so intermediaries need not parse the body:
  - `MCP-Protocol-Version` on every POST, MUST match body `_meta` `io.modelcontextprotocol/protocolVersion`; mismatch gives 400 plus `HeaderMismatch`. Unsupported version gives 400 plus `UnsupportedProtocolVersionError` listing supported versions. Unknown RPC method gives 404 plus JSON-RPC `-32601`.
  - `Mcp-Method` (all requests) and `Mcp-Name` (for `tools/call`, `resources/read`, `prompts/get`; from `params.name`/`params.uri`) are REQUIRED.
  - Custom `Mcp-Param-{Name}` headers from tool-schema `x-mcp-header` annotations; clients MUST support them, with constraints on annotation placement and primitive types only.
  - Non-ASCII/unsafe values use `=?base64?...?=` encoding.
  - Servers that process the body MUST validate header against body and reject with 400 and error code `-32020` `HeaderMismatch`.
- Backward compat: try a modern request first; on 400/404/405 inspect the body. A recognized modern JSON-RPC error means the server is modern. Otherwise fall back to `initialize` (2025-era) or to the legacy HTTP+SSE GET/`endpoint` flow (2024-11-05). HTTP+SSE is now classed Deprecated (SEP-2596, [CL26]).
- A server supporting only 2026-07-28 that gets old-client traffic SHOULD answer GET/DELETE with `405`, ignore `Mcp-Session-Id`, and ignore `Last-Event-ID`.

## What changed in Streamable HTTP vs 2025-11-25

2025-11-25 behaviour per [T25]; 2026-07-28 behaviour per [HTTP26]; the changelog [CL26] and [SEP2575] confirm the motivation.

| Area | 2025-11-25 [T25] | 2026-07-28 [HTTP26] |
|---|---|---|
| MCP endpoint methods | MUST support POST and GET | MUST support POST only; GET stream endpoint removed ([CL26] item 4) |
| Standalone server-to-client stream | Client MAY GET to open an SSE stream; server MAY send requests/notifications on it | Removed; replaced by `subscriptions/listen` over POST (notifications only) ([CL26] item 4; [SEP2575]) |
| Sessions | Server MAY assign `MCP-Session-Id` at initialization; client MUST echo it; 404 means re-initialize; DELETE ends session | Protocol-level sessions and the session header removed; servers ignore it; DELETE gets 405 ([CL26] item 1; [HTTP26]) |
| Initialization | `InitializeRequest` / `initialized` notification, version negotiated there | Removed. Every request carries version, capabilities (and optionally clientInfo) in `_meta`; `server/discover` added; mismatches return `UnsupportedProtocolVersionError` ([CL26] items 2-3) |
| Client POST body | Single request, notification, or response | Request or notification only; clients MUST NOT send responses |
| Server-initiated requests | Servers MAY send requests on POST-SSE and GET streams | Servers MUST NOT; replaced by MRTR `InputRequiredResult` ([CL26] item 7; [HTTP26]) |
| Resumability | Event `id`s, `Last-Event-ID` GET resume, `retry`, priming event | Removed; "Resumable SSE streams via `Last-Event-ID` are not supported"; a broken stream loses the request and the client re-issues it with a new ID ([CL26] item 9) |
| Cancellation | Disconnect is NOT cancellation; client SHOULD send `CancelledNotification` | Closing the SSE response stream IS cancellation (MUST); `notifications/cancelled` is stdio-only |
| Protocol version header | `MCP-Protocol-Version` on subsequent requests, from init negotiation; missing header assumes `2025-03-26`; invalid gives 400 | Required on every POST and must equal the `_meta` version; missing header is rejected unless the server opts to treat it as `2025-03-26` for pre-2025-06-18 clients |
| Other headers | None | `Mcp-Method`, `Mcp-Name` required; `Mcp-Param-*` via `x-mcp-header` ([CL26] minor item 4); new error `-32020` |
| Multiple connections rule | Server sends each message on only one stream | No equivalent section; no standalone streams |
| HTTP+SSE (2024-11-05) | Described as replaced; compat guide | Reclassified formally Deprecated (SEP-2596, [CL26]) |
| SSE proxy hint | Not present | `X-Accel-Buffering: no` SHOULD; keep-alive comment lines encouraged |
| Header name casing | `MCP-Session-Id` in [T25] (the changelog [CL26] writes `Mcp-Session-Id`) | n/a (removed) |

Note: the 2026 page's compat section says 2025-03-26 through 2025-11-25 used sessions, GET streams, server requests on SSE, and `Last-Event-ID` resumability ([HTTP26], "Earlier Streamable HTTP Revisions").

## stdio: what changed

- The 2025-11-25 stdio rules (subprocess, newline framing, stderr, no stray stdout/stdin) are carried over essentially unchanged ([T25] vs [STDIO26]).
- New or more explicit in 2026-07-28: no `initialize` handshake and metadata inline in `_meta`; `server/discover` as the compat probe; `subscriptions/listen` notification correlation by `subscriptionId`; server MUST NOT write requests; shutdown/unexpected-termination rules on the stdio page; cancellation via `notifications/cancelled` stated as stdio-only; framing blessed for reuse by socket-style custom transports ([STDIO26], [T26], [CL26]).
- The 2025-11-25 transports page also says clients SHOULD support stdio whenever possible ([T25]); I did not find that sentence on the 2026-07-28 overview ([T26]).

## Unverified / caveats

- WebFetch returns model-processed text, not raw HTML or markdown, so quotations above are close paraphrases and not guaranteed verbatim. Re-check normative wording against the pages before relying on exact phrasing.
- The 2025-11-25 stdio shutdown behaviour lives in the lifecycle page, which I did not fetch; I do not claim shutdown rules are "new" in 2026, only that they now appear on the stdio page.
- I did not read the raw schema (`schema/2026-07-28/schema.ts` or `.json`) or the SEP files in the GitHub repo directly. I read SEP-2575 on the website ([SEP2575]); SEP-2322 (MRTR), SEP-2567 (sessions), SEP-2243 (headers) and SEP-2596 are cited only as the changelog attributes them, not read individually. SEP-2575 is "Final" and notes post-final edits (clientInfo optional, serverInfo moved to result `_meta`, a graceful `subscriptions/listen` completion result), so the spec pages are authoritative over the SEP text.
- The GitHub schema directory listing was seen through a summarised fetch only.
- Status: the changelog link text and the page both call the revision 2026-07-28; I did not check whether it is marked "latest" versus "draft" on the site.
