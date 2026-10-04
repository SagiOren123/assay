## Add retry with exponential backoff to `HttpClient.get`

`HttpClient.get` now retries transient failures instead of failing on the first error.

### Behavior

- **Max attempts:** 5 (initial request plus up to 4 retries).
- **Backoff:** 0.5s base delay, doubling on each retry, with full jitter. Each wait is drawn uniformly from 0 to the current backoff ceiling.
- **Retried:** HTTP 429, 502, 503, and 504, plus connection errors.
- **`Retry-After`:** if the response includes this header, its value is used as the wait time.
- **Not retried:** any other status code, and all POST requests. POST isn't safe to repeat automatically.

### Tests

`tests/test_http_retry.py` adds 12 cases covering the behavior above.
