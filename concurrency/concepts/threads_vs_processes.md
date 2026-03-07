# Threads vs Processes

## Overview

Threads and processes are the two fundamental units of execution in modern operating systems. A process is an independent program in execution with its own memory space, file descriptors, and system resources. Threads, on the other hand, are lightweight units of execution that share the same memory space within a process. This shared memory model makes threads more efficient for communication but introduces challenges around data consistency and synchronization.

Context switching between threads is significantly cheaper than between processes because threads share the same address space and resources. However, this advantage comes with trade-offs: a crash in one thread can bring down the entire process, whereas processes are isolated from each other. Languages like Python introduce additional complexity through the Global Interpreter Lock (GIL), which prevents true parallel execution of Python bytecode across threads, making multiprocessing preferable for CPU-bound workloads.

Green threads (also called virtual threads or fibers) provide an alternative model where the language runtime, rather than the OS, manages scheduling. This allows thousands or even millions of concurrent tasks with minimal overhead. Go's goroutines, Erlang's processes, and Java's virtual threads (Project Loom) are prominent examples. Understanding when to use threads, processes, or green threads is essential for designing performant concurrent systems.

## Key Concepts

### Memory Model

Processes have isolated address spaces and communicate via IPC mechanisms such as pipes, shared memory segments, or message queues. Threads within a process share heap memory, global variables, and file descriptors, which makes communication fast but requires careful synchronization to avoid data corruption.

### Context Switching

A context switch saves the state of the current execution unit and restores another. Thread context switches are faster because they only require saving registers and the stack pointer, while process switches also involve flushing TLB entries and swapping page tables. High context switch rates can degrade performance significantly.

### Global Interpreter Lock (GIL)

The GIL is a mutex in CPython that allows only one thread to execute Python bytecode at a time. While it simplifies memory management and makes C extensions thread-safe, it prevents CPU-bound Python code from utilizing multiple cores. I/O-bound tasks still benefit from threading because the GIL is released during I/O operations.

### Green Threads

Green threads are scheduled by the application runtime rather than the OS kernel, enabling extremely lightweight concurrency. They are multiplexed onto a smaller number of OS threads. Go's goroutines use an M:N threading model where M goroutines are mapped to N OS threads, providing both concurrency and parallelism with minimal per-goroutine overhead.

## Best Practices

- Use multiprocessing for CPU-bound work in Python to bypass the GIL; use threading for I/O-bound tasks.
- Prefer message passing (queues, channels) over shared mutable state to reduce synchronization complexity.
- Profile and measure context switch overhead before choosing between threads and processes for your workload.
- Consider green threads or async I/O for highly concurrent I/O-bound applications with thousands of connections.

## Common Interview Questions

- [ ] What are the key differences between threads and processes in terms of memory, scheduling, and fault isolation?
- [ ] How does the Python GIL affect multithreaded programs, and what strategies can you use to work around it?
- [ ] Explain the M:N threading model used by Go's goroutines and its advantages over 1:1 threading.
- [ ] When would you choose multiprocessing over multithreading in a real-world application?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Locks & Mutexes](../concepts/locks_and_mutexes.md)
- [Thread Pools](../concepts/thread_pools.md)
- [Async Patterns](../concepts/async_patterns.md)
