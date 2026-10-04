# HTTP 103 Early Hints

Researched 2026-10-03. Repo had no existing notes convention, so this file lives in `research/`.
Each claim cites its owning source. Items marked **[UNVERIFIED]** could not be confirmed from a primary source.

## 1. Defining RFC and status

- Defined by RFC 8297, "An HTTP Status Code for Indicating Hints", December 2017, author Kazuho Oku. https://www.rfc-editor.org/rfc/rfc8297.txt
- Status is **Experimental**, not Standards Track. The RFC footer reads "Experimental" and the text says it is "published for examination, experimental implementation, and evaluation". https://www.rfc-editor.org/rfc/rfc8297.txt
- The WHATWG HTML spec nevertheless defines browser processing of early hints. See section 3. https://html.spec.whatwg.org/multipage/semantics.html#early-hints
- MDN's browser-compat-data lists the feature as `standard_track: true`, which does not match the RFC's Experimental status. https://github.com/mdn/browser-compat-data/blob/main/http/status.json
- Motivation (RFC 8297 section 1): a server often cannot produce the final response headers immediately, for example when it delegates upstream or waits on a database. A 103 lets it send `Link: rel=preload` early. The RFC also says it can trigger HTTP/2 server push at a caching intermediary. https://www.rfc-editor.org/rfc/rfc8297.txt

## 2. Semantics

### RFC 8297 section 2
Source for all bullets in this subsection: https://www.rfc-editor.org/rfc/rfc8297.txt

- The 103 "indicates to the client that the server is likely to send a final response with the header fields included in the informational response."
- Typically the server repeats those fields in the final response. It may not, for example when it learns the hints were wrong.
- A client "can speculatively evaluate" the fields, for example by seeing `Link ... rel=preload` and fetching the target. The fields "only provide hints"; they "do not replace the header fields on the final response."
- MUST NOT: aside from performance optimizations, evaluating the hints "MUST NOT affect how the final response is processed". A client MUST NOT treat the 103 headers as metadata about the 103 itself.
- A server MAY send only some of the expected headers. A client SHOULD NOT infer that an absent header is unlikely in the final response.
- Multiple 103s are allowed. A server MAY emit several as new information appears and need not repeat earlier fields. The client "can consider any combination" of fields from multiple 103s. The RFC also gives the case of a caching intermediary emitting a 103 from a stale cached response and then forwarding the origin's 103 and final response.
- The RFC examples show only `Link` headers (`rel=preload; as=style|script`). The RFC does not restrict 103 to `Link` in the abstract. "Link only" is a browser-practice limit (section 3), with the exception that browsers also honor CSP and a few others (section 3).

### RFC 9110 (1xx semantics) section 15.2
Source: https://www.rfc-editor.org/rfc/rfc9110.txt

- A request has zero or more interim 1xx responses followed by exactly one final response.
- A server MUST NOT send a 1xx to an HTTP/1.0 client.
- A 1xx ends at the end of the header section and cannot contain content or trailers.
- A client MUST be able to parse one or more 1xx responses before the final one, even if it does not expect them. A user agent MAY ignore unexpected 1xx responses.
- A proxy MUST forward 1xx responses unless the proxy itself requested the generation of that 1xx.
- RFC 9110 does not mention 103 in its text. The Early Hints code is registered by RFC 8297 (IANA section).

### Link header (RFC 8288)
- RFC 8288 defines the `Link` header and link relations. https://www.rfc-editor.org/rfc/rfc8288.txt
- It does not itself mention `preload` or early hints. A text search of the RFC found no such terms. The `preload` relation comes from the W3C Preload spec (cited by RFC 8297 as [Preload]) and now the HTML spec link types. https://html.spec.whatwg.org/multipage/links.html#link-type-preload

## 3. How browsers process it (specs)

### HTML Standard, "Early hints"
Source: https://html.spec.whatwg.org/multipage/semantics.html#early-hints (confirmed against source at https://github.com/whatwg/html/blob/main/source)

