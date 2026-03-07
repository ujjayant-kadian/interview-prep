# Readers-Writers

## Overview

The readers-writers problem addresses concurrent access to a shared resource where reads can happen in parallel but writes require exclusive access. This is a pervasive pattern in computing: database systems, file systems, caches, and in-memory data structures all face this challenge. The goal is to maximize concurrency by allowing multiple simultaneous readers while ensuring that writers have exclusive access to maintain data consistency.

The first readers-writers problem (readers-preference) gives priority to readers: as long as any reader holds the lock, additional readers can enter without waiting, but writers must wait until all readers have finished. This can lead to writer starvation under heavy read traffic. The second readers-writers problem (writers-preference) gives priority to writers: once a writer is waiting, no new readers are admitted. This prevents writer starvation but can starve readers.

A fair solution ensures that neither readers nor writers can be starved by using a FIFO ordering of requests. Read-write locks (shared-exclusive locks) in standard libraries implement this pattern with configurable fairness policies. Modern concurrent data structures often use more sophisticated techniques like RCU (Read-Copy-Update), used extensively in the Linux kernel, which allows readers to proceed with zero overhead while writers create modified copies.

## Key Concepts

### Read-Write Locks

A read-write lock allows multiple threads to hold it in shared (read) mode simultaneously, but only one thread can hold it in exclusive (write) mode. Acquiring a write lock blocks until all readers release, and acquiring a read lock blocks if a writer holds or is waiting for the lock (depending on the fairness policy). Java's ReentrantReadWriteLock and Python's threading provide implementations.

### Starvation Prevention

Readers-preference solutions can starve writers if readers continuously arrive, and writers-preference solutions can starve readers. Fair solutions process requests in arrival order, often using a queue. Some implementations use a write-biased policy by default, as writes are typically less frequent but more critical for correctness.

### Fairness Policies

Fairness determines how readers and writers are scheduled when both are waiting. A fair lock services requests in FIFO order regardless of type. An unfair lock may favor one type for throughput. The choice depends on workload characteristics: read-heavy workloads benefit from reader-preference, while write-heavy or latency-sensitive workloads need writer-preference or fair policies.

### Read-Copy-Update (RCU)

RCU is an advanced synchronization mechanism that allows readers to access data without any locking overhead. Writers create a modified copy of the data structure, atomically swap the pointer, and defer reclamation of the old version until all pre-existing readers have finished. RCU is heavily used in the Linux kernel for routing tables, module lists, and other read-dominated data structures.

## Best Practices

- Use standard library read-write locks rather than implementing reader-writer synchronization from scratch.
- Choose the fairness policy based on your workload: reader-preference for read-heavy, fair or writer-preference when write latency matters.
- Consider RCU or copy-on-write strategies for extremely read-heavy workloads where reader performance is critical.
- Profile lock contention to determine whether a read-write lock actually improves performance over a simple mutex.

## Common Interview Questions

- [ ] Explain the difference between the first and second readers-writers problems.
- [ ] How can you implement a fair readers-writers solution that prevents starvation of both readers and writers?
- [ ] What is RCU, and how does it achieve zero-overhead reads?
- [ ] When might a simple mutex outperform a read-write lock?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Locks & Mutexes](../concepts/locks_and_mutexes.md)
- [Semaphores](../concepts/semaphores.md)
- [Producer-Consumer](../problems/producer_consumer.md)
