# CAP Theorem

## Overview

The CAP theorem, proposed by Eric Brewer in 2000 and later proved by Gilbert and Lynch, states that a distributed data store can provide at most two of three guarantees simultaneously: Consistency (every read returns the most recent write), Availability (every request receives a non-error response), and Partition Tolerance (the system continues to operate despite network partitions between nodes). Because network partitions are inevitable in any distributed system, the practical choice is between CP and AP configurations.

In a CP system the cluster refuses to serve requests (or returns errors) when it cannot guarantee consistency during a partition, whereas an AP system continues to serve potentially stale data. Most modern databases sit on a spectrum: for example, MongoDB defaults to CP behaviour with its primary-election model, while Cassandra defaults to AP with tunable consistency. Understanding CAP is the foundation for making informed trade-offs when designing any distributed storage layer.

It is important to note that CAP does not mean you must permanently sacrifice one property. Systems can be tuned per-operation: Cassandra lets you choose consistency levels per query, and CockroachDB prioritises consistency but degrades availability only during partitions. The PACELC extension adds that even without partitions, there is a latency-versus-consistency trade-off.

## Key Concepts

### Consistency

In the CAP sense, consistency means linearisability: once a write completes, every subsequent read from any node returns that value or a newer one. This is stronger than eventual consistency and requires coordination such as consensus protocols (Paxos, Raft) or synchronous replication, both of which add latency.

### Availability

Every non-failing node must return a response for every request in a finite amount of time. In practice this means every replica can independently serve reads and writes. Highly available systems replicate data across multiple nodes so that individual failures do not cause downtime, but they may serve stale data during partitions.

### Partition Tolerance

A network partition occurs when communication between subsets of nodes is lost. Partition tolerance means the system continues to function despite arbitrary message loss between nodes. Since partitions are unavoidable in real networks (hardware failures, cable cuts, cloud availability-zone splits), every production distributed system must be partition-tolerant, leaving the real design choice as CP vs AP.

### CP vs AP Trade-offs

CP systems (e.g., ZooKeeper, etcd, HBase) sacrifice availability during partitions to guarantee strong consistency — ideal for coordination services, leader election, and distributed locks. AP systems (e.g., Cassandra, DynamoDB, CouchDB) sacrifice consistency for availability — suitable for shopping carts, session stores, and social media feeds where brief staleness is acceptable.

### PACELC Extension

PACELC extends CAP by observing that even when the system is running normally (no partition), there is still a trade-off between latency and consistency. A system that is PA/EL (partition → available, else → low latency) like Cassandra will always favour speed, while a PC/EC system like VoltDB always favours consistency regardless of conditions.

## Best Practices

- Identify per-feature consistency needs instead of choosing a single global mode.
- Use tunable consistency (e.g., Cassandra's quorum reads) to balance latency and correctness per query.
- Design idempotent operations so that retries during partition recovery do not cause data corruption.
- Monitor replication lag as a key metric — it is the practical measure of 'how inconsistent' your AP system is.

## Common Interview Questions

- [ ] Can a distributed system guarantee all three CAP properties? Why or why not?
- [ ] How does Cassandra allow you to tune consistency on a per-query basis?
- [ ] What is the PACELC theorem and how does it extend CAP?
- [ ] Give an example of a feature where you would choose CP over AP, and vice versa.
- [ ] How do consensus protocols like Raft ensure consistency during leader election?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [SQL vs NoSQL](../concepts/sql_vs_nosql.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
- [Distributed Key-Value Store](../problems/kv_store.md)