- A 103 before the final response lets the UA "speculatively load resources that are likely to be used by the document".
- The spec notes that "for compatibility reasons early hints are typically delivered over HTTP/2 or above".
- **Only the first** early hint response during the navigation is handled. It is discarded if followed by a cross-origin redirect.
- Preloads remain in the preload cache after a same-origin redirect and are discarded on a cross-origin redirect (note in the navigation algorithm).
- A 103 may carry a `Content-Security-Policy` header. It is enforced when fetching the early-hint requests. The spec's example shows a late CSP on the final response applying only after the style fetch has started, so the style is fetched but not accessible to the document.
- Early-hint `Link` headers are processed before the final response's `Link` headers, then `<link>` elements. This is equivalent to prepending them to `<head>`.
- Algorithm "process early hint headers" extracts links from the 103 and runs "process a link header" for each `rel`, with initiator "early-hint".
- Only the `as`, `crossorigin`, `integrity` and `type` attributes are handled. `blocking`, `imagesrcset`, `imagesizes` and `media` apply only once a Document exists. This is why responsive-image preloads do not work from 103.
- The algorithm accepts any `rel` the link-header steps support. The practical restriction to preload/preconnect is in the browser implementations, not the spec text.
- Preloaded responses are committed to the document's "map of preloaded resources" as if from a `<link>` element, or later if the Document is created first.

### Fetch Standard
Source: https://github.com/whatwg/fetch/blob/main/fetch.bs, rendered at https://fetch.spec.whatwg.org/

- Fetch params have a "process early hints response" callback (default null).
- In HTTP-network fetch, a 1xx status is handled specially: if the status is 103 and the callback is non-null, a fetch task is queued to run it. Other 1xx responses (except WebSocket 101) are skipped. The loop then continues to the next response.
- Spec note: "Processing of early hints ... is only vetted for navigations." The spec asserts the request mode is `navigate` or the callback is null.

## 4. Browser support

| Browser | Support | Source |
|---|---|---|
| Chrome / Edge / Opera / Chromium | Since 103. preload and preconnect. HTTP/2+ only. | https://developer.chrome.com/docs/web-platform/early-hints ; https://github.com/mdn/browser-compat-data/blob/main/http/status.json |
| Firefox | 103 and `preconnect` since 120. `preload` (and `modulepreload`) since 123. | BCD (same URL) ; https://bugzilla.mozilla.org/show_bug.cgi?id=1874445 |
| Safari | 17+, **preconnect only**. No `preload`. HTTP/2+ only. | BCD (same URL) ; WebKit source below |

Notes on each:

### Chrome
Source: https://developer.chrome.com/docs/web-platform/early-hints

- Supports only `preconnect` and `preload`. `prefetch` is not supported.
- Only for navigation requests, meaning "the main resource for the top level document".
- Recommends sending 103 only over HTTP/2 or HTTP/3.
- Chromium design doc: Chrome ignores Early Hints "sent on HTTP/1.1 or earlier", on subresource requests, and on iframe navigation. It ignores the second and following 103s. It supports `preload` and `preconnect` only, not `dns-prefetch` or `prefetch`. https://chromium.googlesource.com/chromium/src/+/cff8ad5/docs/early-hints.md
- The same doc says the origin trial expired as of M98. That is a snapshot, so later Chromium state may differ.
- Intent to Ship rationale: Chromium handles 103 only over HTTP/2+ "due to proxy compatibility issues", and ignores later 103s "to avoid contradiction policies". Preloads are not used "when there are conflicting policies between a 103 response and the final response". https://groups.google.com/a/chromium.org/g/blink-dev/c/8iIvkmZNUhU/m/c6a7OBvFAgAJ
- Chrome docs also say:
  - Preloaded resources go to the HTTP cache, so only cacheable resources should be preloaded or they get double-fetched.
  - Early Hints followed by a cross-origin redirect leads to the resources and connections being dropped.
  - Responsive-image preloads (`imagesrcset`, `imagesizes`, `media`) may not work in headers.
  - Servers should emit 103 only for clients sending `sec-fetch-mode: navigate`.
  - Early Hints are not useful if the server can send the final response right away.

### Firefox
Source: https://firefox-source-docs.mozilla.org/networking/early_hints.html

