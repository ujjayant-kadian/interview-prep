# Locks & Mutexes

## Overview

Locks and mutexes are the most fundamental synchronization primitives used to protect shared resources in concurrent programs. A mutex (mutual exclusion) ensures that only one thread can access a critical section at a time. When a thread acquires a lock, all other threads attempting to acquire the same lock will block until it is released. This simple mechanism is the building block upon which more sophisticated synchronization constructs are built.

Beyond basic mutexes, several specialized lock types address different concurrency patterns. Reentrant locks (recursive locks) allow the same thread to acquire the lock multiple times without deadlocking, which is useful in recursive algorithms. Read-write locks permit multiple concurrent readers but exclusive access for writers, optimizing scenarios where reads vastly outnumber writes. Spin locks busy-wait rather than blocking, which can be more efficient for very short critical sections on multiprocessor systems.

Lock-free programming takes a different approach entirely, using atomic operations like compare-and-swap (CAS) to achieve thread safety without locks. While lock-free algorithms can offer better scalability and avoid problems like priority inversion and deadlocks, they are notoriously difficult to design and verify correctly. Understanding the trade-offs between lock-based and lock-free approaches is crucial for building high-performance concurrent systems.

## Key Concepts

### Mutex

A mutex provides mutual exclusion by allowing only one thread to hold the lock at any time. Attempting to lock an already-held mutex causes the calling thread to block. Mutexes should always be released in the same scope they are acquired, ideally using RAII patterns or context managers to guarantee release even when exceptions occur.

### Reentrant Locks

A reentrant lock maintains an ownership count, allowing the owning thread to acquire it multiple times. Each acquisition must be paired with a release. Java's ReentrantLock and Python's threading.RLock are common implementations. They prevent self-deadlock in recursive code but add overhead compared to non-reentrant mutexes.

### Read-Write Locks

Read-write locks distinguish between shared (read) and exclusive (write) access. Multiple readers can hold the lock simultaneously, but a writer requires exclusive access. This improves throughput in read-heavy workloads but introduces complexity around writer starvation and fairness policies.

### Spin Locks

Spin locks repeatedly check if the lock is available rather than yielding the CPU. They avoid the overhead of context switches and are suitable for very short critical sections on multiprocessor systems. On single-processor systems or for long critical sections, spin locks waste CPU cycles and should be avoided.

### Lock-Free Programming

Lock-free algorithms use atomic operations such as compare-and-swap (CAS) and load-linked/store-conditional to synchronize access without locks. They guarantee that at least one thread makes progress at any time, avoiding deadlocks and reducing contention. Common lock-free data structures include queues, stacks, and hash maps.

## Best Practices

- Always release locks in the reverse order of acquisition and use RAII or context managers to prevent leaks.
- Minimize the duration of critical sections to reduce contention and improve throughput.
- Prefer read-write locks over exclusive locks when the workload is read-dominated.
- Avoid lock-free programming unless profiling shows that lock contention is a proven bottleneck.
- Document lock ordering conventions to prevent deadlocks in code with multiple locks.

## Common Interview Questions

- [ ] What is the difference between a mutex and a spin lock, and when would you use each?
- [ ] Explain how a read-write lock works and describe a scenario where it outperforms a standard mutex.
- [ ] What is a reentrant lock and why might you need one?
- [ ] Describe the compare-and-swap operation and how it enables lock-free data structures.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Deadlocks](../concepts/deadlocks.md)
- [Race Conditions](../concepts/race_conditions.md)
- [Semaphores](../concepts/semaphores.md)
