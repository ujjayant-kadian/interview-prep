"""System design interview preparation — concepts and classic problems."""

SECTION = {
    "base_dir": "system_design",
    "title": "System Design",
    "description": (
        "Core distributed-systems concepts and classic design problems frequently "
        "asked in senior-level interviews. Study the concepts first, then practice "
        "applying them to the design problems."
    ),
    "categories": {
        "concepts": {
            "title": "Core Concepts",
            "topics": [
                # ── CAP Theorem ────────────────────────────────────────
                {
                    "filename": "cap_theorem.md",
                    "title": "CAP Theorem",
                    "overview": (
                        "The CAP theorem, proposed by Eric Brewer in 2000 and later "
                        "proved by Gilbert and Lynch, states that a distributed data "
                        "store can provide at most two of three guarantees "
                        "simultaneously: Consistency (every read returns the most "
                        "recent write), Availability (every request receives a "
                        "non-error response), and Partition Tolerance (the system "
                        "continues to operate despite network partitions between "
                        "nodes). Because network partitions are inevitable in any "
                        "distributed system, the practical choice is between CP and "
                        "AP configurations.\n\n"
                        "In a CP system the cluster refuses to serve requests (or "
                        "returns errors) when it cannot guarantee consistency during "
                        "a partition, whereas an AP system continues to serve "
                        "potentially stale data. Most modern databases sit on a "
                        "spectrum: for example, MongoDB defaults to CP behaviour "
                        "with its primary-election model, while Cassandra defaults "
                        "to AP with tunable consistency. Understanding CAP is the "
                        "foundation for making informed trade-offs when designing "
                        "any distributed storage layer.\n\n"
                        "It is important to note that CAP does not mean you must "
                        "permanently sacrifice one property. Systems can be tuned "
                        "per-operation: Cassandra lets you choose consistency levels "
                        "per query, and CockroachDB prioritises consistency but "
                        "degrades availability only during partitions. The PACELC "
                        "extension adds that even without partitions, there is a "
                        "latency-versus-consistency trade-off."
                    ),
                    "key_concepts": [
                        (
                            "Consistency",
                            "In the CAP sense, consistency means linearisability: "
                            "once a write completes, every subsequent read from any "
                            "node returns that value or a newer one. This is "
                            "stronger than eventual consistency and requires "
                            "coordination such as consensus protocols (Paxos, Raft) "
                            "or synchronous replication, both of which add latency.",
                        ),
                        (
                            "Availability",
                            "Every non-failing node must return a response for every "
                            "request in a finite amount of time. In practice this "
                            "means every replica can independently serve reads and "
                            "writes. Highly available systems replicate data across "
                            "multiple nodes so that individual failures do not cause "
                            "downtime, but they may serve stale data during "
                            "partitions.",
                        ),
                        (
                            "Partition Tolerance",
                            "A network partition occurs when communication between "
                            "subsets of nodes is lost. Partition tolerance means the "
                            "system continues to function despite arbitrary message "
                            "loss between nodes. Since partitions are unavoidable in "
                            "real networks (hardware failures, cable cuts, cloud "
                            "availability-zone splits), every production distributed "
                            "system must be partition-tolerant, leaving the real "
                            "design choice as CP vs AP.",
                        ),
                        (
                            "CP vs AP Trade-offs",
                            "CP systems (e.g., ZooKeeper, etcd, HBase) sacrifice "
                            "availability during partitions to guarantee strong "
                            "consistency — ideal for coordination services, leader "
                            "election, and distributed locks. AP systems "
                            "(e.g., Cassandra, DynamoDB, CouchDB) sacrifice "
                            "consistency for availability — suitable for shopping "
                            "carts, session stores, and social media feeds where "
                            "brief staleness is acceptable.",
                        ),
                        (
                            "PACELC Extension",
                            "PACELC extends CAP by observing that even when the "
                            "system is running normally (no partition), there is "
                            "still a trade-off between latency and consistency. A "
                            "system that is PA/EL (partition → available, else → "
                            "low latency) like Cassandra will always favour speed, "
                            "while a PC/EC system like VoltDB always favours "
                            "consistency regardless of conditions.",
                        ),
                    ],
                    "best_practices": [
                        "Identify per-feature consistency needs instead of choosing a single global mode.",
                        "Use tunable consistency (e.g., Cassandra's quorum reads) to balance latency and correctness per query.",
                        "Design idempotent operations so that retries during partition recovery do not cause data corruption.",
                        "Monitor replication lag as a key metric — it is the practical measure of 'how inconsistent' your AP system is.",
                    ],
                    "interview_questions": [
                        "Can a distributed system guarantee all three CAP properties? Why or why not?",
                        "How does Cassandra allow you to tune consistency on a per-query basis?",
                        "What is the PACELC theorem and how does it extend CAP?",
                        "Give an example of a feature where you would choose CP over AP, and vice versa.",
                        "How do consensus protocols like Raft ensure consistency during leader election?",
                    ],
                    "related": [
                        ("SQL vs NoSQL", "../concepts/sql_vs_nosql.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                        ("Distributed Key-Value Store", "../problems/kv_store.md"),
                    ],
                },
                # ── Load Balancing ─────────────────────────────────────
                {
                    "filename": "load_balancing.md",
                    "title": "Load Balancing",
                    "overview": (
                        "A load balancer distributes incoming network traffic across "
                        "a pool of backend servers to improve throughput, reduce "
                        "latency, and ensure no single server becomes a bottleneck. "
                        "Load balancers operate at different layers of the OSI "
                        "model: Layer 4 (transport) balancers route TCP/UDP "
                        "connections based on IP and port, while Layer 7 "
                        "(application) balancers inspect HTTP headers, cookies, or "
                        "URL paths to make smarter routing decisions such as "
                        "sticky sessions and content-based routing.\n\n"
                        "Choosing the right load-balancing algorithm is critical. "
                        "Round robin is the simplest, distributing requests "
                        "sequentially. Least connections sends traffic to the "
                        "server with the fewest active connections, which handles "
                        "variable request durations well. Weighted variants let you "
                        "account for heterogeneous hardware. Consistent hashing "
                        "maps requests to servers in a way that minimises "
                        "redistribution when servers are added or removed — "
                        "essential for stateful workloads.\n\n"
                        "Health checks are the other essential ingredient. Active "
                        "health checks periodically probe servers with HTTP pings "
                        "or TCP handshakes, while passive checks monitor real "
                        "traffic for error rates. Together they allow the balancer "
                        "to remove unhealthy servers from the pool automatically "
                        "and re-add them once they recover."
                    ),
                    "key_concepts": [
                        (
                            "L4 vs L7 Load Balancing",
                            "L4 balancers operate at the transport layer and route "
                            "entire TCP connections without inspecting payloads, "
                            "making them extremely fast and suitable for non-HTTP "
                            "protocols. L7 balancers terminate HTTP connections and "
                            "can inspect headers, cookies, and URI paths to make "
                            "content-aware routing decisions. L7 enables features "
                            "like A/B testing, canary deployments, and SSL "
                            "termination at the balancer.",
                        ),
                        (
                            "Algorithms",
                            "Round robin distributes requests in order; weighted "
                            "round robin assigns more traffic to more capable "
                            "servers. Least connections routes to the server with "
                            "the fewest active requests. IP hash uses the client IP "
                            "to consistently map to the same server, providing "
                            "session affinity without cookies. Consistent hashing "
                            "minimises disruption when the server pool changes.",
                        ),
                        (
                            "Health Checks",
                            "Active health checks send periodic probes (HTTP GET to "
                            "a /health endpoint, TCP connect, or custom script) and "
                            "mark a server as unhealthy after a configurable number "
                            "of failures. Passive health checks monitor live traffic "
                            "and flag servers that return excessive 5xx errors or "
                            "time out. Combining both approaches provides fast "
                            "detection with low overhead.",
                        ),
                        (
                            "Global vs Local Load Balancing",
                            "Local load balancers distribute traffic within a single "
                            "data centre. Global (GSLB) load balancers distribute "
                            "traffic across multiple regions using DNS-based "
                            "routing, anycast, or GeoDNS. This provides disaster "
                            "recovery and latency-optimised routing by directing "
                            "users to the nearest healthy data centre.",
                        ),
                    ],
                    "best_practices": [
                        "Use L7 load balancing for HTTP workloads to enable path-based routing and SSL termination.",
                        "Implement both active and passive health checks with reasonable thresholds to avoid flapping.",
                        "Enable connection draining so in-flight requests complete before a server is removed.",
                        "Use consistent hashing for cache-layer load balancing to preserve cache hit rates during scaling.",
                    ],
                    "interview_questions": [
                        "What is the difference between L4 and L7 load balancing, and when would you choose each?",
                        "How does consistent hashing improve load balancing for stateful services?",
                        "Describe how health checks prevent sending traffic to a failed server.",
                        "How would you design a global load-balancing strategy for a multi-region application?",
                    ],
                    "related": [
                        ("Consistent Hashing", "../concepts/consistent_hashing.md"),
                        ("CDN", "../concepts/cdn.md"),
                        ("Rate Limiting", "../concepts/rate_limiting.md"),
                    ],
                },
                # ── Caching ────────────────────────────────────────────
                {
                    "filename": "caching.md",
                    "title": "Caching",
                    "overview": (
                        "Caching stores copies of frequently accessed data in a "
                        "faster storage layer to reduce latency and offload the "
                        "primary data store. In a typical web architecture, caching "
                        "can exist at every layer: browser cache, CDN edge cache, "
                        "application-level cache (Redis, Memcached), and database "
                        "query cache. Choosing the right caching strategy and "
                        "eviction policy is key to balancing freshness, memory "
                        "usage, and hit rate.\n\n"
                        "The three primary write strategies are cache-aside "
                        "(lazy loading), write-through, and write-behind "
                        "(write-back). Cache-aside loads data into the cache only on "
                        "a miss, keeping the cache lean but risking a thundering "
                        "herd on cold starts. Write-through writes to the cache and "
                        "database synchronously, guaranteeing consistency but adding "
                        "write latency. Write-behind writes to the cache immediately "
                        "and asynchronously flushes to the database, offering the "
                        "lowest latency but risking data loss on crash.\n\n"
                        "Eviction policies determine which entries are removed when "
                        "the cache is full. LRU (Least Recently Used) evicts the "
                        "entry that has not been accessed for the longest time and "
                        "is the most common default. LFU (Least Frequently Used) "
                        "evicts the entry with the fewest accesses, which is better "
                        "for workloads with long-term popular items. TTL-based "
                        "expiry proactively removes stale data and is often combined "
                        "with LRU."
                    ),
                    "key_concepts": [
                        (
                            "Cache-Aside (Lazy Loading)",
                            "The application first checks the cache. On a miss it "
                            "reads from the database, stores the result in the "
                            "cache, and returns it. This keeps the cache populated "
                            "only with actually requested data but requires the "
                            "application to manage cache invalidation explicitly. "
                            "It is the most widely used strategy because of its "
                            "simplicity and efficiency.",
                        ),
                        (
                            "Write-Through & Write-Behind",
                            "Write-through updates the cache and the database "
                            "together on every write, providing strong consistency "
                            "at the cost of higher write latency. Write-behind "
                            "(write-back) updates the cache immediately and batches "
                            "writes to the database asynchronously, dramatically "
                            "reducing write latency but introducing a window of "
                            "potential data loss if the cache node crashes before "
                            "flushing.",
                        ),
                        (
                            "Eviction Policies",
                            "LRU evicts the least recently accessed item and works "
                            "well for recency-biased workloads. LFU tracks access "
                            "frequency and keeps long-term popular items longer, "
                            "which is useful for CDN caches. Random eviction is "
                            "surprisingly effective in practice for uniform access "
                            "patterns. Most systems combine TTL-based expiry with "
                            "LRU to bound staleness.",
                        ),
                        (
                            "Cache Invalidation",
                            "Invalidation is the hardest problem in caching. "
                            "Strategies include TTL-based expiry (simple but may "
                            "serve stale data), event-driven invalidation "
                            "(publish an event on write to purge or refresh the "
                            "cache), and versioned keys (append a version number to "
                            "the cache key so new versions automatically miss). "
                            "Thundering herd protection (cache stampede locks) "
                            "prevents many simultaneous misses from overwhelming "
                            "the database.",
                        ),
                        (
                            "Redis vs Memcached",
                            "Memcached is a pure in-memory key-value store focused "
                            "on simplicity and raw speed for caching use cases. "
                            "Redis adds persistence, data structures (lists, sets, "
                            "sorted sets, hashes), Lua scripting, pub/sub, and "
                            "clustering. Choose Memcached for simple, high-throughput "
                            "caching; choose Redis when you need richer data "
                            "structures, persistence, or features like rate limiting "
                            "and leaderboard scoring.",
                        ),
                    ],
                    "best_practices": [
                        "Always set a TTL on cache entries to prevent serving indefinitely stale data.",
                        "Use cache-aside as the default strategy unless write latency is the bottleneck.",
                        "Implement cache stampede protection using probabilistic early expiry or distributed locks.",
                        "Monitor cache hit rate — a rate below 80% usually indicates misconfigured TTLs or poor key design.",
                        "Design cache keys to be deterministic, human-readable, and scoped (e.g., user:{id}:profile).",
                    ],
                    "interview_questions": [
                        "Compare cache-aside, write-through, and write-behind caching strategies with trade-offs.",
                        "How would you prevent a cache stampede (thundering herd) on a popular key expiring?",
                        "When would you choose Redis over Memcached, and why?",
                        "How do you ensure cache consistency when the underlying data changes?",
                        "Describe how a multi-layer caching architecture (CDN → app cache → DB cache) works.",
                    ],
                    "related": [
                        ("CDN", "../concepts/cdn.md"),
                        ("Consistent Hashing", "../concepts/consistent_hashing.md"),
                        ("Load Balancing", "../concepts/load_balancing.md"),
                    ],
                },
                # ── Sharding & Replication ─────────────────────────────
                {
                    "filename": "sharding_replication.md",
                    "title": "Database Sharding & Replication",
                    "overview": (
                        "As data volume and query load exceed what a single database "
                        "server can handle, two fundamental scaling strategies come "
                        "into play: sharding (horizontal partitioning) splits data "
                        "across multiple independent database instances, while "
                        "replication copies data to multiple nodes for redundancy "
                        "and read scalability. Most large-scale systems combine "
                        "both: data is sharded across clusters, and each shard is "
                        "replicated for fault tolerance.\n\n"
                        "Sharding distributes rows across shards based on a shard "
                        "key. Choosing the right shard key is the single most "
                        "important decision — a poor key leads to hot spots where "
                        "one shard receives disproportionate traffic. Range-based "
                        "sharding maps contiguous key ranges to shards, enabling "
                        "efficient range queries but risking hot spots on "
                        "sequential keys. Hash-based sharding distributes keys "
                        "uniformly but sacrifices range query efficiency.\n\n"
                        "Replication can follow master-slave (primary-replica) or "
                        "master-master (multi-primary) topologies. Master-slave is "
                        "simpler: the primary handles writes and replicates to "
                        "read-only replicas, providing read scalability and failover "
                        "capability. Master-master allows writes on any node but "
                        "introduces conflict resolution complexity. Synchronous "
                        "replication guarantees consistency but adds latency; "
                        "asynchronous replication is faster but risks data loss on "
                        "primary failure."
                    ),
                    "key_concepts": [
                        (
                            "Horizontal vs Vertical Sharding",
                            "Vertical sharding splits a database by table or feature "
                            "(e.g., users table on one server, orders on another). "
                            "Horizontal sharding splits a single table's rows across "
                            "multiple servers using a shard key. Vertical sharding "
                            "is simpler but eventually each table outgrows a single "
                            "server, making horizontal sharding necessary for true "
                            "scale.",
                        ),
                        (
                            "Shard Key Selection",
                            "The shard key determines which shard stores each row. "
                            "An ideal shard key distributes data and traffic evenly, "
                            "supports the most common query patterns without cross-"
                            "shard joins, and has high cardinality. User ID is a "
                            "common choice for user-centric applications. Compound "
                            "shard keys (e.g., tenant_id + timestamp) can balance "
                            "distribution and query locality.",
                        ),
                        (
                            "Master-Slave Replication",
                            "A single primary node handles all writes and "
                            "replicates changes to one or more read-only replicas. "
                            "Read traffic can be distributed across replicas, "
                            "dramatically increasing read throughput. On primary "
                            "failure, a replica is promoted. The main drawback is "
                            "replication lag, where replicas may serve slightly "
                            "stale data.",
                        ),
                        (
                            "Master-Master Replication",
                            "Multiple nodes accept writes and replicate to each "
                            "other. This eliminates the single point of failure for "
                            "writes and can reduce write latency for geographically "
                            "distributed users. However, it introduces write "
                            "conflicts that must be resolved via last-write-wins, "
                            "vector clocks, or application-level merge logic. "
                            "Systems like CockroachDB and Galera Cluster use "
                            "consensus protocols to manage multi-primary writes.",
                        ),
                        (
                            "Rebalancing & Resharding",
                            "When shards become uneven due to data growth or traffic "
                            "shifts, data must be redistributed. Online resharding "
                            "tools (e.g., Vitess for MySQL, pg_partman for Postgres) "
                            "move data with minimal downtime using double-write "
                            "strategies or change data capture. Consistent hashing "
                            "minimises the amount of data moved during rebalancing.",
                        ),
                    ],
                    "best_practices": [
                        "Choose a shard key that evenly distributes both data volume and query traffic.",
                        "Prefer hash-based sharding for uniform distribution; use range-based only when range queries are critical.",
                        "Always replicate each shard with at least one replica for fault tolerance.",
                        "Monitor replication lag and set alerts — high lag means reads may return stale data.",
                        "Plan for resharding from day one by keeping the sharding logic in a single abstraction layer.",
                    ],
                    "interview_questions": [
                        "How would you choose a shard key for a multi-tenant SaaS application?",
                        "What are the trade-offs between synchronous and asynchronous replication?",
                        "How do you handle cross-shard queries and joins?",
                        "Describe the process of resharding a live database with minimal downtime.",
                        "When would you choose master-master replication over master-slave?",
                    ],
                    "related": [
                        ("CAP Theorem", "../concepts/cap_theorem.md"),
                        ("Consistent Hashing", "../concepts/consistent_hashing.md"),
                        ("SQL vs NoSQL", "../concepts/sql_vs_nosql.md"),
                        ("Distributed Key-Value Store", "../problems/kv_store.md"),
                    ],
                },
                # ── Message Queues ─────────────────────────────────────
                {
                    "filename": "message_queues.md",
                    "title": "Message Queues",
                    "overview": (
                        "Message queues decouple producers from consumers by "
                        "providing an asynchronous communication channel. A producer "
                        "publishes a message to a queue or topic, and one or more "
                        "consumers process it later. This decoupling improves "
                        "resilience (producers do not block on slow consumers), "
                        "enables independent scaling of each component, and "
                        "smoothes traffic spikes by buffering bursts.\n\n"
                        "Two primary messaging patterns exist: point-to-point "
                        "(each message is consumed by exactly one consumer) and "
                        "publish-subscribe (each message is delivered to all "
                        "subscribers). Kafka combines both via consumer groups: "
                        "within a group, each partition is consumed by one member "
                        "(point-to-point), but multiple groups can independently "
                        "consume the same topic (pub/sub).\n\n"
                        "Delivery guarantees are a critical design dimension. "
                        "At-most-once delivery risks message loss but avoids "
                        "duplicates. At-least-once delivery retries on failure, "
                        "guaranteeing no loss but potentially delivering duplicates "
                        "that consumers must handle idempotently. Exactly-once "
                        "delivery is the strongest guarantee and is achieved by "
                        "Kafka via idempotent producers and transactional writes, "
                        "though it comes with throughput and complexity costs."
                    ),
                    "key_concepts": [
                        (
                            "Kafka",
                            "Apache Kafka is a distributed event-streaming platform "
                            "that stores messages in an ordered, immutable commit "
                            "log partitioned across brokers. It provides high "
                            "throughput (millions of messages per second), strong "
                            "durability via replication, and exactly-once semantics "
                            "with idempotent producers. Kafka is ideal for event "
                            "sourcing, log aggregation, stream processing, and "
                            "data pipelines where ordering and replayability matter.",
                        ),
                        (
                            "RabbitMQ",
                            "RabbitMQ is an AMQP-based message broker that supports "
                            "flexible routing via exchanges (direct, topic, fanout, "
                            "headers). It offers at-least-once delivery with "
                            "acknowledgements, dead letter exchanges for failed "
                            "messages, and priority queues. RabbitMQ is well-suited "
                            "for task queues, RPC-style request/reply, and workloads "
                            "requiring complex routing logic.",
                        ),
                        (
                            "Pub/Sub vs Point-to-Point",
                            "In point-to-point messaging, each message is consumed "
                            "by one consumer, making it ideal for distributing work "
                            "(task queues). In pub/sub, messages are broadcast to "
                            "all subscribers, suitable for event notification and "
                            "fan-out patterns. Many systems support both: SQS is "
                            "point-to-point, SNS is pub/sub, and combining "
                            "SNS → SQS gives fan-out with per-consumer queues.",
                        ),
                        (
                            "Delivery Guarantees",
                            "At-most-once means a message may be lost but is never "
                            "duplicated — achieved by not retrying. At-least-once "
                            "guarantees delivery but may produce duplicates — "
                            "achieved via acknowledgements and retries. Exactly-once "
                            "ensures each message is processed exactly once — "
                            "achieved by combining idempotent producers, "
                            "transactional writes, and consumer offset management. "
                            "In practice, designing idempotent consumers is often "
                            "simpler than achieving true exactly-once.",
                        ),
                        (
                            "Dead Letter Queues",
                            "A dead letter queue (DLQ) captures messages that fail "
                            "processing after a configured number of retries. DLQs "
                            "prevent poison messages from blocking the queue and "
                            "provide a place to inspect, debug, and replay failed "
                            "messages. Both SQS and RabbitMQ support DLQs natively; "
                            "in Kafka, you typically implement a DLQ topic manually.",
                        ),
                    ],
                    "best_practices": [
                        "Design consumers to be idempotent so that at-least-once delivery does not cause side effects.",
                        "Use dead letter queues to isolate and debug messages that repeatedly fail processing.",
                        "Choose Kafka for high-throughput, ordered event streams; RabbitMQ for flexible routing and task queues.",
                        "Set appropriate visibility timeouts and acknowledgement windows to avoid duplicate processing.",
                        "Monitor queue depth and consumer lag — growing backlogs indicate consumers cannot keep up.",
                    ],
                    "interview_questions": [
                        "Compare Kafka and RabbitMQ — when would you choose one over the other?",
                        "How does Kafka achieve exactly-once delivery semantics?",
                        "What is a dead letter queue and why is it important?",
                        "How would you design an event-driven architecture using message queues?",
                        "Describe how consumer groups in Kafka enable both competing consumers and fan-out.",
                    ],
                    "related": [
                        ("Microservices vs Monolith", "../concepts/microservices.md"),
                        ("Notification System", "../problems/notification_system.md"),
                        ("Chat / Messaging System", "../problems/chat_system.md"),
                    ],
                },
                # ── Consistent Hashing ─────────────────────────────────
                {
                    "filename": "consistent_hashing.md",
                    "title": "Consistent Hashing",
                    "overview": (
                        "Consistent hashing is a technique for distributing data "
                        "across a dynamic set of nodes in a way that minimises "
                        "redistribution when nodes are added or removed. In a naive "
                        "hash-mod-N scheme, adding a single server changes the "
                        "mapping for nearly every key. Consistent hashing limits "
                        "the disruption to approximately K/N keys (where K is the "
                        "total number of keys and N is the number of nodes), making "
                        "it essential for distributed caches, databases, and "
                        "content delivery networks.\n\n"
                        "The core idea is to map both keys and nodes onto a fixed "
                        "hash ring (0 to 2^32-1). Each key is assigned to the first "
                        "node encountered clockwise on the ring. When a node is "
                        "added, it takes responsibility for a portion of its "
                        "clockwise neighbour's keys. When a node is removed, its "
                        "keys move to the next node clockwise. This ensures minimal "
                        "key movement.\n\n"
                        "Virtual nodes address the problem of uneven distribution. "
                        "Instead of placing each physical node at one point on the "
                        "ring, it is placed at many (typically 100-200) virtual "
                        "positions. This spreads the load more evenly and allows "
                        "heterogeneous nodes to be assigned more virtual positions "
                        "proportional to their capacity."
                    ),
                    "key_concepts": [
                        (
                            "Hash Ring",
                            "The hash ring is a circular space (typically 0 to "
                            "2^32-1) where both nodes and keys are mapped using a "
                            "hash function like MD5 or SHA-1. A key is assigned to "
                            "the first node found by walking clockwise from the "
                            "key's position. This structure ensures that adding or "
                            "removing a node only affects the keys between it and "
                            "its counter-clockwise neighbour.",
                        ),
                        (
                            "Virtual Nodes",
                            "A single physical node is represented by multiple "
                            "positions (virtual nodes) on the ring. This smooths "
                            "out the distribution, preventing scenarios where one "
                            "node is responsible for a disproportionately large arc. "
                            "More powerful nodes can be assigned more virtual nodes "
                            "to receive a proportionally larger share of traffic. "
                            "DynamoDB and Cassandra both use virtual nodes.",
                        ),
                        (
                            "Rebalancing",
                            "When a node is added to the ring, it takes over a "
                            "portion of the key space from its neighbours. The data "
                            "for those keys must be migrated to the new node. With "
                            "virtual nodes, this load comes from multiple existing "
                            "nodes rather than a single neighbour, preventing any "
                            "one node from bearing the full migration cost. "
                            "Background rebalancing with rate limiting avoids "
                            "impacting production traffic.",
                        ),
                        (
                            "Use Cases",
                            "Consistent hashing is used in distributed caches "
                            "(Memcached client-side sharding), distributed databases "
                            "(DynamoDB, Cassandra), CDN request routing, and load "
                            "balancers for stateful workloads. Any system where the "
                            "set of nodes changes dynamically and key redistribution "
                            "must be minimised benefits from consistent hashing.",
                        ),
                    ],
                    "best_practices": [
                        "Use 100-200 virtual nodes per physical node to achieve a balanced key distribution.",
                        "Choose a hash function with good uniformity (e.g., MurmurHash, xxHash) over cryptographic hashes for speed.",
                        "Implement rebalancing as a background process with rate limiting to avoid impacting latency.",
                        "Store the ring state in a coordination service (e.g., ZooKeeper) so all clients see a consistent view.",
                    ],
                    "interview_questions": [
                        "Why is consistent hashing preferred over hash-mod-N for distributed caches?",
                        "How do virtual nodes solve the load-imbalance problem on a hash ring?",
                        "Describe the data migration process when a new node joins a consistent-hashing ring.",
                        "How does DynamoDB use consistent hashing to partition data?",
                    ],
                    "related": [
                        ("Load Balancing", "../concepts/load_balancing.md"),
                        ("Caching", "../concepts/caching.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                        ("Distributed Key-Value Store", "../problems/kv_store.md"),
                    ],
                },
                # ── Rate Limiting ──────────────────────────────────────
                {
                    "filename": "rate_limiting.md",
                    "title": "Rate Limiting",
                    "overview": (
                        "Rate limiting controls the number of requests a client can "
                        "make to a service within a given time window. It protects "
                        "services from abuse, prevents resource exhaustion, and "
                        "ensures fair usage among clients. Rate limiting is applied "
                        "at multiple layers: API gateways, reverse proxies (Nginx), "
                        "application middleware, and even client-side to self-"
                        "throttle.\n\n"
                        "The four primary algorithms are token bucket, leaky bucket, "
                        "fixed window counter, and sliding window log/counter. Token "
                        "bucket allows bursts up to the bucket capacity while "
                        "refilling at a steady rate — it is the most commonly used "
                        "algorithm (used by AWS API Gateway and Stripe). Leaky "
                        "bucket smooths traffic to a constant output rate. Fixed "
                        "window counters are simple but suffer from boundary "
                        "spikes. Sliding window combines the precision of a log "
                        "with the efficiency of counters.\n\n"
                        "In distributed systems, rate limiting becomes more complex "
                        "because counters must be shared across multiple server "
                        "instances. Redis is the most common backing store, using "
                        "atomic INCR operations with TTL-based key expiry. "
                        "Approaches include centralised Redis counters, local "
                        "counters with periodic sync, and token bucket "
                        "implementations using Redis Lua scripts for atomicity."
                    ),
                    "key_concepts": [
                        (
                            "Token Bucket",
                            "A bucket holds tokens up to a maximum capacity. Each "
                            "request consumes one token. Tokens are refilled at a "
                            "fixed rate. If the bucket is empty, the request is "
                            "rejected or queued. This algorithm naturally allows "
                            "short bursts (up to the bucket size) while maintaining "
                            "a long-term average rate. It is the algorithm behind "
                            "most production API rate limiters.",
                        ),
                        (
                            "Leaky Bucket",
                            "Requests enter a FIFO queue (the bucket). The queue is "
                            "drained at a fixed rate. If the queue is full, incoming "
                            "requests are dropped. Unlike the token bucket, the leaky "
                            "bucket produces a perfectly smooth output rate with no "
                            "bursts. It is often used in network traffic shaping "
                            "where a constant rate is desirable.",
                        ),
                        (
                            "Fixed & Sliding Window",
                            "Fixed window divides time into fixed intervals and "
                            "counts requests per interval. It is simple but allows "
                            "up to 2x the limit at window boundaries. Sliding window "
                            "log tracks each request timestamp, giving perfect "
                            "accuracy but using more memory. Sliding window counter "
                            "approximates the sliding window using a weighted "
                            "combination of the current and previous fixed windows, "
                            "balancing accuracy and efficiency.",
                        ),
                        (
                            "Distributed Rate Limiting",
                            "When multiple application instances share a rate limit, "
                            "the counter must be centralised. Redis is the standard "
                            "choice, using INCR with EXPIRE for fixed windows or "
                            "Lua scripts for token bucket logic. Race conditions are "
                            "avoided by using atomic Redis operations. For ultra-"
                            "high throughput, local counters with periodic sync to "
                            "Redis reduce network calls at the cost of slight "
                            "over-admission.",
                        ),
                    ],
                    "best_practices": [
                        "Use the token bucket algorithm for API rate limiting — it handles bursts gracefully.",
                        "Return HTTP 429 with a Retry-After header so clients can back off intelligently.",
                        "Implement rate limiting at the API gateway layer to protect all downstream services uniformly.",
                        "Use Redis Lua scripts for atomic counter operations to prevent race conditions.",
                        "Apply different rate limits per tier (free, premium, enterprise) using client-specific keys.",
                    ],
                    "interview_questions": [
                        "Compare the token bucket and sliding window algorithms for rate limiting.",
                        "How would you implement distributed rate limiting across multiple server instances?",
                        "What HTTP status code and headers should a rate limiter return to clients?",
                        "How do you handle rate limiting for authenticated vs unauthenticated users?",
                        "Describe a race condition in a naive distributed rate limiter and how to prevent it.",
                    ],
                    "related": [
                        ("Rate Limiter Design", "../problems/rate_limiter.md"),
                        ("Load Balancing", "../concepts/load_balancing.md"),
                        ("Caching", "../concepts/caching.md"),
                    ],
                },
                # ── CDN ────────────────────────────────────────────────
                {
                    "filename": "cdn.md",
                    "title": "CDN",
                    "overview": (
                        "A Content Delivery Network (CDN) is a geographically "
                        "distributed network of edge servers that cache and serve "
                        "content close to end users, reducing latency and offloading "
                        "traffic from the origin server. CDNs are essential for "
                        "serving static assets (images, CSS, JavaScript), streaming "
                        "media, and accelerating dynamic API responses. Major "
                        "providers include CloudFront, Cloudflare, Akamai, and "
                        "Fastly.\n\n"
                        "CDNs operate in two modes. A pull CDN fetches content from "
                        "the origin on the first request and caches it at the edge; "
                        "subsequent requests are served from the cache until the "
                        "TTL expires. A push CDN requires the origin to proactively "
                        "upload content to the edge servers, giving finer control "
                        "over what is cached but requiring more operational "
                        "overhead. Most modern CDNs use pull with intelligent "
                        "prefetching.\n\n"
                        "Cache invalidation is the primary operational challenge. "
                        "Strategies include TTL-based expiry, versioned URLs "
                        "(appending a content hash to the filename so new versions "
                        "are treated as new resources), and purge APIs that "
                        "immediately remove cached content. DNS-based routing and "
                        "anycast direct users to the nearest edge server, "
                        "minimising round-trip latency."
                    ),
                    "key_concepts": [
                        (
                            "Edge Servers",
                            "Edge servers are CDN nodes deployed in points of "
                            "presence (PoPs) around the world. Each edge server "
                            "caches copies of content and serves requests from "
                            "users in its geographic region. This reduces latency "
                            "by eliminating long round trips to the origin. Edge "
                            "servers can also perform SSL termination, compression, "
                            "and DDoS mitigation.",
                        ),
                        (
                            "Cache Invalidation",
                            "When content changes at the origin, stale cached copies "
                            "must be invalidated. TTL-based expiry is the simplest "
                            "approach — set a Cache-Control max-age header and let "
                            "edge caches expire naturally. Versioned URLs (e.g., "
                            "app.abc123.js) sidestep invalidation entirely because "
                            "the URL changes with the content. Purge APIs allow "
                            "immediate invalidation of specific URLs or patterns "
                            "but can take seconds to propagate globally.",
                        ),
                        (
                            "Push vs Pull CDN",
                            "Pull CDNs fetch content from the origin on demand and "
                            "cache it — this is zero-config and works well for "
                            "content with varying popularity. Push CDNs require the "
                            "origin to upload content proactively — this is better "
                            "for large files (video segments) or content that must "
                            "be available at all edges before the first request. "
                            "Most CDNs support both modes.",
                        ),
                        (
                            "DNS-Based Routing & Anycast",
                            "GeoDNS resolves a domain to the IP address of the "
                            "nearest edge server based on the client's DNS "
                            "resolver location. Anycast assigns the same IP address "
                            "to multiple edge servers and lets BGP routing direct "
                            "packets to the closest one. Anycast provides faster "
                            "failover and simpler DNS configuration compared to "
                            "GeoDNS.",
                        ),
                    ],
                    "best_practices": [
                        "Use versioned filenames for static assets to enable aggressive caching with long TTLs.",
                        "Set appropriate Cache-Control headers — immutable for versioned assets, short max-age for dynamic content.",
                        "Use a pull CDN by default; switch to push only for large pre-published content like video libraries.",
                        "Enable gzip/brotli compression at the edge to reduce transfer sizes.",
                        "Monitor cache hit ratio per PoP — a low ratio indicates misconfigured caching rules.",
                    ],
                    "interview_questions": [
                        "How does a CDN reduce latency for users in different geographic regions?",
                        "Compare push and pull CDN models with use cases for each.",
                        "How would you handle cache invalidation for a frequently updated API response?",
                        "What is the difference between GeoDNS and anycast routing?",
                    ],
                    "related": [
                        ("Caching", "../concepts/caching.md"),
                        ("Load Balancing", "../concepts/load_balancing.md"),
                        ("Video Streaming (YouTube)", "../problems/video_streaming.md"),
                    ],
                },
                # ── Microservices vs Monolith ──────────────────────────
                {
                    "filename": "microservices.md",
                    "title": "Microservices vs Monolith",
                    "overview": (
                        "A monolithic architecture packages all application logic — "
                        "UI, business rules, data access — into a single deployable "
                        "unit. It is simple to develop, test, and deploy at small "
                        "scale, but as the codebase and team grow, a monolith "
                        "becomes harder to scale independently, deploy frequently, "
                        "and reason about. A microservices architecture decomposes "
                        "the application into small, independently deployable "
                        "services, each owning its own data and communicating via "
                        "APIs or events.\n\n"
                        "Microservices offer benefits like independent deployment "
                        "(deploy one service without redeploying the whole system), "
                        "technology diversity (each service can use the best "
                        "language/database for its job), and fine-grained scaling "
                        "(scale only the services under load). However, they "
                        "introduce significant operational complexity: distributed "
                        "tracing, service discovery, network latency between "
                        "services, data consistency across service boundaries, "
                        "and the need for an API gateway.\n\n"
                        "Key patterns in microservices include the API gateway "
                        "(single entry point that routes, authenticates, and "
                        "rate-limits), the saga pattern (managing distributed "
                        "transactions across services), the circuit breaker "
                        "(preventing cascading failures), and service discovery "
                        "(allowing services to find each other dynamically). "
                        "Choosing between monolith and microservices depends on "
                        "team size, deployment frequency, and domain complexity."
                    ),
                    "key_concepts": [
                        (
                            "Service Discovery",
                            "In a microservices environment, services are "
                            "dynamically scaled and their network locations change "
                            "frequently. Service discovery allows services to find "
                            "each other by name rather than hardcoded IP addresses. "
                            "Client-side discovery (the client queries a registry "
                            "like Consul or Eureka) and server-side discovery (a "
                            "load balancer queries the registry) are the two main "
                            "approaches. Kubernetes provides built-in service "
                            "discovery via DNS and kube-proxy.",
                        ),
                        (
                            "API Gateway",
                            "An API gateway is a single entry point for all client "
                            "requests. It handles cross-cutting concerns like "
                            "authentication, rate limiting, SSL termination, request "
                            "routing, and response aggregation. Popular "
                            "implementations include Kong, AWS API Gateway, and "
                            "Envoy. Without a gateway, each service must implement "
                            "these concerns independently, leading to duplication "
                            "and inconsistency.",
                        ),
                        (
                            "Saga Pattern",
                            "Distributed transactions across microservices cannot "
                            "use traditional two-phase commit efficiently. The saga "
                            "pattern breaks a transaction into a sequence of local "
                            "transactions, each with a compensating action for "
                            "rollback. Choreography-based sagas use events to "
                            "coordinate steps; orchestration-based sagas use a "
                            "central coordinator. Orchestration is easier to reason "
                            "about; choreography is more loosely coupled.",
                        ),
                        (
                            "Circuit Breaker",
                            "A circuit breaker wraps calls to downstream services "
                            "and monitors for failures. When the failure rate "
                            "exceeds a threshold, the circuit opens and requests "
                            "fail immediately with a fallback response, preventing "
                            "cascading failures and giving the downstream service "
                            "time to recover. After a timeout, the circuit enters "
                            "a half-open state, allowing a few test requests to "
                            "determine if the service has recovered.",
                        ),
                        (
                            "Data Ownership",
                            "Each microservice should own its data and expose it "
                            "only through its API — the database-per-service "
                            "pattern. This prevents tight coupling through shared "
                            "databases and allows each service to choose the storage "
                            "technology best suited to its workload. The trade-off "
                            "is that cross-service queries become harder and "
                            "require API composition or event-driven data "
                            "replication (CQRS).",
                        ),
                    ],
                    "best_practices": [
                        "Start with a modular monolith and extract microservices only when clear boundaries and scaling needs emerge.",
                        "Use an API gateway to centralise authentication, rate limiting, and routing.",
                        "Implement circuit breakers and retries with exponential backoff for all inter-service calls.",
                        "Adopt the database-per-service pattern to enforce loose coupling.",
                        "Invest in observability (distributed tracing, centralised logging, metrics) before splitting into microservices.",
                    ],
                    "interview_questions": [
                        "When would you choose a monolithic architecture over microservices?",
                        "How does the saga pattern handle distributed transactions?",
                        "What is a circuit breaker and how does it prevent cascading failures?",
                        "How do you handle data consistency across microservice boundaries?",
                        "Describe the role of an API gateway in a microservices architecture.",
                    ],
                    "related": [
                        ("Message Queues", "../concepts/message_queues.md"),
                        ("Load Balancing", "../concepts/load_balancing.md"),
                        ("Rate Limiting", "../concepts/rate_limiting.md"),
                    ],
                },
                # ── SQL vs NoSQL ───────────────────────────────────────
                {
                    "filename": "sql_vs_nosql.md",
                    "title": "SQL vs NoSQL",
                    "overview": (
                        "SQL databases (PostgreSQL, MySQL, Oracle) store data in "
                        "tables with predefined schemas and support ACID "
                        "transactions — Atomicity, Consistency, Isolation, "
                        "Durability. They excel at complex queries, joins, and "
                        "use cases where data integrity is paramount, such as "
                        "financial systems. NoSQL databases relax some of these "
                        "guarantees in favour of horizontal scalability, flexible "
                        "schemas, and high write throughput.\n\n"
                        "NoSQL encompasses several data models. Document stores "
                        "(MongoDB, Couchbase) store JSON-like documents and are "
                        "ideal for semi-structured, hierarchical data. Key-value "
                        "stores (Redis, DynamoDB) are the fastest for simple "
                        "lookups by key. Wide-column stores (Cassandra, HBase) "
                        "organise data into column families optimised for write-"
                        "heavy, time-series, or IoT workloads. Graph databases "
                        "(Neo4j, Amazon Neptune) model data as nodes and edges, "
                        "excelling at relationship-heavy queries like social "
                        "networks and recommendation engines.\n\n"
                        "The ACID vs BASE trade-off is central to this decision. "
                        "SQL databases provide ACID guarantees, ensuring every "
                        "transaction is reliable. NoSQL databases often follow BASE "
                        "(Basically Available, Soft state, Eventually consistent), "
                        "trading strong consistency for availability and partition "
                        "tolerance. The right choice depends on your data model, "
                        "query patterns, consistency requirements, and scaling "
                        "needs — and many systems use both (polyglot persistence)."
                    ),
                    "key_concepts": [
                        (
                            "ACID vs BASE",
                            "ACID (Atomicity, Consistency, Isolation, Durability) "
                            "ensures that every transaction either fully completes "
                            "or fully rolls back, maintaining data integrity. BASE "
                            "(Basically Available, Soft state, Eventually consistent) "
                            "accepts that data may be temporarily inconsistent in "
                            "exchange for higher availability and partition "
                            "tolerance. Understanding this spectrum is key to "
                            "choosing the right database for each use case.",
                        ),
                        (
                            "Document Stores",
                            "Document databases like MongoDB store data as "
                            "JSON/BSON documents, allowing nested structures and "
                            "flexible schemas. They are excellent for content "
                            "management, user profiles, and product catalogues "
                            "where the data is naturally hierarchical and the "
                            "schema evolves frequently. Queries are performed on "
                            "document fields, and indexes can be created on any "
                            "nested field.",
                        ),
                        (
                            "Key-Value Stores",
                            "Key-value stores like Redis and DynamoDB map keys to "
                            "opaque values and provide O(1) lookups. They are "
                            "the fastest NoSQL option for simple read/write "
                            "patterns — sessions, shopping carts, caches, and "
                            "feature flags. DynamoDB adds secondary indexes and "
                            "conditional writes for more complex access patterns.",
                        ),
                        (
                            "Wide-Column & Graph Stores",
                            "Wide-column stores (Cassandra, HBase) organise data "
                            "into rows and column families, optimised for write-"
                            "heavy workloads with time-series data or event logs. "
                            "Graph databases (Neo4j, Neptune) use nodes, edges, and "
                            "properties to model and query relationships "
                            "efficiently — ideal for social networks, fraud "
                            "detection, and knowledge graphs where relational joins "
                            "would be prohibitively expensive.",
                        ),
                        (
                            "When to Use Each",
                            "Use SQL when you need ACID transactions, complex joins, "
                            "or have a well-defined relational schema (e-commerce "
                            "orders, banking). Use document stores for flexible "
                            "schemas and hierarchical data. Use key-value stores "
                            "for high-speed caching and simple lookups. Use "
                            "wide-column stores for time-series or write-heavy "
                            "analytics. Use graph stores for relationship-centric "
                            "queries. Many modern systems employ polyglot "
                            "persistence — using different databases for different "
                            "parts of the application.",
                        ),
                    ],
                    "best_practices": [
                        "Default to a relational database unless you have a specific reason to use NoSQL.",
                        "Use polyglot persistence — choose the best storage engine for each workload within the same system.",
                        "Design your NoSQL schema around your query patterns, not your entity relationships.",
                        "Understand the consistency model of your chosen database and design for it explicitly.",
                        "Consider managed services (RDS, DynamoDB, Cosmos DB) to reduce operational burden.",
                    ],
                    "interview_questions": [
                        "When would you choose a NoSQL database over a relational database?",
                        "Explain the difference between ACID and BASE with examples.",
                        "Compare document, key-value, wide-column, and graph data models.",
                        "How do you handle transactions and joins in a NoSQL database?",
                        "What is polyglot persistence and when is it appropriate?",
                    ],
                    "related": [
                        ("CAP Theorem", "../concepts/cap_theorem.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                        ("Distributed Key-Value Store", "../problems/kv_store.md"),
                    ],
                },
            ],
        },
        "problems": {
            "title": "Classic Design Problems",
            "topics": [
                # ── URL Shortener ──────────────────────────────────────
                {
                    "filename": "url_shortener.md",
                    "title": "URL Shortener (TinyURL)",
                    "overview": (
                        "Design a URL-shortening service like TinyURL or bit.ly "
                        "that takes a long URL and returns a short, unique alias "
                        "(e.g., short.url/abc123). When a user visits the short "
                        "URL, the service redirects them to the original long URL. "
                        "The system must handle massive read traffic (100:1 read-to-"
                        "write ratio), generate globally unique short codes, and "
                        "store billions of URL mappings.\n\n"
                        "Key challenges include choosing an encoding scheme for "
                        "short codes (base62 for human-readable alphanumeric "
                        "strings), preventing collisions, handling custom aliases, "
                        "supporting analytics (click tracking, geographic data), "
                        "and deciding on expiration policies for old links."
                    ),
                    "key_concepts": [
                        (
                            "URL Encoding",
                            "Use base62 encoding (a-z, A-Z, 0-9) to generate short "
                            "codes. A 7-character base62 string provides 62^7 ≈ 3.5 "
                            "trillion unique combinations, sufficient for most "
                            "scales. Codes can be generated from an auto-increment "
                            "counter (simple but predictable), a hash of the long "
                            "URL (allows deduplication), or a pre-generated key "
                            "service (avoids collisions at write time).",
                        ),
                        (
                            "Key Generation Service",
                            "A dedicated service pre-generates unique keys and "
                            "hands them out on demand. This avoids collision "
                            "checks at write time and decouples key generation "
                            "from the main application. The service maintains a "
                            "pool of unused keys in a database and marks them as "
                            "used when assigned. Two pools (used and unused) with "
                            "atomic swap operations ensure high throughput.",
                        ),
                        (
                            "Read-Heavy Architecture",
                            "With a 100:1 read-to-write ratio, the system is "
                            "heavily read-optimised. A multi-layer caching strategy "
                            "is essential: an application-level cache (Redis or "
                            "Memcached) stores hot URL mappings, and a CDN can "
                            "cache HTTP 301/302 redirects at the edge. Database "
                            "reads are partitioned by short code hash across shards.",
                        ),
                        (
                            "Redirection: 301 vs 302",
                            "HTTP 301 (permanent redirect) is cacheable by browsers "
                            "and CDNs, reducing server load but preventing click "
                            "tracking after the first visit. HTTP 302 (temporary "
                            "redirect) forces every visit through the server, "
                            "enabling accurate analytics. Choose based on whether "
                            "analytics or reduced load is more important.",
                        ),
                    ],
                    "best_practices": [
                        "Use a key generation service to avoid collision checks and simplify writes.",
                        "Cache popular short-to-long URL mappings in Redis with a high TTL.",
                        "Use HTTP 302 redirects if analytics are required; HTTP 301 if reducing server load is the priority.",
                        "Support custom aliases but validate them for uniqueness and content policy.",
                        "Implement URL expiration with a background cleanup job to reclaim storage.",
                    ],
                    "interview_questions": [
                        "How would you generate globally unique short codes without collisions?",
                        "What database schema and partitioning strategy would you use?",
                        "How would you handle analytics — tracking clicks, referrers, and geographic data?",
                        "What is the trade-off between 301 and 302 redirects for a URL shortener?",
                        "How would you scale the system to handle 10 billion URLs?",
                    ],
                    "related": [
                        ("Caching", "../concepts/caching.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                        ("Consistent Hashing", "../concepts/consistent_hashing.md"),
                    ],
                },
                # ── Chat / Messaging System ────────────────────────────
                {
                    "filename": "chat_system.md",
                    "title": "Chat / Messaging System",
                    "overview": (
                        "Design a real-time messaging system like WhatsApp, Slack, "
                        "or Facebook Messenger supporting one-on-one chats, group "
                        "chats, online presence indicators, message delivery "
                        "receipts (sent, delivered, read), and multimedia sharing. "
                        "The system must handle millions of concurrent WebSocket "
                        "connections, deliver messages in real-time with low "
                        "latency, and persist chat history for offline retrieval.\n\n"
                        "Key challenges include maintaining persistent connections "
                        "at scale (WebSocket or long polling), ordering messages "
                        "correctly across distributed servers, handling offline "
                        "users (store-and-forward), and synchronising state across "
                        "multiple devices for the same user."
                    ),
                    "key_concepts": [
                        (
                            "WebSocket Connections",
                            "WebSockets provide full-duplex, persistent connections "
                            "between the client and server, enabling real-time "
                            "message delivery without polling. Each user maintains "
                            "a WebSocket connection to a chat server. A connection "
                            "manager tracks which server holds each user's "
                            "connection. When a server fails, clients reconnect to "
                            "another server, and the connection manager updates the "
                            "mapping.",
                        ),
                        (
                            "Message Ordering & Storage",
                            "Messages must be ordered per conversation. A monotonically "
                            "increasing sequence number per conversation (stored "
                            "atomically in the database) provides total order. Chat "
                            "history is stored in a wide-column database (Cassandra, "
                            "HBase) with the partition key as conversation_id and "
                            "the clustering key as message_id for efficient range "
                            "queries on recent messages.",
                        ),
                        (
                            "Online Presence",
                            "A presence service tracks which users are online using "
                            "heartbeats. Each client sends a heartbeat every N "
                            "seconds; if no heartbeat is received within a timeout, "
                            "the user is marked offline. For large friend lists, "
                            "presence updates are fan-out on read (checked when a "
                            "user opens a chat) rather than fan-out on write to "
                            "avoid excessive pub/sub traffic.",
                        ),
                        (
                            "Group Messaging",
                            "Group messages are delivered by looking up all group "
                            "members and sending the message to each member's "
                            "connection. For small groups (< 100 members), fan-out "
                            "on write (push to each member's message queue) is "
                            "efficient. For very large groups or channels, fan-out "
                            "on read (members pull new messages on open) is more "
                            "scalable. A hybrid approach is common.",
                        ),
                        (
                            "Delivery Receipts & Sync",
                            "Three delivery states — sent (acknowledged by server), "
                            "delivered (received by recipient device), read (opened "
                            "by recipient) — are tracked with timestamp markers per "
                            "message. Multi-device sync uses a per-device sequence "
                            "pointer; when a device reconnects, it fetches all "
                            "messages after its last known sequence number.",
                        ),
                    ],
                    "best_practices": [
                        "Use WebSockets for real-time delivery with a long-polling fallback for constrained environments.",
                        "Partition chat data by conversation_id for locality and efficient history queries.",
                        "Implement store-and-forward for offline users using per-user message queues.",
                        "Use fan-out on write for small groups and fan-out on read for large channels.",
                        "Design message IDs using Snowflake-style IDs for global uniqueness with embedded timestamp ordering.",
                    ],
                    "interview_questions": [
                        "How would you handle millions of concurrent WebSocket connections?",
                        "How do you ensure message ordering in a distributed chat system?",
                        "Describe the delivery receipt flow for sent → delivered → read.",
                        "How would you design group messaging for groups of varying sizes?",
                        "How does multi-device synchronisation work for a single user account?",
                    ],
                    "related": [
                        ("Message Queues", "../concepts/message_queues.md"),
                        ("Load Balancing", "../concepts/load_balancing.md"),
                        ("Notification System", "../problems/notification_system.md"),
                    ],
                },
                # ── News Feed ──────────────────────────────────────────
                {
                    "filename": "news_feed.md",
                    "title": "News Feed (Twitter/Facebook)",
                    "overview": (
                        "Design a social media news feed that aggregates posts from "
                        "users you follow, ranks them by relevance or recency, and "
                        "delivers them in near-real-time. The system must support "
                        "users with millions of followers (celebrities), handle "
                        "billions of feed reads per day, and surface fresh content "
                        "within seconds of posting.\n\n"
                        "The central design challenge is the fan-out strategy: "
                        "fan-out on write pre-computes each follower's feed at "
                        "post time, providing instant reads but expensive writes "
                        "for popular users. Fan-out on read computes the feed at "
                        "read time by fetching recent posts from all followed users, "
                        "reducing write cost but increasing read latency. Most "
                        "production systems use a hybrid approach."
                    ),
                    "key_concepts": [
                        (
                            "Fan-Out on Write vs Read",
                            "Fan-out on write pushes a new post into every "
                            "follower's pre-computed feed cache at write time. "
                            "This makes reads O(1) but writes O(N_followers), "
                            "which is expensive for users with millions of "
                            "followers. Fan-out on read computes the feed at read "
                            "time by merging recent posts from followed users. "
                            "Twitter uses a hybrid: fan-out on write for normal "
                            "users and fan-out on read for celebrities.",
                        ),
                        (
                            "Feed Ranking",
                            "A ranking service scores posts using features like "
                            "recency, engagement (likes, comments, shares), user "
                            "affinity (interaction frequency with the author), "
                            "content type, and trending signals. Machine learning "
                            "models predict the probability that a user will engage "
                            "with each candidate post. The ranked list is then "
                            "paginated and served to the client.",
                        ),
                        (
                            "Feed Cache",
                            "Each user's feed is cached as an ordered list of post "
                            "IDs in Redis or Memcached. The list is truncated to "
                            "the most recent N posts (e.g., 800). On read, the "
                            "service fetches post details (text, images, author "
                            "info) from a separate post store via batch lookups. "
                            "Cache misses trigger a fan-out on read to regenerate "
                            "the feed.",
                        ),
                        (
                            "Post Storage & Media",
                            "Posts are stored in a sharded relational or NoSQL "
                            "database keyed by post_id. Media (images, videos) are "
                            "stored in object storage (S3) with CDN distribution. "
                            "Post metadata (author, timestamp, engagement counts) "
                            "is denormalised for fast retrieval. Engagement counts "
                            "may be stored separately and updated asynchronously to "
                            "avoid write contention.",
                        ),
                    ],
                    "best_practices": [
                        "Use a hybrid fan-out strategy: push for normal users, pull for celebrities.",
                        "Cache pre-computed feeds in Redis with a TTL and lazy regeneration on miss.",
                        "Paginate feed responses using cursor-based pagination (not offset) for consistency under concurrent writes.",
                        "Store media in object storage with CDN caching rather than in the database.",
                        "Decouple ranking from retrieval — generate candidate posts first, then rank and filter.",
                    ],
                    "interview_questions": [
                        "How would you handle fan-out for a user with 10 million followers?",
                        "Describe the trade-offs between fan-out on write and fan-out on read.",
                        "How would you design the feed ranking algorithm?",
                        "How do you ensure a user sees new posts within seconds of them being published?",
                        "How would you handle pagination in a feed where new posts are continuously added?",
                    ],
                    "related": [
                        ("Caching", "../concepts/caching.md"),
                        ("Message Queues", "../concepts/message_queues.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                    ],
                },
                # ── Web Crawler ────────────────────────────────────────
                {
                    "filename": "web_crawler.md",
                    "title": "Web Crawler",
                    "overview": (
                        "Design a web crawler that systematically browses the "
                        "internet, downloading web pages and extracting links to "
                        "discover new pages. Web crawlers power search engine "
                        "indexing (Googlebot), web archiving, data mining, and SEO "
                        "monitoring. A production crawler must handle billions of "
                        "URLs, respect robots.txt and rate limits per domain, "
                        "avoid duplicate pages, and handle the politeness "
                        "constraints of not overwhelming any single web server.\n\n"
                        "Key design challenges include URL frontier management "
                        "(prioritising which URLs to crawl next), deduplication "
                        "(avoiding re-crawling the same content), distributed "
                        "coordination across many crawler instances, handling "
                        "dynamic JavaScript-rendered pages, and dealing with "
                        "crawler traps (infinite URL spaces generated by calendars, "
                        "session IDs, or query parameter permutations)."
                    ),
                    "key_concepts": [
                        (
                            "URL Frontier",
                            "The URL frontier is a prioritised queue of URLs to be "
                            "crawled. It implements two policies: prioritisation "
                            "(important pages first, based on PageRank, freshness, "
                            "or domain authority) and politeness (ensuring only one "
                            "request per domain is in-flight at a time). A common "
                            "design has a front queue for priority and a back queue "
                            "per domain for politeness, with a delay between "
                            "requests to the same host.",
                        ),
                        (
                            "URL Deduplication",
                            "Before adding a URL to the frontier, check whether it "
                            "has already been seen. Storing all seen URLs in a hash "
                            "set is infeasible at billions of URLs. Instead, use a "
                            "Bloom filter (probabilistic, space-efficient, no false "
                            "negatives for 'not seen') or a URL fingerprint stored "
                            "in a compact hash table. Content-level deduplication "
                            "uses document fingerprints (SimHash) to detect near-"
                            "duplicate pages.",
                        ),
                        (
                            "Distributed Architecture",
                            "Multiple crawler workers run in parallel, each assigned "
                            "a subset of domains (partitioned by domain hash). A "
                            "central coordinator or consistent-hashing ring assigns "
                            "domains to workers, ensuring politeness is maintained "
                            "per domain. Workers write fetched pages to a distributed "
                            "storage system (HDFS, S3) for downstream indexing.",
                        ),
                        (
                            "Robots.txt & Politeness",
                            "Crawlers must respect robots.txt directives, which "
                            "specify allowed and disallowed paths and a crawl-delay "
                            "per user-agent. The crawler caches robots.txt per "
                            "domain and checks it before every fetch. Politeness "
                            "also means adding delays between requests to the same "
                            "host and honouring HTTP 429 (Too Many Requests) "
                            "responses with exponential backoff.",
                        ),
                    ],
                    "best_practices": [
                        "Partition domains across crawler workers using consistent hashing for balanced load and politeness.",
                        "Use Bloom filters for URL deduplication to keep memory usage manageable at scale.",
                        "Cache robots.txt per domain with a TTL and re-fetch periodically.",
                        "Implement a maximum crawl depth and URL length limit to avoid crawler traps.",
                        "Use a headless browser (Puppeteer, Playwright) for JavaScript-rendered pages only when needed — it is 10x slower.",
                    ],
                    "interview_questions": [
                        "How would you design the URL frontier to balance priority and politeness?",
                        "How do you avoid crawling duplicate content?",
                        "How would you scale the crawler to handle billions of pages?",
                        "How do you handle dynamic JavaScript-rendered pages?",
                        "What strategies prevent the crawler from getting stuck in crawler traps?",
                    ],
                    "related": [
                        ("Consistent Hashing", "../concepts/consistent_hashing.md"),
                        ("Message Queues", "../concepts/message_queues.md"),
                        ("Search Autocomplete", "../problems/autocomplete.md"),
                    ],
                },
                # ── Notification System ────────────────────────────────
                {
                    "filename": "notification_system.md",
                    "title": "Notification System",
                    "overview": (
                        "Design a notification system that delivers push "
                        "notifications (iOS APNs, Android FCM), SMS, and email "
                        "to millions of users with low latency and high "
                        "reliability. Notifications are triggered by events — a new "
                        "message, a price drop, a friend request — and must be "
                        "delivered through the right channel based on user "
                        "preferences and device capabilities.\n\n"
                        "Key challenges include supporting multiple delivery "
                        "channels with different APIs and failure modes, handling "
                        "rate limiting per user (to avoid notification fatigue), "
                        "ensuring at-least-once delivery without spamming, "
                        "supporting templated and personalised content, and "
                        "providing analytics on delivery rates and open rates."
                    ),
                    "key_concepts": [
                        (
                            "Multi-Channel Delivery",
                            "The system must integrate with Apple Push Notification "
                            "Service (APNs), Firebase Cloud Messaging (FCM), SMS "
                            "gateways (Twilio), and email services (SES, SendGrid). "
                            "Each channel has different payload formats, rate limits, "
                            "and reliability characteristics. A channel adapter "
                            "pattern abstracts each provider behind a common "
                            "interface, making it easy to add new channels.",
                        ),
                        (
                            "Event-Driven Architecture",
                            "Notification triggers are published as events to a "
                            "message queue (Kafka, SQS). Notification workers "
                            "consume events, resolve user preferences and device "
                            "tokens, render templates, and dispatch to the "
                            "appropriate channel. This decoupling allows the "
                            "triggering service to fire-and-forget, and the "
                            "notification system to retry independently.",
                        ),
                        (
                            "User Preferences & Throttling",
                            "Users should be able to opt in/out of notification "
                            "types and channels. A preferences service stores these "
                            "settings and is consulted before every send. Rate "
                            "limiting per user (e.g., max 5 push notifications per "
                            "hour) prevents notification fatigue. Priority levels "
                            "(urgent vs marketing) allow important notifications to "
                            "bypass throttles.",
                        ),
                        (
                            "Reliability & Retry",
                            "Notifications must be delivered at least once. Failed "
                            "deliveries are retried with exponential backoff. "
                            "Permanent failures (invalid device token, unsubscribed "
                            "email) are detected and the user's channel registration "
                            "is updated. A dead letter queue captures notifications "
                            "that fail after all retries for manual investigation.",
                        ),
                        (
                            "Analytics & Tracking",
                            "Track delivery status (sent, delivered, opened, clicked) "
                            "per notification. Push providers return delivery "
                            "receipts; emails use tracking pixels and click-wrapped "
                            "URLs. Aggregate analytics (delivery rate, open rate per "
                            "campaign) are computed in a stream processing pipeline "
                            "(Kafka Streams, Flink) and stored for dashboards.",
                        ),
                    ],
                    "best_practices": [
                        "Use a message queue to decouple event triggers from notification delivery.",
                        "Implement per-user rate limiting to prevent notification fatigue.",
                        "Abstract channel-specific logic behind adapters to easily add or swap providers.",
                        "Use dead letter queues for notifications that fail after all retry attempts.",
                        "Support templated notifications with personalisation tokens for scalable content management.",
                    ],
                    "interview_questions": [
                        "How would you design a notification system that supports push, SMS, and email?",
                        "How do you prevent sending duplicate notifications?",
                        "How would you handle rate limiting on a per-user basis?",
                        "Describe the retry strategy for failed notification deliveries.",
                        "How would you track notification delivery and open rates?",
                    ],
                    "related": [
                        ("Message Queues", "../concepts/message_queues.md"),
                        ("Rate Limiting", "../concepts/rate_limiting.md"),
                        ("Chat / Messaging System", "../problems/chat_system.md"),
                    ],
                },
                # ── Rate Limiter Design ────────────────────────────────
                {
                    "filename": "rate_limiter.md",
                    "title": "Rate Limiter Design",
                    "overview": (
                        "Design a distributed rate limiting service that enforces "
                        "request quotas across a fleet of API servers. The rate "
                        "limiter must support configurable rules (per-user, per-IP, "
                        "per-API-key limits with different time windows), operate "
                        "at low latency (sub-millisecond overhead per request), and "
                        "be accurate across multiple server instances sharing the "
                        "same limits.\n\n"
                        "This problem combines the algorithmic concepts (token "
                        "bucket, sliding window) with distributed systems "
                        "challenges: shared state across servers, atomic counter "
                        "updates, handling Redis failures gracefully, and supporting "
                        "rule configuration changes without downtime."
                    ),
                    "key_concepts": [
                        (
                            "Architecture",
                            "The rate limiter sits in the request path, typically as "
                            "middleware in the API gateway or as a sidecar proxy. It "
                            "checks the client's request count against configured "
                            "limits stored in a rules database. Counters are stored "
                            "in Redis for atomic, low-latency access. If the request "
                            "exceeds the limit, the service returns HTTP 429 with a "
                            "Retry-After header.",
                        ),
                        (
                            "Algorithm Selection",
                            "Token bucket is the most common choice for API rate "
                            "limiting because it allows controlled bursts while "
                            "maintaining a long-term rate. Sliding window counter "
                            "is used when precise per-window limits are needed "
                            "without allowing boundary spikes. The choice depends "
                            "on whether burst tolerance or strict windowed counts "
                            "are more important.",
                        ),
                        (
                            "Redis-Based Counters",
                            "Redis provides atomic INCR and EXPIRE operations, "
                            "making it ideal for distributed counters. A Lua script "
                            "combines the increment and TTL check into a single "
                            "atomic operation, preventing race conditions. For the "
                            "token bucket algorithm, a Lua script calculates elapsed "
                            "time, refills tokens, decrements, and returns the "
                            "remaining tokens — all atomically.",
                        ),
                        (
                            "Rule Configuration",
                            "Rate limiting rules (which clients, which endpoints, "
                            "what limits, what time windows) are stored in a rules "
                            "database and loaded into memory with periodic refresh. "
                            "Rules can be defined at multiple granularities: global, "
                            "per-service, per-endpoint, per-user-tier. A rules "
                            "engine evaluates multiple applicable rules and applies "
                            "the most restrictive one.",
                        ),
                        (
                            "Failure Handling",
                            "If the Redis cluster becomes unavailable, the rate "
                            "limiter must decide whether to fail open (allow all "
                            "requests — risks abuse) or fail closed (block all "
                            "requests — risks availability). Most systems fail open "
                            "with alerting. Local in-memory counters can serve as a "
                            "fallback, providing approximate rate limiting until "
                            "Redis recovers.",
                        ),
                    ],
                    "best_practices": [
                        "Place the rate limiter at the API gateway to protect all downstream services uniformly.",
                        "Use Redis Lua scripts for atomic counter operations to avoid race conditions under high concurrency.",
                        "Return informative 429 responses with Retry-After, X-RateLimit-Limit, and X-RateLimit-Remaining headers.",
                        "Fail open with alerting rather than blocking all traffic when the rate-limiting backend is down.",
                        "Support different rate limits per user tier (free, paid, enterprise) and per endpoint.",
                    ],
                    "interview_questions": [
                        "How would you implement a distributed rate limiter using Redis?",
                        "What happens to the rate limiter if Redis goes down?",
                        "How do you handle rate limiting for both authenticated and unauthenticated users?",
                        "Compare token bucket and sliding window for this use case.",
                        "How would you support dynamically updating rate-limit rules without restarting servers?",
                    ],
                    "related": [
                        ("Rate Limiting", "../concepts/rate_limiting.md"),
                        ("Caching", "../concepts/caching.md"),
                        ("Load Balancing", "../concepts/load_balancing.md"),
                    ],
                },
                # ── Search Autocomplete ────────────────────────────────
                {
                    "filename": "autocomplete.md",
                    "title": "Search Autocomplete",
                    "overview": (
                        "Design a search autocomplete (typeahead) system that "
                        "suggests the top-k most relevant search queries as the "
                        "user types each character. The system must respond within "
                        "100ms to feel instantaneous, handle billions of search "
                        "queries to build suggestion data, update suggestions "
                        "based on trending queries, and personalise results.\n\n"
                        "The core data structure is a trie (prefix tree) that stores "
                        "all known query prefixes with their popularity scores. At "
                        "scale, the trie is too large for a single machine and must "
                        "be sharded. Additionally, a data pipeline aggregates "
                        "search logs to update query frequencies, and a serving "
                        "layer provides low-latency prefix lookups."
                    ),
                    "key_concepts": [
                        (
                            "Trie Data Structure",
                            "A trie stores queries character by character, with each "
                            "node representing a prefix. Each terminal node stores "
                            "the complete query and its popularity score. To find "
                            "top-k suggestions for a prefix, traverse to the prefix "
                            "node and return the k highest-scored descendants. "
                            "Optimisations include compressing single-child chains "
                            "(compressed trie) and caching top-k results at each "
                            "node to avoid traversal.",
                        ),
                        (
                            "Data Collection Pipeline",
                            "Search queries are logged and aggregated in a batch or "
                            "stream processing pipeline (MapReduce, Spark, Flink). "
                            "The pipeline computes query frequencies over different "
                            "time windows (hourly, daily, weekly) and applies decay "
                            "functions to downweight old queries. The output is a "
                            "frequency table used to rebuild or update the trie "
                            "periodically.",
                        ),
                        (
                            "Trie Sharding",
                            "For billions of queries, the trie is sharded across "
                            "multiple servers. Sharding by first character or first "
                            "two characters distributes the load but can be uneven "
                            "(more queries start with 's' than 'x'). Range-based "
                            "sharding on prefix ranges provides better balance. A "
                            "ZooKeeper-based shard map routes prefix lookups to the "
                            "correct shard.",
                        ),
                        (
                            "Serving Layer",
                            "The serving layer is optimised for low-latency reads. "
                            "Trie data is loaded into memory on each server. An "
                            "application-level cache stores recent prefix → "
                            "suggestions mappings. A CDN or edge cache can serve "
                            "popular prefixes. The client sends a request on every "
                            "keystroke but debounces rapidly (e.g., waits 50ms "
                            "after the last keystroke) and cancels in-flight "
                            "requests when new characters are typed.",
                        ),
                    ],
                    "best_practices": [
                        "Cache top-k suggestions at every trie node to avoid expensive descendant traversals.",
                        "Debounce client requests (wait 50-100ms after the last keystroke) to reduce server load.",
                        "Update trie data offline in batch and swap in the new version atomically (blue-green deployment).",
                        "Filter out offensive, sensitive, or low-quality suggestions before serving.",
                        "Use prefix-based sharding with dynamic range splitting to handle uneven query distributions.",
                    ],
                    "interview_questions": [
                        "How would you design a trie to serve top-k autocomplete suggestions efficiently?",
                        "How do you update suggestions based on trending queries in near-real-time?",
                        "How would you shard the trie across multiple servers?",
                        "What client-side optimisations reduce unnecessary server requests?",
                        "How would you personalise autocomplete suggestions per user?",
                    ],
                    "related": [
                        ("Caching", "../concepts/caching.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                        ("Web Crawler", "../problems/web_crawler.md"),
                    ],
                },
                # ── Distributed Key-Value Store ────────────────────────
                {
                    "filename": "kv_store.md",
                    "title": "Distributed Key-Value Store",
                    "overview": (
                        "Design a distributed key-value store like DynamoDB, Riak, "
                        "or etcd that provides high availability, horizontal "
                        "scalability, and tunable consistency. The store maps "
                        "arbitrary keys to values (typically up to a few MB) and "
                        "supports get, put, and delete operations with low latency "
                        "across a cluster of commodity servers.\n\n"
                        "This problem is a synthesis of many core concepts: "
                        "consistent hashing for data partitioning, replication for "
                        "durability, vector clocks or versioning for conflict "
                        "resolution, gossip protocol for cluster membership, and "
                        "tunable quorum reads/writes for the consistency-availability "
                        "trade-off."
                    ),
                    "key_concepts": [
                        (
                            "Data Partitioning",
                            "Keys are distributed across nodes using consistent "
                            "hashing with virtual nodes. Each key is assigned to a "
                            "coordinator node (the first node clockwise on the hash "
                            "ring) which handles the request and replicates the data "
                            "to N-1 successor nodes. Virtual nodes ensure even load "
                            "distribution and smooth rebalancing when nodes join or "
                            "leave the cluster.",
                        ),
                        (
                            "Replication & Quorum",
                            "Each key-value pair is replicated to N nodes (typically "
                            "N=3). Writes succeed when W nodes acknowledge (write "
                            "quorum), and reads succeed when R nodes respond (read "
                            "quorum). Setting W + R > N ensures strong consistency "
                            "(e.g., W=2, R=2, N=3). Setting W=1 or R=1 trades "
                            "consistency for lower latency and higher availability.",
                        ),
                        (
                            "Conflict Resolution",
                            "With asynchronous replication, concurrent writes to the "
                            "same key on different nodes can create conflicting "
                            "versions. Vector clocks track causal relationships "
                            "between versions, allowing the system to detect "
                            "conflicts. Resolution strategies include last-write-"
                            "wins (simple but loses data), application-level merge "
                            "(flexible but complex), and CRDTs (conflict-free "
                            "replicated data types) for automatic merge.",
                        ),
                        (
                            "Failure Detection & Gossip",
                            "Nodes use a gossip protocol to disseminate membership "
                            "and health information. Each node periodically selects "
                            "a random peer and exchanges its membership list. This "
                            "provides eventual consistency of cluster state with "
                            "O(log N) convergence. Failed nodes are detected via "
                            "heartbeat timeouts and temporarily handled using "
                            "hinted handoff — writes destined for a failed node "
                            "are stored on a healthy node and forwarded when the "
                            "failed node recovers.",
                        ),
                        (
                            "Merkle Trees for Anti-Entropy",
                            "To detect and repair inconsistencies between replicas, "
                            "each node maintains a Merkle tree (hash tree) over its "
                            "key range. Nodes periodically compare Merkle tree roots "
                            "with their replicas; if roots differ, they walk the tree "
                            "to identify the specific keys that differ and "
                            "synchronise only those. This minimises the data "
                            "transferred during anti-entropy repair.",
                        ),
                    ],
                    "best_practices": [
                        "Use consistent hashing with virtual nodes for balanced data distribution.",
                        "Configure quorum values (W, R, N) per operation based on the consistency needs of each use case.",
                        "Implement hinted handoff to handle temporary node failures without data loss.",
                        "Use Merkle trees for efficient background anti-entropy repair between replicas.",
                        "Prefer CRDTs over last-write-wins when concurrent writes to the same key are common.",
                    ],
                    "interview_questions": [
                        "How does consistent hashing distribute keys across nodes?",
                        "Explain how tunable quorum (W, R, N) provides a spectrum between consistency and availability.",
                        "How do vector clocks help resolve conflicting writes?",
                        "What is hinted handoff and how does it improve availability during node failures?",
                        "Describe how Merkle trees are used for anti-entropy repair.",
                    ],
                    "related": [
                        ("Consistent Hashing", "../concepts/consistent_hashing.md"),
                        ("CAP Theorem", "../concepts/cap_theorem.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                        ("SQL vs NoSQL", "../concepts/sql_vs_nosql.md"),
                    ],
                },
                # ── Video Streaming ────────────────────────────────────
                {
                    "filename": "video_streaming.md",
                    "title": "Video Streaming (YouTube)",
                    "overview": (
                        "Design a video streaming platform like YouTube or Netflix "
                        "that supports video upload, transcoding into multiple "
                        "resolutions and formats, adaptive bitrate streaming, and "
                        "serving video to millions of concurrent viewers globally. "
                        "The system must handle petabytes of video storage, minimise "
                        "buffering through CDN distribution, and provide features "
                        "like search, recommendations, comments, and live streaming.\n\n"
                        "Key challenges include the video processing pipeline "
                        "(transcoding is CPU-intensive and time-consuming), "
                        "efficient delivery via CDN with adaptive bitrate streaming "
                        "(HLS, DASH), storage cost optimisation (tiered storage for "
                        "hot vs cold videos), and building a recommendation engine "
                        "that surfaces relevant content."
                    ),
                    "key_concepts": [
                        (
                            "Video Upload & Processing Pipeline",
                            "When a user uploads a video, it is stored in blob "
                            "storage (S3) and a transcoding job is queued. The "
                            "transcoding service converts the original video into "
                            "multiple resolutions (360p, 720p, 1080p, 4K) and "
                            "formats (H.264, VP9, AV1). Each resolution is split "
                            "into small segments (2-10 seconds) for adaptive "
                            "streaming. A manifest file (M3U8 for HLS, MPD for "
                            "DASH) lists all available segments and quality levels.",
                        ),
                        (
                            "Adaptive Bitrate Streaming",
                            "The video player monitors the user's network bandwidth "
                            "and buffer level, dynamically switching between quality "
                            "levels mid-stream without interruption. When bandwidth "
                            "drops, the player requests lower-resolution segments; "
                            "when it recovers, it switches back to higher quality. "
                            "This is the key to minimising buffering while "
                            "maximising quality.",
                        ),
                        (
                            "CDN & Storage",
                            "Video segments are distributed across a CDN with edge "
                            "servers worldwide. Popular videos are cached at the "
                            "edge; long-tail content may require fetching from the "
                            "origin. Tiered storage places frequently accessed "
                            "videos on fast storage (SSD) and older, rarely watched "
                            "videos on cheaper cold storage (S3 Glacier). A "
                            "popularity-based caching policy determines placement.",
                        ),
                        (
                            "Metadata & Search",
                            "Video metadata (title, description, tags, thumbnail, "
                            "duration, upload date) is stored in a search-optimised "
                            "store like Elasticsearch. The search service supports "
                            "full-text search, filtering, and ranking by relevance, "
                            "recency, and popularity. Auto-generated captions "
                            "(speech-to-text) provide additional searchable content.",
                        ),
                        (
                            "Recommendation Engine",
                            "Recommendations are generated using collaborative "
                            "filtering (users who watched X also watched Y), "
                            "content-based filtering (similar titles, tags, "
                            "categories), and deep learning models trained on "
                            "user engagement data. Candidate generation narrows "
                            "millions of videos to thousands; a ranking model "
                            "scores and orders the final recommendations.",
                        ),
                    ],
                    "best_practices": [
                        "Transcode into multiple resolutions and segment for adaptive bitrate streaming (HLS/DASH).",
                        "Use a message queue to decouple video upload from the transcoding pipeline.",
                        "Distribute video segments via CDN and use tiered storage for cost optimisation.",
                        "Generate thumbnails and process metadata asynchronously after upload.",
                        "Implement resumable uploads using chunked upload protocols for large video files.",
                    ],
                    "interview_questions": [
                        "Describe the video processing pipeline from upload to playback-ready.",
                        "How does adaptive bitrate streaming minimise buffering?",
                        "How would you design the storage layer to handle petabytes of video cost-effectively?",
                        "How would you handle live streaming in addition to on-demand video?",
                        "Describe how you would build a video recommendation system.",
                    ],
                    "related": [
                        ("CDN", "../concepts/cdn.md"),
                        ("Message Queues", "../concepts/message_queues.md"),
                        ("Database Sharding & Replication", "../concepts/sharding_replication.md"),
                    ],
                },
                # ── Ride Sharing ───────────────────────────────────────
                {
                    "filename": "ride_sharing.md",
                    "title": "Ride Sharing (Uber)",
                    "overview": (
                        "Design a ride-sharing platform like Uber or Lyft that "
                        "matches riders with nearby drivers in real-time, computes "
                        "routes and ETAs, handles payments, and supports surge "
                        "pricing during high-demand periods. The system must process "
                        "millions of location updates per second from active drivers, "
                        "match riders to drivers within seconds, and provide a "
                        "reliable trip lifecycle from request to completion.\n\n"
                        "Key challenges include the geospatial matching problem "
                        "(finding nearby drivers efficiently), handling real-time "
                        "location streams at massive scale, computing accurate "
                        "ETAs with traffic data, implementing dynamic pricing, "
                        "and ensuring payment reliability with eventual consistency."
                    ),
                    "key_concepts": [
                        (
                            "Geospatial Indexing",
                            "Driver locations are indexed using geospatial data "
                            "structures for fast nearest-neighbour queries. "
                            "Geohashing divides the map into grid cells encoded as "
                            "strings; nearby locations share common prefixes, "
                            "enabling efficient range queries. QuadTrees "
                            "recursively divide 2D space into quadrants and are "
                            "better for non-uniform distributions (dense cities vs "
                            "sparse rural areas). Google S2 cells provide a more "
                            "sophisticated sphere-based spatial index.",
                        ),
                        (
                            "Matching & Dispatch",
                            "When a rider requests a trip, the dispatch service "
                            "queries the location index for available drivers "
                            "within a radius, ranks them by ETA (not just distance "
                            "— accounts for traffic and road network), and sends a "
                            "trip offer to the best match. If the driver declines "
                            "or times out, the offer cascades to the next driver. "
                            "The matching algorithm may also consider driver "
                            "ratings, vehicle type, and supply-demand balance.",
                        ),
                        (
                            "Real-Time Location Updates",
                            "Active drivers send GPS location updates every few "
                            "seconds. These updates flow through a high-throughput "
                            "ingestion pipeline (Kafka) to update the location "
                            "index. The index is in-memory (Redis with geospatial "
                            "commands, or a custom QuadTree service) for sub-"
                            "millisecond queries. Stale locations (no update for "
                            "> 30 seconds) are automatically pruned.",
                        ),
                        (
                            "Trip Lifecycle & State Machine",
                            "A trip progresses through states: requested → matched "
                            "→ driver en route → arrived → trip in progress → "
                            "completed → payment processed. Each state transition "
                            "is persisted in a trip database and triggers events "
                            "(notify rider of driver arrival, start fare meter, "
                            "process payment). The state machine ensures exactly-"
                            "once transitions and handles edge cases like "
                            "cancellations and driver no-shows.",
                        ),
                        (
                            "Surge Pricing",
                            "Dynamic pricing adjusts fares based on real-time "
                            "supply and demand. The system divides the city into "
                            "zones and computes a surge multiplier per zone based "
                            "on the ratio of active ride requests to available "
                            "drivers. Surge pricing is updated every few minutes "
                            "and displayed to riders before they confirm the trip. "
                            "It incentivises drivers to move to high-demand areas.",
                        ),
                    ],
                    "best_practices": [
                        "Use geohashing or S2 cells for fast nearest-driver queries — avoid brute-force distance calculations.",
                        "Process location updates through a streaming pipeline (Kafka) and update an in-memory spatial index.",
                        "Design the trip lifecycle as an explicit state machine with durable state transitions.",
                        "Compute ETAs using road-network distance (not straight-line) with real-time traffic data.",
                        "Implement surge pricing as a separate, independently scalable service with zone-level granularity.",
                    ],
                    "interview_questions": [
                        "How would you design the geospatial index for finding nearby drivers?",
                        "How do you handle millions of driver location updates per second?",
                        "Describe the trip matching algorithm and how you optimise for ETA.",
                        "How would you implement surge pricing?",
                        "How do you ensure the trip lifecycle state machine handles edge cases like cancellations?",
                    ],
                    "related": [
                        ("Consistent Hashing", "../concepts/consistent_hashing.md"),
                        ("Message Queues", "../concepts/message_queues.md"),
                        ("Load Balancing", "../concepts/load_balancing.md"),
                        ("Rate Limiting", "../concepts/rate_limiting.md"),
                    ],
                },
            ],
        },
    },
}
