## Replace in-memory rate limiter with Redis-backed sliding window

### What

The in-memory rate limiter is replaced with a Redis-backed sliding window. The limit stays at 100 requests per minute per API key.

### Why

The old limiter kept its counters in process memory, so limits reset on every deploy. Redis holds the state now, so they survive deploys.

### Configuration

This adds a `REDIS_URL` environment variable. It is required in production. In development it is optional, and if unset the limiter falls back to the in-memory implementation.

### Performance

Load test on staging: 2,000 rps for 10 minutes.

| Metric | Before | After |
|--------|--------|-------|
| p99 latency | 4ms | 7ms |

The extra 3ms at p99 is the Redis round trip on each request.

### Known limitation

Redis outages are not handled yet. If Redis is unreachable, requests fail open, so rate limiting is effectively disabled until it recovers. Handling this is left for a follow-up.

### Tests

9 new unit tests and 1 integration test using a Redis container.