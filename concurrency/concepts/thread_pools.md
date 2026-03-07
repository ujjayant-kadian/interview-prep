# Thread Pools

## Overview

A thread pool is a collection of pre-created worker threads that wait for and execute tasks submitted to a shared task queue. Instead of creating and destroying a thread for each unit of work, a thread pool amortizes the cost of thread creation and limits the number of concurrent threads, preventing resource exhaustion. Thread pools are a cornerstone of server-side applications, job processing systems, and any architecture that handles many short-lived tasks.

The design of a thread pool involves several key decisions: the number of worker threads (pool size), the type and capacity of the task queue, the rejection policy when the queue is full, and the thread lifecycle management. Pool sizing depends on the nature of the workload — CPU-bound tasks benefit from a pool size close to the number of available cores, while I/O-bound tasks can use larger pools since threads spend much of their time blocked on I/O. Dynamic sizing strategies can adjust the pool based on current load.

Java's ExecutorService and Python's concurrent.futures module are widely used thread pool implementations. Java provides several factory methods via Executors: fixed thread pools, cached thread pools (which create threads on demand), and scheduled thread pools for delayed or periodic tasks. Python's ThreadPoolExecutor and ProcessPoolExecutor provide a unified interface for both thread-based and process-based parallelism, with futures for tracking task completion.

## Key Concepts

### Worker Threads

Worker threads are long-lived threads that continuously dequeue and execute tasks from a shared work queue. They eliminate the overhead of thread creation and destruction for each task. Workers typically run in a loop: dequeue a task, execute it, handle any exceptions, and return to waiting for the next task.

### Task Queues

The task queue holds submitted work items until a worker thread is available to process them. Bounded queues provide backpressure (blocking producers when full), while unbounded queues risk memory exhaustion. Priority queues allow higher-priority tasks to be processed first. The choice of queue type significantly affects system behavior under load.

### Pool Sizing Strategies

Optimal pool size depends on the workload profile. For CPU-bound tasks, the ideal size is typically the number of available CPU cores. For I/O-bound tasks, larger pools are appropriate since threads spend time waiting. Little's Law (L = lambda * W) and empirical benchmarking help determine the right size. Some pools dynamically resize based on queue depth and utilization.

### Executors and concurrent.futures

Java's Executor framework provides a standard API for task submission, with implementations ranging from single-threaded to fork-join pools. Python's concurrent.futures module offers ThreadPoolExecutor and ProcessPoolExecutor with a clean Future-based API for submitting callables and retrieving results, including support for as_completed and map operations.

## Best Practices

- Size thread pools based on workload characteristics: core count for CPU-bound, larger for I/O-bound tasks.
- Use bounded task queues with appropriate rejection policies to prevent out-of-memory conditions under load.
- Implement proper shutdown procedures that allow in-flight tasks to complete before terminating workers.
- Monitor pool metrics (queue depth, active threads, task latency) to detect saturation and tune pool parameters.

## Common Interview Questions

- [ ] How do you determine the optimal size for a thread pool?
- [ ] What are the trade-offs between fixed-size and dynamically-sized thread pools?
- [ ] Explain the difference between ThreadPoolExecutor and ProcessPoolExecutor in Python.
- [ ] What happens when a thread pool's task queue is full, and how should you handle it?
- [ ] How would you implement graceful shutdown for a thread pool?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Threads vs Processes](../concepts/threads_vs_processes.md)
- [Async Patterns](../concepts/async_patterns.md)
- [Producer-Consumer](../problems/producer_consumer.md)
