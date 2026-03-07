# Distributed Key-Value Store

## Overview

Design a distributed key-value store like DynamoDB, Riak, or etcd that provides high availability, horizontal scalability, and tunable consistency. The store maps arbitrary keys to values (typically up to a few MB) and supports get, put, and delete operations with low latency across a cluster of commodity servers.

This problem is a synthesis of many core concepts: consistent hashing for data partitioning, replication for durability, vector clocks or versioning for conflict resolution, gossip protocol for cluster membership, and tunable quorum reads/writes for the consistency-availability trade-off.

## Key Concepts

### Data Partitioning

Keys are distributed across nodes using consistent hashing with virtual nodes. Each key is assigned to a coordinator node (the first node clockwise on the hash ring) which handles the request and replicates the data to N-1 successor nodes. Virtual nodes ensure even load distribution and smooth rebalancing when nodes join or leave the cluster.

### Replication & Quorum

Each key-value pair is replicated to N nodes (typically N=3). Writes succeed when W nodes acknowledge (write quorum), and reads succeed when R nodes respond (read quorum). Setting W + R > N ensures strong consistency (e.g., W=2, R=2, N=3). Setting W=1 or R=1 trades consistency for lower latency and higher availability.

### Conflict Resolution

With asynchronous replication, concurrent writes to the same key on different nodes can create conflicting versions. Vector clocks track causal relationships between versions, allowing the system to detect conflicts. Resolution strategies include last-write-wins (simple but loses data), application-level merge (flexible but complex), and CRDTs (conflict-free replicated data types) for automatic merge.

### Failure Detection & Gossip

Nodes use a gossip protocol to disseminate membership and health information. Each node periodically selects a random peer and exchanges its membership list. This provides eventual consistency of cluster state with O(log N) convergence. Failed nodes are detected via heartbeat timeouts and temporarily handled using hinted handoff — writes destined for a failed node are stored on a healthy node and forwarded when the failed node recovers.

### Merkle Trees for Anti-Entropy

To detect and repair inconsistencies between replicas, each node maintains a Merkle tree (hash tree) over its key range. Nodes periodically compare Merkle tree roots with their replicas; if roots differ, they walk the tree to identify the specific keys that differ and synchronise only those. This minimises the data transferred during anti-entropy repair.

## Best Practices

- Use consistent hashing with virtual nodes for balanced data distribution.
- Configure quorum values (W, R, N) per operation based on the consistency needs of each use case.
- Implement hinted handoff to handle temporary node failures without data loss.
- Use Merkle trees for efficient background anti-entropy repair between replicas.
- Prefer CRDTs over last-write-wins when concurrent writes to the same key are common.

## Common Interview Questions

- [ ] How does consistent hashing distribute keys across nodes?
- [ ] Explain how tunable quorum (W, R, N) provides a spectrum between consistency and availability.
- [ ] How do vector clocks help resolve conflicting writes?
- [ ] What is hinted handoff and how does it improve availability during node failures?
- [ ] Describe how Merkle trees are used for anti-entropy repair.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Consistent Hashing](../concepts/consistent_hashing.md)
- [CAP Theorem](../concepts/cap_theorem.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
- [SQL vs NoSQL](../concepts/sql_vs_nosql.md)
