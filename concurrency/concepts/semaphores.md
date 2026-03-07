# Semaphores

## Overview

A semaphore is a synchronization primitive that maintains an integer counter and supports two atomic operations: wait (P/acquire, which decrements the counter and blocks if it would go below zero) and signal (V/release, which increments the counter and wakes a blocked thread). Semaphores generalize mutexes by allowing a configurable number of threads to access a resource concurrently, making them versatile tools for controlling access to shared resources.

Binary semaphores have a maximum count of one and behave similarly to mutexes, though they differ in ownership semantics — any thread can release a binary semaphore, whereas a mutex can typically only be released by the thread that acquired it. Counting semaphores allow up to N concurrent accesses, which is ideal for managing resource pools such as database connection pools, thread pools, or rate limiters.

Semaphores are widely used in classic concurrency patterns. The bounded buffer (producer-consumer) problem uses two counting semaphores to track empty and full slots. Dining philosophers and readers-writers problems also have elegant semaphore-based solutions. While higher-level abstractions like monitors and channels have largely replaced semaphores in modern application code, understanding semaphores remains essential for systems programming and for grasping the foundations upon which those abstractions are built.

## Key Concepts

### Counting Semaphores

A counting semaphore maintains a count that represents the number of available resources. Each acquire decrements the count; each release increments it. When the count reaches zero, subsequent acquire calls block until another thread releases. This is useful for managing pools of interchangeable resources like connections, file handles, or worker slots.

### Binary Semaphores

A binary semaphore has a maximum count of one and can serve as a signaling mechanism or a simple lock. Unlike mutexes, binary semaphores do not have ownership — any thread can signal them. This makes them useful for signaling between threads (e.g., one thread signals that data is ready for another to consume) but less safe than mutexes for protecting critical sections.

### Bounded Buffers

A bounded buffer uses two semaphores — one counting empty slots and one counting full slots — along with a mutex to protect the buffer itself. Producers acquire an empty-slot semaphore and release a full-slot semaphore after adding an item. Consumers do the reverse. This pattern ensures producers block when the buffer is full and consumers block when it is empty.

### Resource Pools

Semaphores naturally model resource pools where a fixed number of identical resources are available for concurrent use. Database connection pools, for example, use a semaphore initialized to the maximum number of connections. Each thread acquires the semaphore before obtaining a connection and releases it when done, preventing resource exhaustion.

## Best Practices

- Prefer mutexes over binary semaphores for protecting critical sections, as mutexes enforce ownership semantics.
- Always pair acquire and release operations carefully to avoid resource leaks or permanent blocking.
- Use counting semaphores to implement backpressure and prevent resource exhaustion in concurrent systems.
- Consider using higher-level abstractions (monitors, channels) when available, falling back to semaphores for lower-level control.

## Common Interview Questions

- [ ] What is the difference between a binary semaphore and a mutex?
- [ ] How would you implement a bounded buffer using semaphores?
- [ ] Explain how counting semaphores can be used to manage a database connection pool.
- [ ] Why might you choose a semaphore over a condition variable for inter-thread signaling?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Locks & Mutexes](../concepts/locks_and_mutexes.md)
- [Producer-Consumer](../problems/producer_consumer.md)
- [Readers-Writers](../problems/reader_writer.md)
