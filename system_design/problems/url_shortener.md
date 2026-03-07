# URL Shortener (TinyURL)

## Overview

Design a URL-shortening service like TinyURL or bit.ly that takes a long URL and returns a short, unique alias (e.g., short.url/abc123). When a user visits the short URL, the service redirects them to the original long URL. The system must handle massive read traffic (100:1 read-to-write ratio), generate globally unique short codes, and store billions of URL mappings.

Key challenges include choosing an encoding scheme for short codes (base62 for human-readable alphanumeric strings), preventing collisions, handling custom aliases, supporting analytics (click tracking, geographic data), and deciding on expiration policies for old links.

## Key Concepts

### URL Encoding

Use base62 encoding (a-z, A-Z, 0-9) to generate short codes. A 7-character base62 string provides 62^7 ≈ 3.5 trillion unique combinations, sufficient for most scales. Codes can be generated from an auto-increment counter (simple but predictable), a hash of the long URL (allows deduplication), or a pre-generated key service (avoids collisions at write time).

### Key Generation Service

A dedicated service pre-generates unique keys and hands them out on demand. This avoids collision checks at write time and decouples key generation from the main application. The service maintains a pool of unused keys in a database and marks them as used when assigned. Two pools (used and unused) with atomic swap operations ensure high throughput.

### Read-Heavy Architecture

With a 100:1 read-to-write ratio, the system is heavily read-optimised. A multi-layer caching strategy is essential: an application-level cache (Redis or Memcached) stores hot URL mappings, and a CDN can cache HTTP 301/302 redirects at the edge. Database reads are partitioned by short code hash across shards.

### Redirection: 301 vs 302

HTTP 301 (permanent redirect) is cacheable by browsers and CDNs, reducing server load but preventing click tracking after the first visit. HTTP 302 (temporary redirect) forces every visit through the server, enabling accurate analytics. Choose based on whether analytics or reduced load is more important.

## Best Practices

- Use a key generation service to avoid collision checks and simplify writes.
- Cache popular short-to-long URL mappings in Redis with a high TTL.
- Use HTTP 302 redirects if analytics are required; HTTP 301 if reducing server load is the priority.
- Support custom aliases but validate them for uniqueness and content policy.
- Implement URL expiration with a background cleanup job to reclaim storage.

## Common Interview Questions

- [ ] How would you generate globally unique short codes without collisions?
- [ ] What database schema and partitioning strategy would you use?
- [ ] How would you handle analytics — tracking clicks, referrers, and geographic data?
- [ ] What is the trade-off between 301 and 302 redirects for a URL shortener?
- [ ] How would you scale the system to handle 10 billion URLs?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Caching](../concepts/caching.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
- [Consistent Hashing](../concepts/consistent_hashing.md)
