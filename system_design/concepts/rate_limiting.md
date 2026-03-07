# Rate Limiting

## Overview

Rate limiting controls the number of requests a client can make to a service within a given time window. It protects services from abuse, prevents resource exhaustion, and ensures fair usage among clients. Rate limiting is applied at multiple layers: API gateways, reverse proxies (Nginx), application middleware, and even client-side to self-throttle.

The four primary algorithms are token bucket, leaky bucket, fixed window counter, and sliding window log/counter. Token bucket allows bursts up to the bucket capacity while refilling at a steady rate — it is the most commonly used algorithm (used by AWS API Gateway and Stripe). Leaky bucket smooths traffic to a constant output rate. Fixed window counters are simple but suffer from boundary spikes. Sliding window combines the precision of a log with the efficiency of counters.

In distributed systems, rate limiting becomes more complex because counters must be shared across multiple server instances. Redis is the most common backing store, using atomic INCR operations with TTL-based key expiry. Approaches include centralised Redis counters, local counters with periodic sync, and token bucket implementations using Redis Lua scripts for atomicity.

## Key Concepts

### Token Bucket

A bucket holds tokens up to a maximum capacity. Each request consumes one token. Tokens are refilled at a fixed rate. If the bucket is empty, the request is rejected or queued. This algorithm naturally allows short bursts (up to the bucket size) while maintaining a long-term average rate. It is the algorithm behind most production API rate limiters.

### Leaky Bucket

Requests enter a FIFO queue (the bucket). The queue is drained at a fixed rate. If the queue is full, incoming requests are dropped. Unlike the token bucket, the leaky bucket produces a perfectly smooth output rate with no bursts. It is often used in network traffic shaping where a constant rate is desirable.

### Fixed & Sliding Window

Fixed window divides time into fixed intervals and counts requests per interval. It is simple but allows up to 2x the limit at window boundaries. Sliding window log tracks each request timestamp, giving perfect accuracy but using more memory. Sliding window counter approximates the sliding window using a weighted combination of the current and previous fixed windows, balancing accuracy and efficiency.

### Distributed Rate Limiting

When multiple application instances share a rate limit, the counter must be centralised. Redis is the standard choice, using INCR with EXPIRE for fixed windows or Lua scripts for token bucket logic. Race conditions are avoided by using atomic Redis operations. For ultra-high throughput, local counters with periodic sync to Redis reduce network calls at the cost of slight over-admission.

## Best Practices

- Use the token bucket algorithm for API rate limiting — it handles bursts gracefully.
- Return HTTP 429 with a Retry-After header so clients can back off intelligently.
- Implement rate limiting at the API gateway layer to protect all downstream services uniformly.
- Use Redis Lua scripts for atomic counter operations to prevent race conditions.
- Apply different rate limits per tier (free, premium, enterprise) using client-specific keys.

## Common Interview Questions

- [ ] Compare the token bucket and sliding window algorithms for rate limiting.
- [ ] How would you implement distributed rate limiting across multiple server instances?
- [ ] What HTTP status code and headers should a rate limiter return to clients?
- [ ] How do you handle rate limiting for authenticated vs unauthenticated users?
- [ ] Describe a race condition in a naive distributed rate limiter and how to prevent it.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Rate Limiter Design](../problems/rate_limiter.md)
- [Load Balancing](../concepts/load_balancing.md)
- [Caching](../concepts/caching.md)
