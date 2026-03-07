# Kinesis Data Streams

## Overview

Amazon Kinesis Data Streams (KDS) is a massively scalable, durable, real-time data streaming service. It captures and stores data records in an ordered sequence within shards, enabling real-time processing of streaming data. Use cases include real-time analytics, log and event data aggregation, IoT telemetry ingestion, and change data capture. KDS is designed for scenarios where multiple consumers need to process the same data independently and where ordering within a partition key matters.

A Kinesis data stream is composed of shards. Each shard provides 1 MB/sec write capacity and 2 MB/sec read capacity (shared across all consumers using the standard GetRecords API). Records are identified by a sequence number assigned by Kinesis and are retained for a configurable period (default 24 hours, extendable up to 365 days). Partition keys determine which shard a record is assigned to using an MD5 hash, so records with the same partition key always go to the same shard, preserving order.

Consumers read data from shards using the Kinesis Client Library (KCL), AWS Lambda event source mappings, or the Kinesis Data Analytics service. The KCL handles shard discovery, load balancing across workers, checkpointing (tracking which records have been processed), and shard split/merge handling. Enhanced fan-out provides dedicated 2 MB/sec throughput per consumer per shard using HTTP/2 push, eliminating the shared throughput limitation when you have multiple consumers.

## Key Concepts

### Shards

A shard is the base throughput unit of a Kinesis data stream. Each shard supports up to 1,000 records/sec or 1 MB/sec for writes and 2 MB/sec for reads. The number of shards determines the total stream capacity. Shards can be split (doubling capacity) or merged (halving capacity) to adjust throughput. On-demand capacity mode automatically manages the number of shards based on throughput, while provisioned mode requires you to specify the shard count.

### Records and Partition Keys

A record is the unit of data stored in a stream. Each record consists of a partition key (string used to determine the shard), a sequence number (assigned by Kinesis, unique within the shard), and a data blob (up to 1 MB). The partition key is hashed using MD5 to map to a shard's hash key range. Choosing good partition keys is critical: too few distinct keys cause hot shards, while well-distributed keys ensure even load across shards.

### Consumers and KCL

The Kinesis Client Library (KCL) is a Java library (with bindings for other languages via the MultiLangDaemon) that simplifies consuming from Kinesis streams. KCL automatically assigns shards to workers, handles re-sharding, and manages checkpointing via a DynamoDB table. Each shard is processed by exactly one KCL worker at a time. Lambda can also consume from Kinesis using event source mappings, which handle batching, retries, and checkpointing automatically.

### Enhanced Fan-Out

Enhanced fan-out provides dedicated 2 MB/sec read throughput per registered consumer per shard, using HTTP/2 push (SubscribeToShard API). Without enhanced fan-out, all consumers share the 2 MB/sec read capacity of each shard using polling (GetRecords). Enhanced fan-out is essential when you have multiple consumers that each need the full throughput of the stream, or when you need sub-200ms delivery latency. It costs more but eliminates read throttling between consumers.

### Retention Period

Kinesis data streams retain records for a configurable period, allowing consumers to replay data. The default retention is 24 hours, which can be extended up to 365 days (7 days without additional cost, longer retention at extra cost). Extended retention is useful for reprocessing data after deploying bug fixes, onboarding new consumers, and disaster recovery. Records within a shard are strictly ordered by sequence number.

## Best Practices

- Choose partition keys with high cardinality to distribute records evenly across shards and avoid hot shards.
- Use enhanced fan-out when you have multiple consumers to avoid read throughput contention.
- Monitor IteratorAge metric in CloudWatch — a growing iterator age indicates consumers are falling behind.
- Use on-demand capacity mode for unpredictable or variable workloads; use provisioned mode when you can predict throughput.

## Common Interview Questions

- [ ] What is a shard in Kinesis Data Streams? How does it relate to throughput and ordering?
- [ ] How do partition keys work? What happens if you use a partition key with low cardinality?
- [ ] Explain the difference between standard consumers and enhanced fan-out consumers.
- [ ] How does the Kinesis Client Library handle checkpointing and shard rebalancing?
- [ ] Compare Kinesis Data Streams on-demand vs provisioned capacity mode.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Kinesis Data Firehose](../streaming/kinesis_firehose.md)
- [SQS vs Kinesis](../streaming/sqs_vs_kinesis.md)
- [Lambda](../compute/lambda.md)
