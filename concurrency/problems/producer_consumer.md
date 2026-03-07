# Producer-Consumer

## Overview

The producer-consumer problem is one of the most fundamental concurrency problems, modeling scenarios where one or more producer threads generate data and one or more consumer threads process it. The two sides communicate through a shared buffer, and the core challenge is coordinating access so that producers do not add to a full buffer and consumers do not remove from an empty one. This pattern appears throughout computing: in I/O pipelines, message queues, logging frameworks, and stream processing systems.

The canonical solution uses a bounded buffer (a fixed-size queue) protected by a mutex and two condition variables — one to signal that the buffer is not full (waking blocked producers) and one to signal that the buffer is not empty (waking blocked consumers). An equivalent solution uses two counting semaphores to track empty and full slots. Blocking queue implementations in standard libraries (Java's BlockingQueue, Python's queue.Queue) encapsulate this pattern.

Variations of the problem explore different producer-to-consumer ratios, multiple buffer pools, priority-based consumption, and batched operations. In distributed systems, the pattern extends to message brokers like Kafka, RabbitMQ, and SQS, where producers publish messages to topics and consumers subscribe to them. Understanding the in-process version is essential for grasping the distributed variants.

## Key Concepts

### Bounded Buffer

A bounded buffer is a fixed-capacity data structure (typically a circular array or linked list) shared between producers and consumers. The fixed capacity creates natural backpressure: producers must wait when the buffer is full, and consumers must wait when it is empty. The buffer size affects throughput and latency — larger buffers absorb bursts but increase memory usage and latency.

### Blocking Queue

A blocking queue is a thread-safe queue that blocks on dequeue when empty and on enqueue when full. It encapsulates the mutex and condition variable logic of the producer-consumer pattern into a reusable data structure. Java's ArrayBlockingQueue and LinkedBlockingQueue, and Python's queue.Queue, are standard implementations.

### Condition Variables

Condition variables allow threads to wait for a specific condition to become true. In the producer-consumer pattern, a 'not-full' condition variable wakes producers when space becomes available, and a 'not-empty' condition variable wakes consumers when data arrives. Condition variables must always be used with a mutex and checked in a while loop to handle spurious wakeups.

## Best Practices

- Use standard library blocking queues instead of implementing producer-consumer synchronization from scratch.
- Always check conditions in a while loop (not an if statement) when using condition variables to handle spurious wakeups.
- Choose buffer size based on the variance in production and consumption rates — larger buffers smooth out bursts.
- Implement a poison pill or shutdown signal mechanism to gracefully terminate producer and consumer threads.

## Common Interview Questions

- [ ] Implement a thread-safe bounded buffer using a mutex and condition variables.
- [ ] How does a blocking queue differ from a regular queue, and why is it useful for the producer-consumer problem?
- [ ] What are spurious wakeups, and how do you guard against them in a producer-consumer implementation?
- [ ] How would you extend the producer-consumer pattern to support multiple producers and multiple consumers?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Semaphores](../concepts/semaphores.md)
- [Locks & Mutexes](../concepts/locks_and_mutexes.md)
- [Readers-Writers](../problems/reader_writer.md)
