# SQL vs NoSQL

## Overview

SQL databases (PostgreSQL, MySQL, Oracle) store data in tables with predefined schemas and support ACID transactions — Atomicity, Consistency, Isolation, Durability. They excel at complex queries, joins, and use cases where data integrity is paramount, such as financial systems. NoSQL databases relax some of these guarantees in favour of horizontal scalability, flexible schemas, and high write throughput.

NoSQL encompasses several data models. Document stores (MongoDB, Couchbase) store JSON-like documents and are ideal for semi-structured, hierarchical data. Key-value stores (Redis, DynamoDB) are the fastest for simple lookups by key. Wide-column stores (Cassandra, HBase) organise data into column families optimised for write-heavy, time-series, or IoT workloads. Graph databases (Neo4j, Amazon Neptune) model data as nodes and edges, excelling at relationship-heavy queries like social networks and recommendation engines.

The ACID vs BASE trade-off is central to this decision. SQL databases provide ACID guarantees, ensuring every transaction is reliable. NoSQL databases often follow BASE (Basically Available, Soft state, Eventually consistent), trading strong consistency for availability and partition tolerance. The right choice depends on your data model, query patterns, consistency requirements, and scaling needs — and many systems use both (polyglot persistence).

## Key Concepts

### ACID vs BASE

ACID (Atomicity, Consistency, Isolation, Durability) ensures that every transaction either fully completes or fully rolls back, maintaining data integrity. BASE (Basically Available, Soft state, Eventually consistent) accepts that data may be temporarily inconsistent in exchange for higher availability and partition tolerance. Understanding this spectrum is key to choosing the right database for each use case.

### Document Stores

Document databases like MongoDB store data as JSON/BSON documents, allowing nested structures and flexible schemas. They are excellent for content management, user profiles, and product catalogues where the data is naturally hierarchical and the schema evolves frequently. Queries are performed on document fields, and indexes can be created on any nested field.

### Key-Value Stores

Key-value stores like Redis and DynamoDB map keys to opaque values and provide O(1) lookups. They are the fastest NoSQL option for simple read/write patterns — sessions, shopping carts, caches, and feature flags. DynamoDB adds secondary indexes and conditional writes for more complex access patterns.

### Wide-Column & Graph Stores

Wide-column stores (Cassandra, HBase) organise data into rows and column families, optimised for write-heavy workloads with time-series data or event logs. Graph databases (Neo4j, Neptune) use nodes, edges, and properties to model and query relationships efficiently — ideal for social networks, fraud detection, and knowledge graphs where relational joins would be prohibitively expensive.

### When to Use Each

Use SQL when you need ACID transactions, complex joins, or have a well-defined relational schema (e-commerce orders, banking). Use document stores for flexible schemas and hierarchical data. Use key-value stores for high-speed caching and simple lookups. Use wide-column stores for time-series or write-heavy analytics. Use graph stores for relationship-centric queries. Many modern systems employ polyglot persistence — using different databases for different parts of the application.

## Best Practices

- Default to a relational database unless you have a specific reason to use NoSQL.
- Use polyglot persistence — choose the best storage engine for each workload within the same system.
- Design your NoSQL schema around your query patterns, not your entity relationships.
- Understand the consistency model of your chosen database and design for it explicitly.
- Consider managed services (RDS, DynamoDB, Cosmos DB) to reduce operational burden.

## Common Interview Questions

- [ ] When would you choose a NoSQL database over a relational database?
- [ ] Explain the difference between ACID and BASE with examples.
- [ ] Compare document, key-value, wide-column, and graph data models.
- [ ] How do you handle transactions and joins in a NoSQL database?
- [ ] What is polyglot persistence and when is it appropriate?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CAP Theorem](../concepts/cap_theorem.md)
- [Database Sharding & Replication](../concepts/sharding_replication.md)
- [Distributed Key-Value Store](../problems/kv_store.md)
