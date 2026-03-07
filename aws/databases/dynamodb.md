# DynamoDB

## Overview

Amazon DynamoDB is a fully managed NoSQL database service that delivers single-digit millisecond performance at any scale. DynamoDB is a key-value and document database that handles more than 10 trillion requests per day and supports peaks of more than 20 million requests per second. It is serverless — there are no servers to provision, patch, or manage, and it automatically scales tables to adjust for capacity while maintaining consistent performance.

DynamoDB tables store items (rows) identified by a primary key. The primary key can be a simple partition key (hash key) or a composite key (partition key + sort key). The partition key determines the partition where the item is stored, and the sort key enables range queries within a partition. Choosing the right partition key is critical for performance — it should have high cardinality to distribute data and request load evenly across partitions.

DynamoDB supports two capacity modes: On-Demand (pay per request, no capacity planning needed) and Provisioned (you specify read/write capacity units with optional auto-scaling). Global Secondary Indexes (GSIs) and Local Secondary Indexes (LSIs) enable efficient querying on non-primary-key attributes. DynamoDB Streams captures a time-ordered sequence of item-level changes for event-driven architectures. DAX (DynamoDB Accelerator) is an in-memory cache that reduces read latency from single-digit milliseconds to microseconds.

## Key Concepts

### Tables and Primary Keys

A DynamoDB table is a collection of items. Each item is a collection of attributes. The primary key uniquely identifies each item. A simple primary key consists of just a partition key (e.g., userId). A composite primary key consists of a partition key and sort key (e.g., userId + timestamp). The partition key determines which partition stores the item (via hashing), while the sort key orders items within the partition. Choosing partition keys with high cardinality and even request distribution is essential for performance.

### Global and Local Secondary Indexes

GSIs have a different partition key and optional sort key from the base table, enabling queries on any attribute. GSIs are eventually consistent and have their own provisioned throughput separate from the table. LSIs share the same partition key as the table but have a different sort key, enabling alternative sort orders within a partition. LSIs must be created at table creation time, support strongly consistent reads, and share the table's throughput. You can have up to 20 GSIs and 5 LSIs per table.

### Capacity Modes

On-Demand mode handles up to double the previous peak traffic automatically and charges per read/write request. It is ideal for unpredictable workloads, new tables, and spiky traffic. Provisioned mode requires you to specify Read Capacity Units (RCUs) and Write Capacity Units (WCUs). One RCU provides one strongly consistent read or two eventually consistent reads per second for items up to 4 KB. One WCU provides one write per second for items up to 1 KB. Auto-scaling adjusts provisioned capacity based on utilization targets.

### DynamoDB Streams

Streams capture a time-ordered sequence of item-level modifications (insert, update, delete) in a DynamoDB table. Each stream record contains the table name, timestamp, and the item data (new image, old image, or both). Streams enable event-driven architectures: a Lambda function can process stream records to replicate data, update search indexes, send notifications, or aggregate analytics. Stream records are retained for 24 hours.

### DAX (DynamoDB Accelerator)

DAX is a fully managed, in-memory cache for DynamoDB that delivers up to 10x performance improvement — from single-digit milliseconds to microseconds — for read-heavy workloads. DAX is API-compatible with DynamoDB, so you only need to change the client endpoint. DAX handles both item cache (individual GetItem/PutItem results) and query cache (Query/Scan results). It runs in your VPC and supports encryption at rest and in transit.

## Best Practices

- Design partition keys for uniform distribution — avoid hot partitions by using high-cardinality keys.
- Use On-Demand mode for new tables and unpredictable workloads; switch to Provisioned with auto-scaling once patterns stabilize.
- Project only the attributes you need in GSIs to minimize storage and throughput costs.
- Enable point-in-time recovery (PITR) for continuous backups and protection against accidental deletes.
- Use single-table design patterns to minimize the number of tables and leverage composite keys and GSIs for multiple access patterns.

## Common Interview Questions

- [ ] Explain DynamoDB partition keys. Why is partition key design so important for performance?
- [ ] What is the difference between GSI and LSI? When would you use each?
- [ ] Compare DynamoDB On-Demand vs Provisioned capacity mode. How do you choose?
- [ ] How do DynamoDB Streams work? Give an example of an event-driven architecture using Streams.
- [ ] What is DAX and when would you use it? What are its limitations?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [RDS](../databases/rds.md)
- [ElastiCache](../databases/elasticache.md)
- [Lambda](../compute/lambda.md)
