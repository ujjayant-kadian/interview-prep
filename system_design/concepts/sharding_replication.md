# Database Sharding & Replication

## Overview

As data volume and query load exceed what a single database server can handle, two fundamental scaling strategies come into play: sharding (horizontal partitioning) splits data across multiple independent database instances, while replication copies data to multiple nodes for redundancy and read scalability. Most large-scale systems combine both: data is sharded across clusters, and each shard is replicated for fault tolerance.

Sharding distributes rows across shards based on a shard key. Choosing the right shard key is the single most important decision — a poor key leads to hot spots where one shard receives disproportionate traffic. Range-based sharding maps contiguous key ranges to shards, enabling efficient range queries but risking hot spots on sequential keys. Hash-based sharding distributes keys uniformly but sacrifices range query efficiency.

Replication can follow master-slave (primary-replica) or master-master (multi-primary) topologies. Master-slave is simpler: the primary handles writes and replicates to read-only replicas, providing read scalability and failover capability. Master-master allows writes on any node but introduces conflict resolution complexity. Synchronous replication guarantees consistency but adds latency; asynchronous replication is faster but risks data loss on primary failure.

## Key Concepts

### Horizontal vs Vertical Sharding

Vertical sharding splits a database by table or feature (e.g., users table on one server, orders on another). Horizontal sharding splits a single table's rows across multiple servers using a shard key. Vertical sharding is simpler but eventually each table outgrows a single server, making horizontal sharding necessary for true scale.

### Shard Key Selection

The shard key determines which shard stores each row. An ideal shard key distributes data and traffic evenly, supports the most common query patterns without cross-shard joins, and has high cardinality. User ID is a common choice for user-centric applications. Compound shard keys (e.g., tenant_id + timestamp) can balance distribution and query locality.

### Master-Slave Replication

A single primary node handles all writes and replicates changes to one or more read-only replicas. Read traffic can be distributed across replicas, dramatically increasing read throughput. On primary failure, a replica is promoted. The main drawback is replication lag, where replicas may serve slightly stale data.

### Master-Master Replication

Multiple nodes accept writes and replicate to each other. This eliminates the single point of failure for writes and can reduce write latency for geographically distributed users. However, it introduces write conflicts that must be resolved via last-write-wins, vector clocks, or application-level merge logic. Systems like CockroachDB and Galera Cluster use consensus protocols to manage multi-primary writes.

### Rebalancing & Resharding

When shards become uneven due to data growth or traffic shifts, data must be redistributed. Online resharding tools (e.g., Vitess for MySQL, pg_partman for Postgres) move data with minimal downtime using double-write strategies or change data capture. Consistent hashing minimises the amount of data moved during rebalancing.

## Best Practices

- Choose a shard key that evenly distributes both data volume and query traffic.
- Prefer hash-based sharding for uniform distribution; use range-based only when range queries are critical.
- Always replicate each shard with at least one replica for fault tolerance.
- Monitor replication lag and set alerts — high lag means reads may return stale data.
- Plan for resharding from day one by keeping the sharding logic in a single abstraction layer.

## Common Interview Questions

- [ ] How would you choose a shard key for a multi-tenant SaaS application?
- [ ] What are the trade-offs between synchronous and asynchronous replication?
- [ ] How do you handle cross-shard queries and joins?
- [ ] Describe the process of resharding a live database with minimal downtime.
- [ ] When would you choose master-master replication over master-slave?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CAP Theorem](../concepts/cap_theorem.md)
- [Consistent Hashing](../concepts/consistent_hashing.md)
- [SQL vs NoSQL](../concepts/sql_vs_nosql.md)
- [Distributed Key-Value Store](../problems/kv_store.md)
