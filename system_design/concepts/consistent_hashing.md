# Consistent Hashing

## Overview

Consistent hashing is a technique for distributing data across a dynamic set of nodes in a way that minimises redistribution when nodes are added or removed. In a naive hash-mod-N scheme, adding a single server changes the mapping for nearly every key. Consistent hashing limits the disruption to approximately K/N keys (where K is the total number of keys and N is the number of nodes), making it essential for distributed caches, databases, and content delivery networks.

The core idea is to map both keys and nodes onto a fixed hash ring (0 to 2^32-1). Each key is assigned to the first node encountered clockwise on the ring. When a node is added, it takes responsibility for a portion of its clockwise neighbour's keys. When a node is removed, its keys move to the next node clockwise. This ensures minimal key movement.

Virtual nodes address the problem of uneven distribution. Instead of placing each physical node at one point on the ring, it is placed at many (typically 100-200) virtual positions. This spreads the load more evenly and allows heterogeneous nodes to be assigned more virtual positions proportional to their capacity.

## Key Concepts

### Hash Ring

The hash ring is a circular space (typically 0 to 2^32-1) where both nodes and keys are mapped using a hash function like MD5 or SHA-1. A key is assigned to the first node found by walking clockwise from the key's position. This structure ensures that adding or removing a node only affects the keys between it and its counter-clockwise neighbour.

### Virtual Nodes

A single physical node is represented by multiple positions (virtual nodes) on the ring. This smooths out the distribution, preventing scenarios where one node is responsible for a disproportionately large arc. More powerful nodes can be assigned more virtual nodes to receive a proportionally larger share of traffic. DynamoDB and Cassandra both use virtual nodes.

### Rebalancing

When a node is added to the ring, it takes over a portion of the key space from its neighbours. The data for those keys must be migrated to the new node. With virtual nodes, this load comes from multiple existing nodes rather than a single neighbour, preventing any one node from bearing the full migration cost. Background rebalancing with rate limiting avoids impacting production traffic.

### Use Cases

Consistent hashing is used in distributed caches (Memcached client-side sharding), distributed databases (DynamoDB, Cassandra), CDN request routing, and load balancers for stateful workloads. Any system where the set of nodes changes dynamically and key redistribution must be minimised benefits from consistent hashing.

## Best Practices

- Use 100-200 virtual nodes per physical node to achieve a balanced key distribution.
- Choose a hash function with good uniformity (e.g., MurmurHash, xxHash) over cryptographic hashes for speed.
- Implement rebalancing as a background process with rate limiting to avoid impacting latency.
- Store the ring state in a coordination service (e.g., ZooKeeper) so all clients see a consistent view.

## Common Interview Questions

- [ ] Why is consistent hashing preferred over hash-mod-N for distributed caches?
- [ ] How do virtual nodes solve the load-imbalance problem on a hash ring?
- [ ] Describe the data migration process when a new node joins a consistent-hashing ring.
- [ ] How does DynamoDB use consistent hashing to partition data?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Load Balancing](../concepts/load_balancing.md)
- [Caching](../concepts/caching.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
- [Distributed Key-Value Store](../problems/kv_store.md)
