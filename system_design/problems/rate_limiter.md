# Rate Limiter Design

## Overview

Design a distributed rate limiting service that enforces request quotas across a fleet of API servers. The rate limiter must support configurable rules (per-user, per-IP, per-API-key limits with different time windows), operate at low latency (sub-millisecond overhead per request), and be accurate across multiple server instances sharing the same limits.

This problem combines the algorithmic concepts (token bucket, sliding window) with distributed systems challenges: shared state across servers, atomic counter updates, handling Redis failures gracefully, and supporting rule configuration changes without downtime.

## Key Concepts

### Architecture

The rate limiter sits in the request path, typically as middleware in the API gateway or as a sidecar proxy. It checks the client's request count against configured limits stored in a rules database. Counters are stored in Redis for atomic, low-latency access. If the request exceeds the limit, the service returns HTTP 429 with a Retry-After header.

### Algorithm Selection

Token bucket is the most common choice for API rate limiting because it allows controlled bursts while maintaining a long-term rate. Sliding window counter is used when precise per-window limits are needed without allowing boundary spikes. The choice depends on whether burst tolerance or strict windowed counts are more important.

### Redis-Based Counters

Redis provides atomic INCR and EXPIRE operations, making it ideal for distributed counters. A Lua script combines the increment and TTL check into a single atomic operation, preventing race conditions. For the token bucket algorithm, a Lua script calculates elapsed time, refills tokens, decrements, and returns the remaining tokens — all atomically.

### Rule Configuration

Rate limiting rules (which clients, which endpoints, what limits, what time windows) are stored in a rules database and loaded into memory with periodic refresh. Rules can be defined at multiple granularities: global, per-service, per-endpoint, per-user-tier. A rules engine evaluates multiple applicable rules and applies the most restrictive one.

### Failure Handling

If the Redis cluster becomes unavailable, the rate limiter must decide whether to fail open (allow all requests — risks abuse) or fail closed (block all requests — risks availability). Most systems fail open with alerting. Local in-memory counters can serve as a fallback, providing approximate rate limiting until Redis recovers.

## Best Practices

- Place the rate limiter at the API gateway to protect all downstream services uniformly.
- Use Redis Lua scripts for atomic counter operations to avoid race conditions under high concurrency.
- Return informative 429 responses with Retry-After, X-RateLimit-Limit, and X-RateLimit-Remaining headers.
- Fail open with alerting rather than blocking all traffic when the rate-limiting backend is down.
- Support different rate limits per user tier (free, paid, enterprise) and per endpoint.

## Common Interview Questions

- [ ] How would you implement a distributed rate limiter using Redis?
- [ ] What happens to the rate limiter if Redis goes down?
- [ ] How do you handle rate limiting for both authenticated and unauthenticated users?
- [ ] Compare token bucket and sliding window for this use case.
- [ ] How would you support dynamically updating rate-limit rules without restarting servers?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Rate Limiting](../concepts/rate_limiting.md)
- [Caching](../concepts/caching.md)
- [Load Balancing](../concepts/load_balancing.md)
