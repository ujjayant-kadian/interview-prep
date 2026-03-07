# Message Queues

## Overview

Message queues decouple producers from consumers by providing an asynchronous communication channel. A producer publishes a message to a queue or topic, and one or more consumers process it later. This decoupling improves resilience (producers do not block on slow consumers), enables independent scaling of each component, and smoothes traffic spikes by buffering bursts.

Two primary messaging patterns exist: point-to-point (each message is consumed by exactly one consumer) and publish-subscribe (each message is delivered to all subscribers). Kafka combines both via consumer groups: within a group, each partition is consumed by one member (point-to-point), but multiple groups can independently consume the same topic (pub/sub).

Delivery guarantees are a critical design dimension. At-most-once delivery risks message loss but avoids duplicates. At-least-once delivery retries on failure, guaranteeing no loss but potentially delivering duplicates that consumers must handle idempotently. Exactly-once delivery is the strongest guarantee and is achieved by Kafka via idempotent producers and transactional writes, though it comes with throughput and complexity costs.

## Key Concepts

### Kafka

Apache Kafka is a distributed event-streaming platform that stores messages in an ordered, immutable commit log partitioned across brokers. It provides high throughput (millions of messages per second), strong durability via replication, and exactly-once semantics with idempotent producers. Kafka is ideal for event sourcing, log aggregation, stream processing, and data pipelines where ordering and replayability matter.

### RabbitMQ

RabbitMQ is an AMQP-based message broker that supports flexible routing via exchanges (direct, topic, fanout, headers). It offers at-least-once delivery with acknowledgements, dead letter exchanges for failed messages, and priority queues. RabbitMQ is well-suited for task queues, RPC-style request/reply, and workloads requiring complex routing logic.

### Pub/Sub vs Point-to-Point

In point-to-point messaging, each message is consumed by one consumer, making it ideal for distributing work (task queues). In pub/sub, messages are broadcast to all subscribers, suitable for event notification and fan-out patterns. Many systems support both: SQS is point-to-point, SNS is pub/sub, and combining SNS → SQS gives fan-out with per-consumer queues.

### Delivery Guarantees

At-most-once means a message may be lost but is never duplicated — achieved by not retrying. At-least-once guarantees delivery but may produce duplicates — achieved via acknowledgements and retries. Exactly-once ensures each message is processed exactly once — achieved by combining idempotent producers, transactional writes, and consumer offset management. In practice, designing idempotent consumers is often simpler than achieving true exactly-once.

### Dead Letter Queues

A dead letter queue (DLQ) captures messages that fail processing after a configured number of retries. DLQs prevent poison messages from blocking the queue and provide a place to inspect, debug, and replay failed messages. Both SQS and RabbitMQ support DLQs natively; in Kafka, you typically implement a DLQ topic manually.

## Best Practices

- Design consumers to be idempotent so that at-least-once delivery does not cause side effects.
- Use dead letter queues to isolate and debug messages that repeatedly fail processing.
- Choose Kafka for high-throughput, ordered event streams; RabbitMQ for flexible routing and task queues.
- Set appropriate visibility timeouts and acknowledgement windows to avoid duplicate processing.
- Monitor queue depth and consumer lag — growing backlogs indicate consumers cannot keep up.

## Common Interview Questions

- [ ] Compare Kafka and RabbitMQ — when would you choose one over the other?
- [ ] How does Kafka achieve exactly-once delivery semantics?
- [ ] What is a dead letter queue and why is it important?
- [ ] How would you design an event-driven architecture using message queues?
- [ ] Describe how consumer groups in Kafka enable both competing consumers and fan-out.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Microservices vs Monolith](../concepts/microservices.md)
- [Notification System](../problems/notification_system.md)
- [Chat / Messaging System](../problems/chat_system.md)
