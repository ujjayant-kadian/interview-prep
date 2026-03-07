# News Feed (Twitter/Facebook)

## Overview

Design a social media news feed that aggregates posts from users you follow, ranks them by relevance or recency, and delivers them in near-real-time. The system must support users with millions of followers (celebrities), handle billions of feed reads per day, and surface fresh content within seconds of posting.

The central design challenge is the fan-out strategy: fan-out on write pre-computes each follower's feed at post time, providing instant reads but expensive writes for popular users. Fan-out on read computes the feed at read time by fetching recent posts from all followed users, reducing write cost but increasing read latency. Most production systems use a hybrid approach.

## Key Concepts

### Fan-Out on Write vs Read

Fan-out on write pushes a new post into every follower's pre-computed feed cache at write time. This makes reads O(1) but writes O(N_followers), which is expensive for users with millions of followers. Fan-out on read computes the feed at read time by merging recent posts from followed users. Twitter uses a hybrid: fan-out on write for normal users and fan-out on read for celebrities.

### Feed Ranking

A ranking service scores posts using features like recency, engagement (likes, comments, shares), user affinity (interaction frequency with the author), content type, and trending signals. Machine learning models predict the probability that a user will engage with each candidate post. The ranked list is then paginated and served to the client.

### Feed Cache

Each user's feed is cached as an ordered list of post IDs in Redis or Memcached. The list is truncated to the most recent N posts (e.g., 800). On read, the service fetches post details (text, images, author info) from a separate post store via batch lookups. Cache misses trigger a fan-out on read to regenerate the feed.

### Post Storage & Media

Posts are stored in a sharded relational or NoSQL database keyed by post_id. Media (images, videos) are stored in object storage (S3) with CDN distribution. Post metadata (author, timestamp, engagement counts) is denormalised for fast retrieval. Engagement counts may be stored separately and updated asynchronously to avoid write contention.

## Best Practices

- Use a hybrid fan-out strategy: push for normal users, pull for celebrities.
- Cache pre-computed feeds in Redis with a TTL and lazy regeneration on miss.
- Paginate feed responses using cursor-based pagination (not offset) for consistency under concurrent writes.
- Store media in object storage with CDN caching rather than in the database.
- Decouple ranking from retrieval — generate candidate posts first, then rank and filter.

## Common Interview Questions

- [ ] How would you handle fan-out for a user with 10 million followers?
- [ ] Describe the trade-offs between fan-out on write and fan-out on read.
- [ ] How would you design the feed ranking algorithm?
- [ ] How do you ensure a user sees new posts within seconds of them being published?
- [ ] How would you handle pagination in a feed where new posts are continuously added?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Caching](../concepts/caching.md)
- [Message Queues](../concepts/message_queues.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
