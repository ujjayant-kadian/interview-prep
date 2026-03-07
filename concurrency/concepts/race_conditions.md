# Race Conditions

## Overview

A race condition occurs when the behavior of a program depends on the relative timing or interleaving of multiple threads or processes. The outcome becomes non-deterministic, leading to bugs that are difficult to reproduce and debug. Race conditions are among the most common and dangerous concurrency bugs, often causing data corruption, security vulnerabilities, and inconsistent application state.

Data races are a specific type of race condition where two or more threads access the same memory location concurrently and at least one access is a write, with no synchronization between them. The check-then-act pattern is a classic source of race conditions: a thread checks a condition and then acts on it, but the condition may change between the check and the act due to another thread's intervention. Similarly, compound actions like read-modify-write (e.g., incrementing a counter) are not atomic and require synchronization.

Memory visibility is another subtle aspect of race conditions. Modern CPUs use caches, store buffers, and out-of-order execution, which means that writes by one thread may not be immediately visible to other threads without proper memory barriers or synchronization. Languages like Java formalize this in their memory model, requiring volatile variables or synchronized blocks to establish happens-before relationships that guarantee visibility across threads.

## Key Concepts

### Data Races

A data race occurs when two threads access the same variable concurrently, at least one access is a write, and there is no synchronization ordering the accesses. Data races cause undefined behavior in languages like C and C++. In Java and Go, data races lead to unpredictable values but not undefined behavior due to stronger memory model guarantees.

### Check-Then-Act

The check-then-act pattern involves testing a condition and then performing an action based on the result. If another thread modifies the condition between the check and the act, the action may be invalid. Examples include checking if a file exists before creating it, or checking a map for a key before inserting. Solutions include using atomic operations or holding a lock across both the check and the act.

### Compound Actions

Compound actions like read-modify-write (incrementing a counter, appending to a list) consist of multiple steps that must execute atomically to be correct. Without synchronization, interleaving threads can produce lost updates. Atomic variables (AtomicInteger in Java, atomic in C++) or locks can make compound actions thread-safe.

### Memory Visibility

Due to CPU caching and compiler optimizations, changes made by one thread may not be visible to others without explicit synchronization. Memory barriers (fences) and constructs like Java's volatile keyword or C++'s std::atomic ensure that writes are flushed and visible across threads in the expected order.

## Best Practices

- Use thread-safe collections and atomic variables instead of manual synchronization where possible.
- Make shared data immutable whenever feasible to eliminate the possibility of data races.
- Use static analysis tools (ThreadSanitizer, Helgrind) to detect data races during development.
- Encapsulate all accesses to shared mutable state behind a single lock or synchronized interface.
- Test concurrent code with stress tests and randomized scheduling to increase the likelihood of exposing race conditions.

## Common Interview Questions

- [ ] What is the difference between a race condition and a data race?
- [ ] Give an example of a check-then-act race condition and explain how to fix it.
- [ ] How do memory visibility issues differ from atomicity issues in concurrent programming?
- [ ] What tools can you use to detect race conditions in production or testing environments?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Locks & Mutexes](../concepts/locks_and_mutexes.md)
- [Deadlocks](../concepts/deadlocks.md)
- [Producer-Consumer](../problems/producer_consumer.md)
