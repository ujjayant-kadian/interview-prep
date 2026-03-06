# System Design

## Interview Framework

Follow these steps during a system design interview:

### Step 1: Requirements Clarification (3-5 min)
- **Functional requirements**: What should the system do?
- **Non-functional requirements**: Scale, latency, availability, consistency
- **Out of scope**: What are we NOT designing?

### Step 2: Back-of-the-Envelope Estimation (3-5 min)
- Daily active users (DAU)
- Read/write ratio
- Storage needs (per record x records x retention)
- Bandwidth / QPS (queries per second)

### Step 3: API Design (3-5 min)
- Define the core API endpoints (REST or RPC)
- Input parameters, response format
- Authentication / rate limiting

### Step 4: Data Model (5 min)
- Identify main entities and relationships
- Choose SQL vs NoSQL (and justify)
- Schema design, indexing strategy

### Step 5: High-Level Design (10 min)
- Draw the architecture: clients, load balancers, app servers, databases, caches, queues
- Explain the data flow for primary use cases

### Step 6: Deep Dives (10-15 min)
- Interviewer picks components to drill into
- Discuss trade-offs, failure scenarios, bottlenecks

## Key Concepts

Study notes go in `concepts/`. Suggested topics:

| Concept | File |
|---------|------|
| CAP Theorem | `concepts/cap_theorem.md` |
| Load Balancing | `concepts/load_balancing.md` |
| Caching (Redis, Memcached) | `concepts/caching.md` |
| Database Sharding & Replication | `concepts/sharding_replication.md` |
| Message Queues (Kafka, RabbitMQ) | `concepts/message_queues.md` |
| Consistent Hashing | `concepts/consistent_hashing.md` |
| Rate Limiting | `concepts/rate_limiting.md` |
| CDN | `concepts/cdn.md` |
| Microservices vs Monolith | `concepts/microservices.md` |
| SQL vs NoSQL | `concepts/sql_vs_nosql.md` |

## Classic Problems

Practice designs go in `problems/`. Suggested problems:

| Problem | File |
|---------|------|
| URL Shortener (TinyURL) | `problems/url_shortener.md` |
| Chat / Messaging System | `problems/chat_system.md` |
| News Feed (Twitter/Facebook) | `problems/news_feed.md` |
| Web Crawler | `problems/web_crawler.md` |
| Notification System | `problems/notification_system.md` |
| Rate Limiter | `problems/rate_limiter.md` |
| Search Autocomplete | `problems/autocomplete.md` |
| Distributed Key-Value Store | `problems/kv_store.md` |
| Video Streaming (YouTube) | `problems/video_streaming.md` |
| Ride Sharing (Uber) | `problems/ride_sharing.md` |

Create each file as you study the topic. Use the framework above to structure your notes.
