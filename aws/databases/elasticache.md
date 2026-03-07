# ElastiCache

## Overview

Amazon ElastiCache is a fully managed in-memory data store and cache service compatible with Redis and Memcached. It provides sub-millisecond latency for caching use cases, reducing load on databases and improving application performance. ElastiCache handles node provisioning, software patching, failure detection, and recovery, allowing you to focus on building your application.

ElastiCache supports two engines: Redis and Memcached. Redis is the more feature-rich option, supporting complex data structures (strings, hashes, lists, sets, sorted sets, bitmaps, streams), persistence (snapshots and AOF), replication (primary with up to 5 read replicas), automatic failover with Multi-AZ, pub/sub messaging, Lua scripting, and transactions. Memcached is simpler, supporting only string key-value pairs, and is designed for pure caching with multi-threaded performance and horizontal scaling through sharding.

Common caching strategies include lazy loading (cache-aside), where the application reads from cache first and loads from the database on a miss; write-through, where data is written to both the cache and database simultaneously; and write-behind (write-back), where data is written to cache immediately and flushed to the database asynchronously. ElastiCache for Redis supports cluster mode, which partitions data across multiple shards for horizontal scaling, and Global Datastore for cross-region replication.

## Key Concepts

### Redis vs Memcached

Redis supports rich data structures (strings, hashes, lists, sets, sorted sets, HyperLogLogs, streams), persistence, replication, automatic failover, pub/sub, Lua scripting, and transactions. It is suitable for caching, session management, leaderboards, real-time analytics, and message queues. Memcached is a simpler, multi-threaded cache that supports only string key-value pairs with no persistence or replication. Choose Memcached for simple caching of database queries or web pages where you need maximum memory efficiency and horizontal scaling.

### Caching Strategies: Lazy Loading

Lazy loading (also called cache-aside or read-through) loads data into the cache only when it is requested. On a cache hit, the application returns the cached data. On a cache miss, the application reads from the database, writes the result to the cache, and returns it. Pros: only requested data is cached (no wasted space), cache failures are not fatal (just slower). Cons: cache miss penalty (extra round trip), stale data if the database changes without invalidating the cache.

### Caching Strategies: Write-Through

Write-through writes data to the cache and the database simultaneously whenever data is written. This ensures the cache is always up to date with the database. Pros: cache data is never stale, read performance is always fast (no misses for recently written data). Cons: write penalty (every write operation is slower because it writes to both cache and database), cache may contain data that is never read (wasting cache memory). Write-through is often combined with lazy loading and TTL-based expiration.

### Cluster Mode

ElastiCache for Redis cluster mode partitions data across up to 500 shards, each with a primary and up to 5 replicas. Data is distributed using hash slots (16,384 slots divided among shards). Cluster mode enables horizontal scaling beyond the memory capacity of a single node and distributes write load across multiple primaries. Online resharding allows adding or removing shards without downtime. Non-cluster mode (replication group) has a single shard with a primary and replicas — it is simpler but limited to the memory of one node.

## Best Practices

- Use Redis for most use cases due to its richer feature set; use Memcached only for simple string caching at maximum throughput.
- Combine lazy loading with TTL-based expiration to keep cache data reasonably fresh without write-through overhead.
- Enable Multi-AZ with automatic failover for Redis to ensure cache availability during node or AZ failures.
- Monitor cache hit rate and eviction metrics — a low hit rate means the cache is not effective, and high evictions indicate the cache is too small.

## Common Interview Questions

- [ ] Compare Redis and Memcached. When would you choose one over the other?
- [ ] Explain the lazy loading and write-through caching strategies. What are the pros and cons of each?
- [ ] How would you handle cache invalidation in a distributed system using ElastiCache?
- [ ] What is ElastiCache for Redis cluster mode? How does data partitioning work across shards?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [DynamoDB](../databases/dynamodb.md)
- [RDS](../databases/rds.md)
- [EC2](../compute/ec2.md)
