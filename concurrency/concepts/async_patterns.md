# Async Patterns

## Overview

Asynchronous programming patterns enable programs to perform non-blocking I/O operations and manage many concurrent tasks without dedicating a thread to each one. At the core of most async systems is an event loop that continuously polls for completed I/O operations and dispatches callbacks or resumes suspended coroutines. This model is especially effective for I/O-bound workloads like web servers, API gateways, and real-time messaging systems.

The evolution of async patterns reflects a progression toward more readable and maintainable code. Callbacks were the earliest approach, where a function is passed to be invoked when an operation completes. Callbacks lead to deeply nested, hard-to-follow code (callback hell). Futures and promises provide a more structured abstraction representing a value that will be available in the future, enabling chaining and composition. The async/await syntax, now available in Python, JavaScript, Rust, C#, and others, allows asynchronous code to be written in a sequential style while retaining non-blocking behavior under the hood.

Coroutines are the mechanism underlying async/await in many languages. Unlike threads, coroutines cooperatively yield control at explicit suspension points (await expressions), making their execution deterministic within a single thread. This eliminates many classes of concurrency bugs but introduces new challenges around blocking calls (which stall the event loop) and managing cancellation and timeouts in long-running async workflows.

## Key Concepts

### Event Loops

An event loop is a single-threaded control structure that waits for and dispatches events or messages. It polls for I/O readiness using OS primitives like epoll (Linux), kqueue (macOS/BSD), or IOCP (Windows), then invokes registered callbacks or resumes coroutines. Node.js, Python's asyncio, and Tokio (Rust) are built around event loops.

### Futures and Promises

A future (or promise) represents a computation that has not yet completed. It provides methods to check for completion, retrieve the result, or chain additional computations. Futures decouple the initiation of an operation from the consumption of its result, enabling concurrent execution of independent operations and structured error handling.

### Async/Await

The async/await syntax allows developers to write asynchronous code that looks sequential. An async function returns a coroutine or future, and the await keyword suspends execution until the awaited operation completes. The compiler or runtime transforms async functions into state machines that can be efficiently scheduled by the event loop.

### Callbacks and Callback Hell

Callbacks are functions passed as arguments to be executed upon completion of an async operation. While simple in concept, nesting multiple callbacks leads to deeply indented, hard-to-maintain code known as callback hell. Promises and async/await were invented specifically to address this problem.

### Coroutines

Coroutines are generalizations of functions that can suspend and resume their execution. They enable cooperative multitasking where the programmer explicitly decides when to yield control. Python generators, Kotlin coroutines, and Lua coroutines all use this concept. Unlike threads, coroutines do not require OS scheduling or synchronization primitives.

## Best Practices

- Never call blocking I/O from within an async context — offload blocking work to a thread pool.
- Use structured concurrency (task groups, nurseries) to manage the lifecycle and error propagation of concurrent tasks.
- Set timeouts on all async operations to prevent indefinite hangs in production systems.
- Prefer async/await over raw callbacks for readability and maintainability.
- Be aware of cancellation semantics in your async framework and handle cleanup properly.

## Common Interview Questions

- [ ] Explain how an event loop works and why it is efficient for I/O-bound workloads.
- [ ] What is the difference between concurrency and parallelism in the context of async programming?
- [ ] How does async/await differ from traditional threading in terms of resource usage and programming model?
- [ ] What happens if you call a blocking function inside an async coroutine, and how can you avoid the problem?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Threads vs Processes](../concepts/threads_vs_processes.md)
- [Thread Pools](../concepts/thread_pools.md)
- [Producer-Consumer](../problems/producer_consumer.md)