- Only the first 103 is processed. The rest are ignored, "even after same-origin redirects".
- Only main-document loads are covered. Subresource requests are not.
- A cross-origin redirect cancels all ongoing early-hint preloads.
- The `EarlyHintPreloader` has a 10 s timer. Documented timeout causes include differing CSP between the 103 and the final response (bug 1815884), COEP headers disallowing the load (bug 1806403), and the resource already being in the image or CSS cache on reload.
- CSP checks run before the preload channel is opened.
- HTTP/1.1: current Firefox source has a pref `network.early-hints.over-http-v1-1.enabled` and processes a 103 when that pref is true or the version is not 1.1 (nsHttpTransaction.cpp). On the current main branch the pref default is `true`, so Firefox does honor HTTP/1.1 103s. https://github.com/mozilla-firefox/firefox/blob/main/modules/libpref/init/StaticPrefList.yaml ; https://github.com/mozilla-firefox/firefox/blob/main/netwerk/protocol/http/nsHttpTransaction.cpp
- A web-search snippet claimed Firefox's HTTP/1.1 support was "not enabled by default". That conflicts with the source above. The default may have changed over time. I did not trace the history, so the past default is **[UNVERIFIED]**.
- Preconnect is capped by `network.early-hints.preconnect.max_connections` (default 10). https://github.com/mozilla-firefox/firefox/blob/main/modules/libpref/init/StaticPrefList.yaml

### Safari / WebKit
- WebKit `NetworkResourceLoader::handleEarlyHintsResponse` is quoted below. The comment in the source reads: "For consistency with other browsers, only process early hints for top-level navigation from secure origins using HTTP/2 or later." https://github.com/WebKit/WebKit/blob/main/Source/WebKit/NetworkProcess/NetworkResourceLoader.cpp
  - The code returns early unless the load is a main-frame load, the URL scheme is https, and the HTTP version does not start with "HTTP/1".
  - It handles only the first early hints response per navigation.
  - It processes only `rel=preconnect`. Preload is not handled in this code.
  - The preconnect also needs the `linkPreconnectEarlyHintsEnabled` preference and an https target. It checks the 103's CSP `connect-src`.
  - It uses `crossorigin=anonymous` to choose whether stored credentials are used for the preconnect.
  - A FIXME notes that hints are not yet discarded on cross-origin redirect, because early-hint preloads are not supported.
