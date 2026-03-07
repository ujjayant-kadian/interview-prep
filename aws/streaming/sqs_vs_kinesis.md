# SQS vs Kinesis

## Overview

Amazon SQS (Simple Queue Service) and Amazon Kinesis Data Streams both enable asynchronous communication between services, but they serve fundamentally different purposes. SQS is a message queue: messages are consumed and deleted, with each message processed by exactly one consumer (in Standard queues, at-least-once; in FIFO queues, exactly-once). Kinesis is a data stream: records are persisted for a retention period, multiple consumers can read the same data independently, and records are ordered within a shard.

SQS is the right choice when you need simple point-to-point decoupling between producers and consumers, when messages should be processed exactly once and then removed, and when you do not need ordering guarantees (or only need per-group ordering with FIFO queues). SQS scales automatically with nearly unlimited throughput for Standard queues and up to 300 messages/sec for FIFO queues (3,000 with batching).

Kinesis is the right choice when you need real-time processing of streaming data, when multiple consumers need to process the same records independently, when you need strict ordering by partition key, and when you may need to replay data. The per-shard throughput model gives you predictable performance. Choose Kinesis for event sourcing, real-time analytics, log aggregation, and change data capture. Choose SQS for work queues, task distribution, request buffering, and fan-out with SNS.

## Key Concepts

### Message Queue vs Data Stream

A message queue (SQS) is designed for decoupling: a producer sends a message, one consumer processes it, and the message is deleted. The message exists solely to transfer a task. A data stream (Kinesis) is designed for event log semantics: records are written to a stream, persist for a retention period, and can be read by multiple consumers at different positions. The stream is an ordered, replayable log. This fundamental difference drives when to use each service.

### Consumption Model

In SQS, consumers poll the queue, receive a batch of messages, process them, and delete them. Visibility timeout prevents other consumers from seeing a message while it is being processed. Dead letter queues (DLQs) capture messages that fail processing after a maximum number of receives. In Kinesis, consumers maintain a position in the shard (checkpoint) and read records sequentially. Multiple consumer applications can read the same shard independently at their own pace.

### Ordering and Deduplication

SQS Standard queues provide best-effort ordering and at-least-once delivery (possible duplicates and out-of-order messages). SQS FIFO queues guarantee exactly-once processing and strict ordering within message groups (MessageGroupId). Kinesis provides strict ordering within a shard — records with the same partition key are always ordered. However, there is no ordering guarantee across shards. Kinesis does not deduplicate; it is the consumer's responsibility.

### Scaling Model

SQS scales automatically with virtually no limits on throughput for Standard queues. You do not provision capacity. FIFO queues have higher throughput limits with message batching. Kinesis scales by adding shards, each providing fixed read/write throughput. This gives predictable performance but requires capacity planning. On-demand mode automates shard management. The scaling model you prefer depends on whether you need predictable throughput or hands-off scaling.

## Best Practices

- Use SQS when each message should be processed once and you do not need multiple independent consumers.
- Use Kinesis when you need real-time streaming, record ordering, data replay, or multiple consumers processing the same data.
- For fan-out patterns, consider SNS + SQS (each subscriber gets its own queue) vs Kinesis enhanced fan-out.
- Consider cost differences: SQS charges per request, Kinesis charges per shard-hour and per PUT payload unit.

## Common Interview Questions

- [ ] When would you choose SQS over Kinesis? Give specific use cases for each.
- [ ] How does the consumption model differ between SQS and Kinesis?
- [ ] Explain how ordering guarantees work in SQS FIFO queues vs Kinesis Data Streams.
- [ ] You need to process click-stream data from a website in real time. Would you use SQS or Kinesis? Why?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Kinesis Data Streams](../streaming/kinesis_data_streams.md)
- [Kinesis Data Firehose](../streaming/kinesis_firehose.md)
- [Lambda](../compute/lambda.md)
