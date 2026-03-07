# Caching

## Overview

Caching stores copies of frequently accessed data in a faster storage layer to reduce latency and offload the primary data store. In a typical web architecture, caching can exist at every layer: browser cache, CDN edge cache, application-level cache (Redis, Memcached), and database query cache. Choosing the right caching strategy and eviction policy is key to balancing freshness, memory usage, and hit rate.

The three primary write strategies are cache-aside (lazy loading), write-through, and write-behind (write-back). Cache-aside loads data into the cache only on a miss, keeping the cache lean but risking a thundering herd on cold starts. Write-through writes to the cache and database synchronously, guaranteeing consistency but adding write latency. Write-behind writes to the cache immediately and asynchronously flushes to the database, offering the lowest latency but risking data loss on crash.

Eviction policies determine which entries are removed when the cache is full. LRU (Least Recently Used) evicts the entry that has not been accessed for the longest time and is the most common default. LFU (Least Frequently Used) evicts the entry with the fewest accesses, which is better for workloads with long-term popular items. TTL-based expiry proactively removes stale data and is often combined with LRU.

## Key Concepts

### Cache-Aside (Lazy Loading)

The application first checks the cache. On a miss it reads from the database, stores the result in the cache, and returns it. This keeps the cache populated only with actually requested data but requires the application to manage cache invalidation explicitly. It is the most widely used strategy because of its simplicity and efficiency.

### Write-Through & Write-Behind

Write-through updates the cache and the database together on every write, providing strong consistency at the cost of higher write latency. Write-behind (write-back) updates the cache immediately and batches writes to the database asynchronously, dramatically reducing write latency but introducing a window of potential data loss if the cache node crashes before flushing.

### Eviction Policies

LRU evicts the least recently accessed item and works well for recency-biased workloads. LFU tracks access frequency and keeps long-term popular items longer, which is useful for CDN caches. Random eviction is surprisingly effective in practice for uniform access patterns. Most systems combine TTL-based expiry with LRU to bound staleness.

### Cache Invalidation

Invalidation is the hardest problem in caching. Strategies include TTL-based expiry (simple but may serve stale data), event-driven invalidation (publish an event on write to purge or refresh the cache), and versioned keys (append a version number to the cache key so new versions automatically miss). Thundering herd protection (cache stampede locks) prevents many simultaneous misses from overwhelming the database.

### Redis vs Memcached

Memcached is a pure in-memory key-value store focused on simplicity and raw speed for caching use cases. Redis adds persistence, data structures (lists, sets, sorted sets, hashes), Lua scripting, pub/sub, and clustering. Choose Memcached for simple, high-throughput caching; choose Redis when you need richer data structures, persistence, or features like rate limiting and leaderboard scoring.

## Best Practices

- Always set a TTL on cache entries to prevent serving indefinitely stale data.
- Use cache-aside as the default strategy unless write latency is the bottleneck.
- Implement cache stampede protection using probabilistic early expiry or distributed locks.
- Monitor cache hit rate — a rate below 80% usually indicates misconfigured TTLs or poor key design.
- Design cache keys to be deterministic, human-readable, and scoped (e.g., user:{id}:profile).

## Common Interview Questions

- [ ] Compare cache-aside, write-through, and write-behind caching strategies with trade-offs.
- [ ] How would you prevent a cache stampede (thundering herd) on a popular key expiring?
- [ ] When would you choose Redis over Memcached, and why?
- [ ] How do you ensure cache consistency when the underlying data changes?
- [ ] Describe how a multi-layer caching architecture (CDN → app cache → DB cache) works.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CDN](../concepts/cdn.md)
- [Consistent Hashing](../concepts/consistent_hashing.md)
- [Load Balancing](../concepts/load_balancing.md)
