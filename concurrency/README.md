# Concurrency & Multithreading

## Core Concepts

| Concept | Description |
|---------|-------------|
| Process vs Thread | Process = isolated memory space; Thread = lightweight, shared memory within a process |
| Parallelism vs Concurrency | Parallelism = simultaneous execution; Concurrency = managing multiple tasks (may interleave) |
| Race Condition | Two threads access shared data simultaneously, causing unpredictable results |
| Deadlock | Two or more threads waiting on each other indefinitely |
| Livelock | Threads keep responding to each other without progressing |
| Starvation | A thread never gets access to a shared resource |
| Mutex / Lock | Ensures only one thread accesses a critical section at a time |
| Semaphore | Allows a fixed number of threads to access a resource concurrently |
| Monitor | High-level synchronization construct (lock + condition variable) |

## Python (`python/`)

Key modules to practice:

| Module | Use Case |
|--------|----------|
| `threading` | I/O-bound tasks, thread-based concurrency |
| `multiprocessing` | CPU-bound tasks, bypasses the GIL |
| `asyncio` | Async I/O, coroutines, event loops |
| `concurrent.futures` | High-level interface for thread/process pools |
| `queue.Queue` | Thread-safe FIFO queue |

### Python GIL (Global Interpreter Lock)
- CPython has a GIL that prevents true parallel thread execution for CPU-bound work
- Use `multiprocessing` or C extensions for CPU parallelism
- `asyncio` and `threading` are effective for I/O-bound tasks

## Java (`java/`)

Key APIs to practice:

| API | Use Case |
|-----|----------|
| `Thread`, `Runnable` | Basic thread creation |
| `synchronized`, `volatile` | Low-level synchronization |
| `ReentrantLock`, `ReadWriteLock` | Explicit locking |
| `ExecutorService`, `ThreadPoolExecutor` | Thread pool management |
| `CompletableFuture` | Async composition |
| `CountDownLatch`, `CyclicBarrier`, `Semaphore` | Coordination primitives |
| `ConcurrentHashMap`, `BlockingQueue` | Thread-safe collections |
| `AtomicInteger`, `AtomicReference` | Lock-free atomic operations |

## Classic Interview Problems

- [ ] Producer-Consumer (bounded buffer)
- [ ] Readers-Writers problem
- [ ] Dining Philosophers
- [ ] Print in Order (LeetCode 1114)
- [ ] Print FooBar Alternately (LeetCode 1115)
- [ ] Building H2O (LeetCode 1117)
- [ ] Web Crawler Multithreaded (LeetCode 1242)
- [ ] Thread-safe bounded blocking queue
- [ ] Rate limiter with token bucket

## Study Checklist

- [ ] Understand process vs thread lifecycle
- [ ] Implement mutex/lock-based synchronization
- [ ] Practice with thread pools and executors
- [ ] Implement producer-consumer in Python and Java
- [ ] Understand and use async/await (Python) / CompletableFuture (Java)
- [ ] Know how to detect and prevent deadlocks
