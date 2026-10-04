## Add retry with exponential backoff to `HttpClient.get`

`HttpClient.get` now retries HTTP 429, 502, 503 and 504 responses and connection errors instead of failing on the first error.

### Behavior

- **Max attempts:** 5 (the initial request plus up to 4 retries).
- **Backoff:** base delay of 0.5s, doubling on each retry, with full jitter (each wait is drawn uniformly from 0 to the current backoff ceiling).
- **Retried conditions:** HTTP 429, 502, 503 and 504, plus connection errors.
- **`Retry-After`:** when the response includes the header, its value is used as the wait time.
- **Not retried:** any other status code, and all POST requests. POST is left alone because it isn't safe to repeat automatically.

### Tests

New tests in `tests/test_http_retry.py` (12 cases) cover each behavior listed above.
