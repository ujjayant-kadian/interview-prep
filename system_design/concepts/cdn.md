# CDN

## Overview

A Content Delivery Network (CDN) is a geographically distributed network of edge servers that cache and serve content close to end users, reducing latency and offloading traffic from the origin server. CDNs are essential for serving static assets (images, CSS, JavaScript), streaming media, and accelerating dynamic API responses. Major providers include CloudFront, Cloudflare, Akamai, and Fastly.

CDNs operate in two modes. A pull CDN fetches content from the origin on the first request and caches it at the edge; subsequent requests are served from the cache until the TTL expires. A push CDN requires the origin to proactively upload content to the edge servers, giving finer control over what is cached but requiring more operational overhead. Most modern CDNs use pull with intelligent prefetching.

Cache invalidation is the primary operational challenge. Strategies include TTL-based expiry, versioned URLs (appending a content hash to the filename so new versions are treated as new resources), and purge APIs that immediately remove cached content. DNS-based routing and anycast direct users to the nearest edge server, minimising round-trip latency.

## Key Concepts

### Edge Servers

Edge servers are CDN nodes deployed in points of presence (PoPs) around the world. Each edge server caches copies of content and serves requests from users in its geographic region. This reduces latency by eliminating long round trips to the origin. Edge servers can also perform SSL termination, compression, and DDoS mitigation.

### Cache Invalidation

When content changes at the origin, stale cached copies must be invalidated. TTL-based expiry is the simplest approach — set a Cache-Control max-age header and let edge caches expire naturally. Versioned URLs (e.g., app.abc123.js) sidestep invalidation entirely because the URL changes with the content. Purge APIs allow immediate invalidation of specific URLs or patterns but can take seconds to propagate globally.

### Push vs Pull CDN

Pull CDNs fetch content from the origin on demand and cache it — this is zero-config and works well for content with varying popularity. Push CDNs require the origin to upload content proactively — this is better for large files (video segments) or content that must be available at all edges before the first request. Most CDNs support both modes.

### DNS-Based Routing & Anycast

GeoDNS resolves a domain to the IP address of the nearest edge server based on the client's DNS resolver location. Anycast assigns the same IP address to multiple edge servers and lets BGP routing direct packets to the closest one. Anycast provides faster failover and simpler DNS configuration compared to GeoDNS.

## Best Practices

- Use versioned filenames for static assets to enable aggressive caching with long TTLs.
- Set appropriate Cache-Control headers — immutable for versioned assets, short max-age for dynamic content.
- Use a pull CDN by default; switch to push only for large pre-published content like video libraries.
- Enable gzip/brotli compression at the edge to reduce transfer sizes.
- Monitor cache hit ratio per PoP — a low ratio indicates misconfigured caching rules.

## Common Interview Questions

- [ ] How does a CDN reduce latency for users in different geographic regions?
- [ ] Compare push and pull CDN models with use cases for each.
- [ ] How would you handle cache invalidation for a frequently updated API response?
- [ ] What is the difference between GeoDNS and anycast routing?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Caching](../concepts/caching.md)
- [Load Balancing](../concepts/load_balancing.md)
- [Video Streaming (YouTube)](../problems/video_streaming.md)
