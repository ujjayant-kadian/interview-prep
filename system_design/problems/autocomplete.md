# Search Autocomplete

## Overview

Design a search autocomplete (typeahead) system that suggests the top-k most relevant search queries as the user types each character. The system must respond within 100ms to feel instantaneous, handle billions of search queries to build suggestion data, update suggestions based on trending queries, and personalise results.

The core data structure is a trie (prefix tree) that stores all known query prefixes with their popularity scores. At scale, the trie is too large for a single machine and must be sharded. Additionally, a data pipeline aggregates search logs to update query frequencies, and a serving layer provides low-latency prefix lookups.

## Key Concepts

### Trie Data Structure

A trie stores queries character by character, with each node representing a prefix. Each terminal node stores the complete query and its popularity score. To find top-k suggestions for a prefix, traverse to the prefix node and return the k highest-scored descendants. Optimisations include compressing single-child chains (compressed trie) and caching top-k results at each node to avoid traversal.

### Data Collection Pipeline

Search queries are logged and aggregated in a batch or stream processing pipeline (MapReduce, Spark, Flink). The pipeline computes query frequencies over different time windows (hourly, daily, weekly) and applies decay functions to downweight old queries. The output is a frequency table used to rebuild or update the trie periodically.

### Trie Sharding

For billions of queries, the trie is sharded across multiple servers. Sharding by first character or first two characters distributes the load but can be uneven (more queries start with 's' than 'x'). Range-based sharding on prefix ranges provides better balance. A ZooKeeper-based shard map routes prefix lookups to the correct shard.

### Serving Layer

The serving layer is optimised for low-latency reads. Trie data is loaded into memory on each server. An application-level cache stores recent prefix → suggestions mappings. A CDN or edge cache can serve popular prefixes. The client sends a request on every keystroke but debounces rapidly (e.g., waits 50ms after the last keystroke) and cancels in-flight requests when new characters are typed.

## Best Practices

- Cache top-k suggestions at every trie node to avoid expensive descendant traversals.
- Debounce client requests (wait 50-100ms after the last keystroke) to reduce server load.
- Update trie data offline in batch and swap in the new version atomically (blue-green deployment).
- Filter out offensive, sensitive, or low-quality suggestions before serving.
- Use prefix-based sharding with dynamic range splitting to handle uneven query distributions.

## Common Interview Questions

- [ ] How would you design a trie to serve top-k autocomplete suggestions efficiently?
- [ ] How do you update suggestions based on trending queries in near-real-time?
- [ ] How would you shard the trie across multiple servers?
- [ ] What client-side optimisations reduce unnecessary server requests?
- [ ] How would you personalise autocomplete suggestions per user?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Caching](../concepts/caching.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
- [Web Crawler](../problems/web_crawler.md)
