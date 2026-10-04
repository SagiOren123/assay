## Add retry with exponential backoff to `HttpClient.get`

`HttpClient.get` now retries transient failures instead of failing on the first error.

### Behavior

- **Max attempts:** 5 (the initial request plus up to 4 retries).
- **Backoff:** base delay of 0.5s, doubling on each retry, with full jitter (each wait is drawn uniformly from 0 to the current backoff ceiling).
- **Retried conditions:** HTTP 429, 502, 503 and 504, plus connection errors.
- **`Retry-After`:** when the response includes the header, its value is used as the wait time.
- **Not retried:** any other status code, and all POST requests. POST is excluded because it isn't idempotent.

### Tests

`tests/test_http_retry.py` adds 12 tests covering the behavior above.
