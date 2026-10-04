## Replace in-memory rate limiter with Redis-backed sliding window

### What

This PR replaces the in-memory rate limiter with a Redis-backed sliding window. The limit is unchanged at 100 requests per minute per API key.

### Why

The old limiter kept its counters in process memory, so limits reset on every deploy. Moving the state to Redis fixes that.

### Configuration

This adds a `REDIS_URL` environment variable. It is required in production and optional in development. If it is unset, the limiter falls back to the in-memory implementation.

### Performance

Load test on staging: 2,000 rps for 10 minutes.

| Metric | Before | After |
|--------|--------|-------|
| p99 latency | 4ms | 7ms |

The extra 3ms at p99 comes from the Redis round trip on each request.

### Known limitation

Redis outages are not handled yet. If Redis is unreachable, requests fail open, so rate limiting is effectively disabled until it recovers. A follow-up will handle this.

### Tests

- 9 new unit tests
- 1 integration test using a Redis container