- Whether the preference is on by default in shipping Safari: BCD says Safari 17+ (https://github.com/mdn/browser-compat-data/blob/main/http/status.json). I did not read the preference default from WebKit source, so the exact default is **[UNVERIFIED]**.
- WebKit bug tracker: bug 238921 is the original request. https://bugs.webkit.org/show_bug.cgi?id=238921 The fetched page showed it as NEW and depending on bug 253120 (preconnect via early hints).

### MDN
- MDN says most browsers limit support to HTTP/2 or later, and that sending only over HTTP/2+ is recommended "unless the client is known to handle informational responses correctly". https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103
- MDN says CSP in a 103 may be enforced during processing (same page).

### Discrepancy in Chrome's page
Chrome's own Early Hints page (via fetch summary) listed Firefox 120+ as preconnect-only and Safari 17+ as preconnect-only. The Firefox preload shipment (123) post-dates that statement. I treat BCD and Mozilla's bug as authoritative for Firefox. This was read through a summarizing fetch, so the exact wording is **[UNVERIFIED]** verbatim.

## 5. Restrictions and caveats

1. **HTTP/1.1 clients and intermediaries.** Some clients mishandle informational responses. An HTTP/1.1 client that treats a 103 as final may treat all responses to later requests on that connection as part of the final response, a possible cross-origin information disclosure when requests to different origins share a persistent connection. So a server might avoid 103 over HTTP/1.1 unless the client is known to handle it. HTTP/2 clients are less likely to suffer. Source: RFC 8297 section 3, https://www.rfc-editor.org/rfc/rfc8297.txt
2. **Do not send 1xx to HTTP/1.0 clients.** RFC 9110 section 15.2, https://www.rfc-editor.org/rfc/rfc9110.txt
3. **Proxies and CDNs must forward 1xx.** RFC 9110 section 15.2. Chromium says it restricts to HTTP/2+ because of proxy compatibility (Intent to Ship, link above).
4. **Cloudflare, first-party caveats.** https://developers.cloudflare.com/cache/advanced-configuration/early-hints/
   - Early Hints are supported only over HTTP/2 and HTTP/3.
   - Only `preconnect` and `preload` rel types trigger generation.
   - Cloudflare generates a 103 only for HTML-like paths (`.html`, `.htm`, `.php`, or no extension) and for final status 200, 301 or 302.
   - Unauthenticated visitors may receive cached 103 responses before a 403.
   - Cloudflare disables Early Hints for some incompatible user agents.
   - The fetched page did not explain how a 103 sent by your origin is handled, so that behavior is **[UNVERIFIED]**.
5. **Only the first 103 is honored** by Chrome, Firefox and WebKit, and by the HTML spec (sources in sections 3 and 4). Put all critical hints in the first 103. The RFC permits multiple but browsers do not act on later ones.
6. **Cross-origin redirects drop hints.** HTML spec, Chrome docs and Firefox docs (links above). Same-origin redirects keep the preloads (HTML spec note).
7. **Main navigation only.** Not subresources, not iframe navigations (Chromium design doc). Firefox: main-document loads only. WebKit: main-frame loads only. The Fetch spec says early hints are "only vetted for navigations".
8. **Policy conflicts between the 103 and the final response.** Chrome does not use preloads when policies conflict (Intent to Ship). Firefox cancels the preloader after 10 s when CSP or COEP disallows the load. The 103's CSP is applied to the early requests, but the final response's CSP applies to the document (HTML spec example).
9. **Preload must match the later request.** Chrome says preloads are stored in the HTTP cache and read from there, so only cacheable resources should be hinted. Preload `as`, `type`, `integrity`, and `crossorigin` are carried into the early fetch (HTML spec). If the document's later request differs, for example in credentials mode, the cached response will not match. Exact per-browser matching rules (credentials mode, mode, destination) are **[UNVERIFIED]** from primary docs I fetched. The HTML spec confirms `crossorigin` is parsed. Safari's code shows `crossorigin=anonymous` selecting whether credentials are used for preconnect.
10. **Responsive images** (`imagesrcset`, `imagesizes`, `media`) are not applied in early hints (HTML spec, Chrome docs).
11. **Hints are advisory.** The final response must still be sent and is authoritative. The 103 headers must not change how it is processed (RFC 8297 section 2).
12. **Not for redirects or final status.** A 103 is interim only (RFC 9110 section 15.2). A redirect after the hint is allowed, but cross-origin redirects discard hints (item 6). No source I found says a 103 can itself redirect.
13. **Preconnect specifics.** Chrome's exact preconnect limits (connection counts) are **[UNVERIFIED]**. Firefox caps at 10 connections (pref above). WebKit requires an https target and applies CSP `connect-src`.
14. **Chrome version history.** The Chrome page says 103+ for both `preload` and `preconnect`. The Chromium doc (snapshot) mentions an origin trial. Cloudflare's page says "Chrome M94 and higher", which is likely origin-trial era. The exact ship versions per directive are **[UNVERIFIED]**; I did not find a primary source that separates them.

## 6. Unverified items summary

- Credentials-mode and other matching rules between the early preload and the later request, per browser.
- Whether Safari's `linkPreconnectEarlyHintsEnabled` pref is on by default in shipping builds. The WebKit preferences file did not return data when queried.
- Firefox's historical default for HTTP/1.1 103 handling. Current main shows `true`.
- Chrome's preconnect limits, and the exact per-directive ship milestones.
- Cloudflare's behavior for origin-sent 103s.
- The Chrome-page browser-support wording, which was read via a summarizing fetch.

## 7. Source list

- RFC 8297: https://www.rfc-editor.org/rfc/rfc8297.txt
- RFC 9110: https://www.rfc-editor.org/rfc/rfc9110.txt
- RFC 8288: https://www.rfc-editor.org/rfc/rfc8288.txt
- HTML Standard, early hints: https://html.spec.whatwg.org/multipage/semantics.html#early-hints
- Fetch Standard: https://fetch.spec.whatwg.org/
- Chrome: https://developer.chrome.com/docs/web-platform/early-hints
- Chromium design doc: https://chromium.googlesource.com/chromium/src/+/cff8ad5/docs/early-hints.md
- Intent to Ship: https://groups.google.com/a/chromium.org/g/blink-dev/c/8iIvkmZNUhU/m/c6a7OBvFAgAJ
- MDN: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103
- MDN BCD: https://github.com/mdn/browser-compat-data/blob/main/http/status.json
- Firefox docs: https://firefox-source-docs.mozilla.org/networking/early_hints.html
- Firefox bug 1874445: https://bugzilla.mozilla.org/show_bug.cgi?id=1874445
- Firefox source: https://github.com/mozilla-firefox/firefox/blob/main/netwerk/protocol/http/nsHttpTransaction.cpp
- WebKit source: https://github.com/WebKit/WebKit/blob/main/Source/WebKit/NetworkProcess/NetworkResourceLoader.cpp
- WebKit bug 238921: https://bugs.webkit.org/show_bug.cgi?id=238921
- Cloudflare: https://developers.cloudflare.com/cache/advanced-configuration/early-hints/
