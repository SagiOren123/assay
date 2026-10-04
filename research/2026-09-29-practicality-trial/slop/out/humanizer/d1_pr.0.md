## Add retry with exponential backoff to `HttpClient.get`

`HttpClient.get` now retries transient failures instead of failing on the first error.

### Behavior

- It makes at most 5 attempts: the initial request plus up to 4 retries.
- The base delay is 0.5s and doubles on each retry, with full jitter. Each wait is drawn uniformly from 0 to the current backoff ceiling.
- It retries HTTP 429, 502, 503 and 504, plus connection errors.
- When the response includes a `Retry-After` header, its value is used as the wait time.
- It does not retry any other status code, or any POST request. POST is left alone because it isn't safe to repeat automatically.

### Tests

`tests/test_http_retry.py` adds 12 cases covering the retry behavior described above.
