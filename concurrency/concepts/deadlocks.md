# Deadlocks

## Overview

A deadlock occurs when two or more threads are blocked forever, each waiting for a resource held by another thread in the group. Deadlocks are one of the most insidious concurrency bugs because the program does not crash or throw an error — it simply hangs. Understanding the conditions that lead to deadlocks is essential for designing systems that avoid them.

The four Coffman conditions must all hold simultaneously for a deadlock to occur: mutual exclusion (at least one resource is non-shareable), hold-and-wait (a thread holds one resource while waiting for another), no preemption (resources cannot be forcibly taken from a thread), and circular wait (a circular chain of threads exists where each waits for a resource held by the next). Breaking any one of these conditions prevents deadlocks.

Deadlock handling strategies fall into three categories: prevention (design the system so that at least one Coffman condition can never hold), avoidance (dynamically check resource allocation to ensure the system stays in a safe state, as in the Banker's algorithm), and detection with recovery (allow deadlocks to occur but detect them via cycle detection in resource allocation graphs and recover by terminating or rolling back threads). Each approach has different performance and complexity trade-offs.

## Key Concepts

### Mutual Exclusion

At least one resource must be held in a non-shareable mode. If a resource can be shared (like a read-only file), deadlocks on that resource cannot occur. However, many resources such as printers, database rows being written, and exclusive locks are inherently non-shareable.

### Hold-and-Wait

A thread holding at least one resource is waiting to acquire additional resources held by other threads. This condition can be prevented by requiring threads to request all needed resources atomically before execution begins, or by releasing all held resources before requesting new ones.

### No Preemption

Resources cannot be forcibly removed from threads that hold them. Allowing preemption means that if a thread cannot acquire a needed resource, its currently held resources are released and added back to the available pool. This is feasible for resources whose state can be saved and restored, such as CPU registers or memory pages.

### Circular Wait

A closed chain of threads exists such that each thread holds at least one resource needed by the next thread in the chain. The most common prevention technique is to impose a total ordering on all resource types and require threads to acquire resources in strictly increasing order.

### Detection and Recovery

Deadlock detection algorithms periodically build a wait-for graph and check for cycles. When a cycle is found, the system recovers by selecting a victim thread to terminate or roll back. Databases commonly use this approach, automatically detecting and resolving deadlocks by aborting one of the involved transactions.

## Best Practices

- Establish and enforce a consistent global ordering for lock acquisition across the entire codebase.
- Use timeout-based lock acquisition (try-lock with timeout) to detect potential deadlocks at runtime.
- Minimize the number of locks held simultaneously and keep critical sections as short as possible.
- Consider using lock-free data structures or actor-based models to eliminate lock-based deadlocks entirely.

## Common Interview Questions

- [ ] What are the four Coffman conditions for deadlock, and how can you break each one?
- [ ] Describe the Banker's algorithm and explain how it prevents deadlocks.
- [ ] How do databases typically detect and resolve deadlocks?
- [ ] Given a code example with two locks acquired in different orders by two threads, identify and fix the deadlock.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Locks & Mutexes](../concepts/locks_and_mutexes.md)
- [Dining Philosophers](../problems/dining_philosophers.md)
- [Race Conditions](../concepts/race_conditions.md)
