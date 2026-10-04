## Replace in-memory rate limiter with Redis-backed sliding window

### What

Replaces the in-memory rate limiter with a Redis-backed sliding window. Limit unchanged: 100 requests per minute per API key.

### Why

The old limiter kept counters in process memory, so limits reset on every deploy. Redis-backed state fixes that.

### Configuration

Adds a `REDIS_URL` environment variable.

- **Production:** required.
- **Development:** optional. If unset, the limiter falls back to the in-memory implementation.

### Performance

Staging load test: 2,000 rps for 10 minutes.

| Metric | Before | After |
|--------|--------|-------|
| p99 latency | 4ms | 7ms |

The extra 3ms at p99 is the Redis round trip on each request.

### Known limitation

Redis outages are not handled. If Redis is unreachable, requests **fail open**: rate limiting is effectively disabled until it recovers. Handling this is left for a follow-up.

### Tests

- 9 new unit tests
- 1 integration test using a Redis container