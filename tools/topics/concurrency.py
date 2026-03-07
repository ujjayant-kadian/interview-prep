SECTION = {
    "base_dir": "concurrency",
    "title": "Concurrency & Multithreading",
    "description": "Threading, synchronization, async patterns, and classic concurrency problems.",
    "categories": {
        "concepts": {
            "title": "Core Concepts",
            "topics": [
                {
                    "filename": "threads_vs_processes.md",
                    "title": "Threads vs Processes",
                    "overview": (
                        "Threads and processes are the two fundamental units of execution in modern operating systems. "
                        "A process is an independent program in execution with its own memory space, file descriptors, and "
                        "system resources. Threads, on the other hand, are lightweight units of execution that share the "
                        "same memory space within a process. This shared memory model makes threads more efficient for "
                        "communication but introduces challenges around data consistency and synchronization.\n\n"
                        "Context switching between threads is significantly cheaper than between processes because threads "
                        "share the same address space and resources. However, this advantage comes with trade-offs: a crash "
                        "in one thread can bring down the entire process, whereas processes are isolated from each other. "
                        "Languages like Python introduce additional complexity through the Global Interpreter Lock (GIL), "
                        "which prevents true parallel execution of Python bytecode across threads, making multiprocessing "
                        "preferable for CPU-bound workloads.\n\n"
                        "Green threads (also called virtual threads or fibers) provide an alternative model where the "
                        "language runtime, rather than the OS, manages scheduling. This allows thousands or even millions "
                        "of concurrent tasks with minimal overhead. Go's goroutines, Erlang's processes, and Java's virtual "
                        "threads (Project Loom) are prominent examples. Understanding when to use threads, processes, or "
                        "green threads is essential for designing performant concurrent systems."
                    ),
                    "key_concepts": [
                        (
                            "Memory Model",
                            "Processes have isolated address spaces and communicate via IPC mechanisms such as pipes, "
                            "shared memory segments, or message queues. Threads within a process share heap memory, "
                            "global variables, and file descriptors, which makes communication fast but requires careful "
                            "synchronization to avoid data corruption."
                        ),
                        (
                            "Context Switching",
                            "A context switch saves the state of the current execution unit and restores another. Thread "
                            "context switches are faster because they only require saving registers and the stack pointer, "
                            "while process switches also involve flushing TLB entries and swapping page tables. High context "
                            "switch rates can degrade performance significantly."
                        ),
                        (
                            "Global Interpreter Lock (GIL)",
                            "The GIL is a mutex in CPython that allows only one thread to execute Python bytecode at a time. "
                            "While it simplifies memory management and makes C extensions thread-safe, it prevents CPU-bound "
                            "Python code from utilizing multiple cores. I/O-bound tasks still benefit from threading because "
                            "the GIL is released during I/O operations."
                        ),
                        (
                            "Green Threads",
                            "Green threads are scheduled by the application runtime rather than the OS kernel, enabling "
                            "extremely lightweight concurrency. They are multiplexed onto a smaller number of OS threads. "
                            "Go's goroutines use an M:N threading model where M goroutines are mapped to N OS threads, "
                            "providing both concurrency and parallelism with minimal per-goroutine overhead."
                        ),
                    ],
                    "best_practices": [
                        "Use multiprocessing for CPU-bound work in Python to bypass the GIL; use threading for I/O-bound tasks.",
                        "Prefer message passing (queues, channels) over shared mutable state to reduce synchronization complexity.",
                        "Profile and measure context switch overhead before choosing between threads and processes for your workload.",
                        "Consider green threads or async I/O for highly concurrent I/O-bound applications with thousands of connections.",
                    ],
                    "interview_questions": [
                        "What are the key differences between threads and processes in terms of memory, scheduling, and fault isolation?",
                        "How does the Python GIL affect multithreaded programs, and what strategies can you use to work around it?",
                        "Explain the M:N threading model used by Go's goroutines and its advantages over 1:1 threading.",
                        "When would you choose multiprocessing over multithreading in a real-world application?",
                    ],
                    "related": [
                        ("Locks & Mutexes", "../concepts/locks_and_mutexes.md"),
                        ("Thread Pools", "../concepts/thread_pools.md"),
                        ("Async Patterns", "../concepts/async_patterns.md"),
                    ],
                },
                {
                    "filename": "locks_and_mutexes.md",
                    "title": "Locks & Mutexes",
                    "overview": (
                        "Locks and mutexes are the most fundamental synchronization primitives used to protect shared "
                        "resources in concurrent programs. A mutex (mutual exclusion) ensures that only one thread can "
                        "access a critical section at a time. When a thread acquires a lock, all other threads attempting "
                        "to acquire the same lock will block until it is released. This simple mechanism is the building "
                        "block upon which more sophisticated synchronization constructs are built.\n\n"
                        "Beyond basic mutexes, several specialized lock types address different concurrency patterns. "
                        "Reentrant locks (recursive locks) allow the same thread to acquire the lock multiple times without "
                        "deadlocking, which is useful in recursive algorithms. Read-write locks permit multiple concurrent "
                        "readers but exclusive access for writers, optimizing scenarios where reads vastly outnumber writes. "
                        "Spin locks busy-wait rather than blocking, which can be more efficient for very short critical "
                        "sections on multiprocessor systems.\n\n"
                        "Lock-free programming takes a different approach entirely, using atomic operations like "
                        "compare-and-swap (CAS) to achieve thread safety without locks. While lock-free algorithms can "
                        "offer better scalability and avoid problems like priority inversion and deadlocks, they are "
                        "notoriously difficult to design and verify correctly. Understanding the trade-offs between "
                        "lock-based and lock-free approaches is crucial for building high-performance concurrent systems."
                    ),
                    "key_concepts": [
                        (
                            "Mutex",
                            "A mutex provides mutual exclusion by allowing only one thread to hold the lock at any time. "
                            "Attempting to lock an already-held mutex causes the calling thread to block. Mutexes should "
                            "always be released in the same scope they are acquired, ideally using RAII patterns or "
                            "context managers to guarantee release even when exceptions occur."
                        ),
                        (
                            "Reentrant Locks",
                            "A reentrant lock maintains an ownership count, allowing the owning thread to acquire it "
                            "multiple times. Each acquisition must be paired with a release. Java's ReentrantLock and "
                            "Python's threading.RLock are common implementations. They prevent self-deadlock in recursive "
                            "code but add overhead compared to non-reentrant mutexes."
                        ),
                        (
                            "Read-Write Locks",
                            "Read-write locks distinguish between shared (read) and exclusive (write) access. Multiple "
                            "readers can hold the lock simultaneously, but a writer requires exclusive access. This "
                            "improves throughput in read-heavy workloads but introduces complexity around writer starvation "
                            "and fairness policies."
                        ),
                        (
                            "Spin Locks",
                            "Spin locks repeatedly check if the lock is available rather than yielding the CPU. They avoid "
                            "the overhead of context switches and are suitable for very short critical sections on "
                            "multiprocessor systems. On single-processor systems or for long critical sections, spin locks "
                            "waste CPU cycles and should be avoided."
                        ),
                        (
                            "Lock-Free Programming",
                            "Lock-free algorithms use atomic operations such as compare-and-swap (CAS) and load-linked/"
                            "store-conditional to synchronize access without locks. They guarantee that at least one thread "
                            "makes progress at any time, avoiding deadlocks and reducing contention. Common lock-free data "
                            "structures include queues, stacks, and hash maps."
                        ),
                    ],
                    "best_practices": [
                        "Always release locks in the reverse order of acquisition and use RAII or context managers to prevent leaks.",
                        "Minimize the duration of critical sections to reduce contention and improve throughput.",
                        "Prefer read-write locks over exclusive locks when the workload is read-dominated.",
                        "Avoid lock-free programming unless profiling shows that lock contention is a proven bottleneck.",
                        "Document lock ordering conventions to prevent deadlocks in code with multiple locks.",
                    ],
                    "interview_questions": [
                        "What is the difference between a mutex and a spin lock, and when would you use each?",
                        "Explain how a read-write lock works and describe a scenario where it outperforms a standard mutex.",
                        "What is a reentrant lock and why might you need one?",
                        "Describe the compare-and-swap operation and how it enables lock-free data structures.",
                    ],
                    "related": [
                        ("Deadlocks", "../concepts/deadlocks.md"),
                        ("Race Conditions", "../concepts/race_conditions.md"),
                        ("Semaphores", "../concepts/semaphores.md"),
                    ],
                },
                {
                    "filename": "deadlocks.md",
                    "title": "Deadlocks",
                    "overview": (
                        "A deadlock occurs when two or more threads are blocked forever, each waiting for a resource held "
                        "by another thread in the group. Deadlocks are one of the most insidious concurrency bugs because "
                        "the program does not crash or throw an error — it simply hangs. Understanding the conditions that "
                        "lead to deadlocks is essential for designing systems that avoid them.\n\n"
                        "The four Coffman conditions must all hold simultaneously for a deadlock to occur: mutual exclusion "
                        "(at least one resource is non-shareable), hold-and-wait (a thread holds one resource while waiting "
                        "for another), no preemption (resources cannot be forcibly taken from a thread), and circular wait "
                        "(a circular chain of threads exists where each waits for a resource held by the next). Breaking any "
                        "one of these conditions prevents deadlocks.\n\n"
                        "Deadlock handling strategies fall into three categories: prevention (design the system so that at "
                        "least one Coffman condition can never hold), avoidance (dynamically check resource allocation to "
                        "ensure the system stays in a safe state, as in the Banker's algorithm), and detection with recovery "
                        "(allow deadlocks to occur but detect them via cycle detection in resource allocation graphs and "
                        "recover by terminating or rolling back threads). Each approach has different performance and "
                        "complexity trade-offs."
                    ),
                    "key_concepts": [
                        (
                            "Mutual Exclusion",
                            "At least one resource must be held in a non-shareable mode. If a resource can be shared "
                            "(like a read-only file), deadlocks on that resource cannot occur. However, many resources "
                            "such as printers, database rows being written, and exclusive locks are inherently non-shareable."
                        ),
                        (
                            "Hold-and-Wait",
                            "A thread holding at least one resource is waiting to acquire additional resources held by "
                            "other threads. This condition can be prevented by requiring threads to request all needed "
                            "resources atomically before execution begins, or by releasing all held resources before "
                            "requesting new ones."
                        ),
                        (
                            "No Preemption",
                            "Resources cannot be forcibly removed from threads that hold them. Allowing preemption means "
                            "that if a thread cannot acquire a needed resource, its currently held resources are released "
                            "and added back to the available pool. This is feasible for resources whose state can be saved "
                            "and restored, such as CPU registers or memory pages."
                        ),
                        (
                            "Circular Wait",
                            "A closed chain of threads exists such that each thread holds at least one resource needed by "
                            "the next thread in the chain. The most common prevention technique is to impose a total ordering "
                            "on all resource types and require threads to acquire resources in strictly increasing order."
                        ),
                        (
                            "Detection and Recovery",
                            "Deadlock detection algorithms periodically build a wait-for graph and check for cycles. When "
                            "a cycle is found, the system recovers by selecting a victim thread to terminate or roll back. "
                            "Databases commonly use this approach, automatically detecting and resolving deadlocks by aborting "
                            "one of the involved transactions."
                        ),
                    ],
                    "best_practices": [
                        "Establish and enforce a consistent global ordering for lock acquisition across the entire codebase.",
                        "Use timeout-based lock acquisition (try-lock with timeout) to detect potential deadlocks at runtime.",
                        "Minimize the number of locks held simultaneously and keep critical sections as short as possible.",
                        "Consider using lock-free data structures or actor-based models to eliminate lock-based deadlocks entirely.",
                    ],
                    "interview_questions": [
                        "What are the four Coffman conditions for deadlock, and how can you break each one?",
                        "Describe the Banker's algorithm and explain how it prevents deadlocks.",
                        "How do databases typically detect and resolve deadlocks?",
                        "Given a code example with two locks acquired in different orders by two threads, identify and fix the deadlock.",
                    ],
                    "related": [
                        ("Locks & Mutexes", "../concepts/locks_and_mutexes.md"),
                        ("Dining Philosophers", "../problems/dining_philosophers.md"),
                        ("Race Conditions", "../concepts/race_conditions.md"),
                    ],
                },
                {
                    "filename": "race_conditions.md",
                    "title": "Race Conditions",
                    "overview": (
                        "A race condition occurs when the behavior of a program depends on the relative timing or "
                        "interleaving of multiple threads or processes. The outcome becomes non-deterministic, leading "
                        "to bugs that are difficult to reproduce and debug. Race conditions are among the most common "
                        "and dangerous concurrency bugs, often causing data corruption, security vulnerabilities, and "
                        "inconsistent application state.\n\n"
                        "Data races are a specific type of race condition where two or more threads access the same memory "
                        "location concurrently and at least one access is a write, with no synchronization between them. "
                        "The check-then-act pattern is a classic source of race conditions: a thread checks a condition and "
                        "then acts on it, but the condition may change between the check and the act due to another thread's "
                        "intervention. Similarly, compound actions like read-modify-write (e.g., incrementing a counter) are "
                        "not atomic and require synchronization.\n\n"
                        "Memory visibility is another subtle aspect of race conditions. Modern CPUs use caches, store "
                        "buffers, and out-of-order execution, which means that writes by one thread may not be immediately "
                        "visible to other threads without proper memory barriers or synchronization. Languages like Java "
                        "formalize this in their memory model, requiring volatile variables or synchronized blocks to "
                        "establish happens-before relationships that guarantee visibility across threads."
                    ),
                    "key_concepts": [
                        (
                            "Data Races",
                            "A data race occurs when two threads access the same variable concurrently, at least one "
                            "access is a write, and there is no synchronization ordering the accesses. Data races cause "
                            "undefined behavior in languages like C and C++. In Java and Go, data races lead to "
                            "unpredictable values but not undefined behavior due to stronger memory model guarantees."
                        ),
                        (
                            "Check-Then-Act",
                            "The check-then-act pattern involves testing a condition and then performing an action based "
                            "on the result. If another thread modifies the condition between the check and the act, the "
                            "action may be invalid. Examples include checking if a file exists before creating it, or "
                            "checking a map for a key before inserting. Solutions include using atomic operations or "
                            "holding a lock across both the check and the act."
                        ),
                        (
                            "Compound Actions",
                            "Compound actions like read-modify-write (incrementing a counter, appending to a list) consist "
                            "of multiple steps that must execute atomically to be correct. Without synchronization, "
                            "interleaving threads can produce lost updates. Atomic variables (AtomicInteger in Java, "
                            "atomic in C++) or locks can make compound actions thread-safe."
                        ),
                        (
                            "Memory Visibility",
                            "Due to CPU caching and compiler optimizations, changes made by one thread may not be visible "
                            "to others without explicit synchronization. Memory barriers (fences) and constructs like "
                            "Java's volatile keyword or C++'s std::atomic ensure that writes are flushed and visible "
                            "across threads in the expected order."
                        ),
                    ],
                    "best_practices": [
                        "Use thread-safe collections and atomic variables instead of manual synchronization where possible.",
                        "Make shared data immutable whenever feasible to eliminate the possibility of data races.",
                        "Use static analysis tools (ThreadSanitizer, Helgrind) to detect data races during development.",
                        "Encapsulate all accesses to shared mutable state behind a single lock or synchronized interface.",
                        "Test concurrent code with stress tests and randomized scheduling to increase the likelihood of exposing race conditions.",
                    ],
                    "interview_questions": [
                        "What is the difference between a race condition and a data race?",
                        "Give an example of a check-then-act race condition and explain how to fix it.",
                        "How do memory visibility issues differ from atomicity issues in concurrent programming?",
                        "What tools can you use to detect race conditions in production or testing environments?",
                    ],
                    "related": [
                        ("Locks & Mutexes", "../concepts/locks_and_mutexes.md"),
                        ("Deadlocks", "../concepts/deadlocks.md"),
                        ("Producer-Consumer", "../problems/producer_consumer.md"),
                    ],
                },
                {
                    "filename": "semaphores.md",
                    "title": "Semaphores",
                    "overview": (
                        "A semaphore is a synchronization primitive that maintains an integer counter and supports two "
                        "atomic operations: wait (P/acquire, which decrements the counter and blocks if it would go below "
                        "zero) and signal (V/release, which increments the counter and wakes a blocked thread). Semaphores "
                        "generalize mutexes by allowing a configurable number of threads to access a resource concurrently, "
                        "making them versatile tools for controlling access to shared resources.\n\n"
                        "Binary semaphores have a maximum count of one and behave similarly to mutexes, though they differ "
                        "in ownership semantics — any thread can release a binary semaphore, whereas a mutex can typically "
                        "only be released by the thread that acquired it. Counting semaphores allow up to N concurrent "
                        "accesses, which is ideal for managing resource pools such as database connection pools, thread "
                        "pools, or rate limiters.\n\n"
                        "Semaphores are widely used in classic concurrency patterns. The bounded buffer (producer-consumer) "
                        "problem uses two counting semaphores to track empty and full slots. Dining philosophers and "
                        "readers-writers problems also have elegant semaphore-based solutions. While higher-level "
                        "abstractions like monitors and channels have largely replaced semaphores in modern application "
                        "code, understanding semaphores remains essential for systems programming and for grasping the "
                        "foundations upon which those abstractions are built."
                    ),
                    "key_concepts": [
                        (
                            "Counting Semaphores",
                            "A counting semaphore maintains a count that represents the number of available resources. "
                            "Each acquire decrements the count; each release increments it. When the count reaches zero, "
                            "subsequent acquire calls block until another thread releases. This is useful for managing "
                            "pools of interchangeable resources like connections, file handles, or worker slots."
                        ),
                        (
                            "Binary Semaphores",
                            "A binary semaphore has a maximum count of one and can serve as a signaling mechanism or a "
                            "simple lock. Unlike mutexes, binary semaphores do not have ownership — any thread can signal "
                            "them. This makes them useful for signaling between threads (e.g., one thread signals that data "
                            "is ready for another to consume) but less safe than mutexes for protecting critical sections."
                        ),
                        (
                            "Bounded Buffers",
                            "A bounded buffer uses two semaphores — one counting empty slots and one counting full slots — "
                            "along with a mutex to protect the buffer itself. Producers acquire an empty-slot semaphore "
                            "and release a full-slot semaphore after adding an item. Consumers do the reverse. This "
                            "pattern ensures producers block when the buffer is full and consumers block when it is empty."
                        ),
                        (
                            "Resource Pools",
                            "Semaphores naturally model resource pools where a fixed number of identical resources are "
                            "available for concurrent use. Database connection pools, for example, use a semaphore "
                            "initialized to the maximum number of connections. Each thread acquires the semaphore before "
                            "obtaining a connection and releases it when done, preventing resource exhaustion."
                        ),
                    ],
                    "best_practices": [
                        "Prefer mutexes over binary semaphores for protecting critical sections, as mutexes enforce ownership semantics.",
                        "Always pair acquire and release operations carefully to avoid resource leaks or permanent blocking.",
                        "Use counting semaphores to implement backpressure and prevent resource exhaustion in concurrent systems.",
                        "Consider using higher-level abstractions (monitors, channels) when available, falling back to semaphores for lower-level control.",
                    ],
                    "interview_questions": [
                        "What is the difference between a binary semaphore and a mutex?",
                        "How would you implement a bounded buffer using semaphores?",
                        "Explain how counting semaphores can be used to manage a database connection pool.",
                        "Why might you choose a semaphore over a condition variable for inter-thread signaling?",
                    ],
                    "related": [
                        ("Locks & Mutexes", "../concepts/locks_and_mutexes.md"),
                        ("Producer-Consumer", "../problems/producer_consumer.md"),
                        ("Readers-Writers", "../problems/reader_writer.md"),
                    ],
                },
                {
                    "filename": "async_patterns.md",
                    "title": "Async Patterns",
                    "overview": (
                        "Asynchronous programming patterns enable programs to perform non-blocking I/O operations and "
                        "manage many concurrent tasks without dedicating a thread to each one. At the core of most async "
                        "systems is an event loop that continuously polls for completed I/O operations and dispatches "
                        "callbacks or resumes suspended coroutines. This model is especially effective for I/O-bound "
                        "workloads like web servers, API gateways, and real-time messaging systems.\n\n"
                        "The evolution of async patterns reflects a progression toward more readable and maintainable code. "
                        "Callbacks were the earliest approach, where a function is passed to be invoked when an operation "
                        "completes. Callbacks lead to deeply nested, hard-to-follow code (callback hell). Futures and "
                        "promises provide a more structured abstraction representing a value that will be available in the "
                        "future, enabling chaining and composition. The async/await syntax, now available in Python, "
                        "JavaScript, Rust, C#, and others, allows asynchronous code to be written in a sequential style "
                        "while retaining non-blocking behavior under the hood.\n\n"
                        "Coroutines are the mechanism underlying async/await in many languages. Unlike threads, coroutines "
                        "cooperatively yield control at explicit suspension points (await expressions), making their "
                        "execution deterministic within a single thread. This eliminates many classes of concurrency bugs "
                        "but introduces new challenges around blocking calls (which stall the event loop) and managing "
                        "cancellation and timeouts in long-running async workflows."
                    ),
                    "key_concepts": [
                        (
                            "Event Loops",
                            "An event loop is a single-threaded control structure that waits for and dispatches events "
                            "or messages. It polls for I/O readiness using OS primitives like epoll (Linux), kqueue "
                            "(macOS/BSD), or IOCP (Windows), then invokes registered callbacks or resumes coroutines. "
                            "Node.js, Python's asyncio, and Tokio (Rust) are built around event loops."
                        ),
                        (
                            "Futures and Promises",
                            "A future (or promise) represents a computation that has not yet completed. It provides "
                            "methods to check for completion, retrieve the result, or chain additional computations. "
                            "Futures decouple the initiation of an operation from the consumption of its result, enabling "
                            "concurrent execution of independent operations and structured error handling."
                        ),
                        (
                            "Async/Await",
                            "The async/await syntax allows developers to write asynchronous code that looks sequential. "
                            "An async function returns a coroutine or future, and the await keyword suspends execution "
                            "until the awaited operation completes. The compiler or runtime transforms async functions "
                            "into state machines that can be efficiently scheduled by the event loop."
                        ),
                        (
                            "Callbacks and Callback Hell",
                            "Callbacks are functions passed as arguments to be executed upon completion of an async "
                            "operation. While simple in concept, nesting multiple callbacks leads to deeply indented, "
                            "hard-to-maintain code known as callback hell. Promises and async/await were invented "
                            "specifically to address this problem."
                        ),
                        (
                            "Coroutines",
                            "Coroutines are generalizations of functions that can suspend and resume their execution. "
                            "They enable cooperative multitasking where the programmer explicitly decides when to yield "
                            "control. Python generators, Kotlin coroutines, and Lua coroutines all use this concept. "
                            "Unlike threads, coroutines do not require OS scheduling or synchronization primitives."
                        ),
                    ],
                    "best_practices": [
                        "Never call blocking I/O from within an async context — offload blocking work to a thread pool.",
                        "Use structured concurrency (task groups, nurseries) to manage the lifecycle and error propagation of concurrent tasks.",
                        "Set timeouts on all async operations to prevent indefinite hangs in production systems.",
                        "Prefer async/await over raw callbacks for readability and maintainability.",
                        "Be aware of cancellation semantics in your async framework and handle cleanup properly.",
                    ],
                    "interview_questions": [
                        "Explain how an event loop works and why it is efficient for I/O-bound workloads.",
                        "What is the difference between concurrency and parallelism in the context of async programming?",
                        "How does async/await differ from traditional threading in terms of resource usage and programming model?",
                        "What happens if you call a blocking function inside an async coroutine, and how can you avoid the problem?",
                    ],
                    "related": [
                        ("Threads vs Processes", "../concepts/threads_vs_processes.md"),
                        ("Thread Pools", "../concepts/thread_pools.md"),
                        ("Producer-Consumer", "../problems/producer_consumer.md"),
                    ],
                },
                {
                    "filename": "thread_pools.md",
                    "title": "Thread Pools",
                    "overview": (
                        "A thread pool is a collection of pre-created worker threads that wait for and execute tasks "
                        "submitted to a shared task queue. Instead of creating and destroying a thread for each unit of "
                        "work, a thread pool amortizes the cost of thread creation and limits the number of concurrent "
                        "threads, preventing resource exhaustion. Thread pools are a cornerstone of server-side "
                        "applications, job processing systems, and any architecture that handles many short-lived tasks.\n\n"
                        "The design of a thread pool involves several key decisions: the number of worker threads (pool "
                        "size), the type and capacity of the task queue, the rejection policy when the queue is full, and "
                        "the thread lifecycle management. Pool sizing depends on the nature of the workload — CPU-bound "
                        "tasks benefit from a pool size close to the number of available cores, while I/O-bound tasks can "
                        "use larger pools since threads spend much of their time blocked on I/O. Dynamic sizing strategies "
                        "can adjust the pool based on current load.\n\n"
                        "Java's ExecutorService and Python's concurrent.futures module are widely used thread pool "
                        "implementations. Java provides several factory methods via Executors: fixed thread pools, cached "
                        "thread pools (which create threads on demand), and scheduled thread pools for delayed or periodic "
                        "tasks. Python's ThreadPoolExecutor and ProcessPoolExecutor provide a unified interface for both "
                        "thread-based and process-based parallelism, with futures for tracking task completion."
                    ),
                    "key_concepts": [
                        (
                            "Worker Threads",
                            "Worker threads are long-lived threads that continuously dequeue and execute tasks from a "
                            "shared work queue. They eliminate the overhead of thread creation and destruction for each "
                            "task. Workers typically run in a loop: dequeue a task, execute it, handle any exceptions, "
                            "and return to waiting for the next task."
                        ),
                        (
                            "Task Queues",
                            "The task queue holds submitted work items until a worker thread is available to process "
                            "them. Bounded queues provide backpressure (blocking producers when full), while unbounded "
                            "queues risk memory exhaustion. Priority queues allow higher-priority tasks to be processed "
                            "first. The choice of queue type significantly affects system behavior under load."
                        ),
                        (
                            "Pool Sizing Strategies",
                            "Optimal pool size depends on the workload profile. For CPU-bound tasks, the ideal size is "
                            "typically the number of available CPU cores. For I/O-bound tasks, larger pools are appropriate "
                            "since threads spend time waiting. Little's Law (L = lambda * W) and empirical benchmarking "
                            "help determine the right size. Some pools dynamically resize based on queue depth and utilization."
                        ),
                        (
                            "Executors and concurrent.futures",
                            "Java's Executor framework provides a standard API for task submission, with implementations "
                            "ranging from single-threaded to fork-join pools. Python's concurrent.futures module offers "
                            "ThreadPoolExecutor and ProcessPoolExecutor with a clean Future-based API for submitting "
                            "callables and retrieving results, including support for as_completed and map operations."
                        ),
                    ],
                    "best_practices": [
                        "Size thread pools based on workload characteristics: core count for CPU-bound, larger for I/O-bound tasks.",
                        "Use bounded task queues with appropriate rejection policies to prevent out-of-memory conditions under load.",
                        "Implement proper shutdown procedures that allow in-flight tasks to complete before terminating workers.",
                        "Monitor pool metrics (queue depth, active threads, task latency) to detect saturation and tune pool parameters.",
                    ],
                    "interview_questions": [
                        "How do you determine the optimal size for a thread pool?",
                        "What are the trade-offs between fixed-size and dynamically-sized thread pools?",
                        "Explain the difference between ThreadPoolExecutor and ProcessPoolExecutor in Python.",
                        "What happens when a thread pool's task queue is full, and how should you handle it?",
                        "How would you implement graceful shutdown for a thread pool?",
                    ],
                    "related": [
                        ("Threads vs Processes", "../concepts/threads_vs_processes.md"),
                        ("Async Patterns", "../concepts/async_patterns.md"),
                        ("Producer-Consumer", "../problems/producer_consumer.md"),
                    ],
                },
            ],
        },
        "problems": {
            "title": "Classic Problems",
            "topics": [
                {
                    "filename": "producer_consumer.md",
                    "title": "Producer-Consumer",
                    "overview": (
                        "The producer-consumer problem is one of the most fundamental concurrency problems, modeling "
                        "scenarios where one or more producer threads generate data and one or more consumer threads "
                        "process it. The two sides communicate through a shared buffer, and the core challenge is "
                        "coordinating access so that producers do not add to a full buffer and consumers do not remove "
                        "from an empty one. This pattern appears throughout computing: in I/O pipelines, message queues, "
                        "logging frameworks, and stream processing systems.\n\n"
                        "The canonical solution uses a bounded buffer (a fixed-size queue) protected by a mutex and two "
                        "condition variables — one to signal that the buffer is not full (waking blocked producers) and "
                        "one to signal that the buffer is not empty (waking blocked consumers). An equivalent solution "
                        "uses two counting semaphores to track empty and full slots. Blocking queue implementations in "
                        "standard libraries (Java's BlockingQueue, Python's queue.Queue) encapsulate this pattern.\n\n"
                        "Variations of the problem explore different producer-to-consumer ratios, multiple buffer pools, "
                        "priority-based consumption, and batched operations. In distributed systems, the pattern extends "
                        "to message brokers like Kafka, RabbitMQ, and SQS, where producers publish messages to topics "
                        "and consumers subscribe to them. Understanding the in-process version is essential for grasping "
                        "the distributed variants."
                    ),
                    "key_concepts": [
                        (
                            "Bounded Buffer",
                            "A bounded buffer is a fixed-capacity data structure (typically a circular array or linked "
                            "list) shared between producers and consumers. The fixed capacity creates natural backpressure: "
                            "producers must wait when the buffer is full, and consumers must wait when it is empty. The "
                            "buffer size affects throughput and latency — larger buffers absorb bursts but increase memory "
                            "usage and latency."
                        ),
                        (
                            "Blocking Queue",
                            "A blocking queue is a thread-safe queue that blocks on dequeue when empty and on enqueue "
                            "when full. It encapsulates the mutex and condition variable logic of the producer-consumer "
                            "pattern into a reusable data structure. Java's ArrayBlockingQueue and LinkedBlockingQueue, "
                            "and Python's queue.Queue, are standard implementations."
                        ),
                        (
                            "Condition Variables",
                            "Condition variables allow threads to wait for a specific condition to become true. In the "
                            "producer-consumer pattern, a 'not-full' condition variable wakes producers when space becomes "
                            "available, and a 'not-empty' condition variable wakes consumers when data arrives. Condition "
                            "variables must always be used with a mutex and checked in a while loop to handle spurious wakeups."
                        ),
                    ],
                    "best_practices": [
                        "Use standard library blocking queues instead of implementing producer-consumer synchronization from scratch.",
                        "Always check conditions in a while loop (not an if statement) when using condition variables to handle spurious wakeups.",
                        "Choose buffer size based on the variance in production and consumption rates — larger buffers smooth out bursts.",
                        "Implement a poison pill or shutdown signal mechanism to gracefully terminate producer and consumer threads.",
                    ],
                    "interview_questions": [
                        "Implement a thread-safe bounded buffer using a mutex and condition variables.",
                        "How does a blocking queue differ from a regular queue, and why is it useful for the producer-consumer problem?",
                        "What are spurious wakeups, and how do you guard against them in a producer-consumer implementation?",
                        "How would you extend the producer-consumer pattern to support multiple producers and multiple consumers?",
                    ],
                    "related": [
                        ("Semaphores", "../concepts/semaphores.md"),
                        ("Locks & Mutexes", "../concepts/locks_and_mutexes.md"),
                        ("Readers-Writers", "../problems/reader_writer.md"),
                    ],
                },
                {
                    "filename": "dining_philosophers.md",
                    "title": "Dining Philosophers",
                    "overview": (
                        "The dining philosophers problem, proposed by Dijkstra, illustrates the challenges of resource "
                        "allocation and deadlock avoidance in concurrent systems. Five philosophers sit at a round table "
                        "with a fork between each pair. To eat, a philosopher needs both adjacent forks. If every "
                        "philosopher picks up their left fork simultaneously, none can pick up their right fork, resulting "
                        "in a deadlock. The problem elegantly demonstrates how circular wait conditions arise in real "
                        "systems.\n\n"
                        "The simplest deadlock-free solution is resource ordering: number all forks and require that "
                        "philosophers always pick up the lower-numbered fork first. This breaks the circular wait "
                        "condition. Another approach is to limit the number of philosophers allowed to attempt eating "
                        "simultaneously using a semaphore, ensuring that at least one philosopher can always acquire both "
                        "forks. An asymmetric solution has one philosopher pick up forks in the opposite order from the "
                        "others.\n\n"
                        "The Chandy/Misra solution is a more sophisticated distributed algorithm where forks are passed "
                        "between philosophers using request messages. Each fork is either clean or dirty; a philosopher "
                        "holding a dirty fork must yield it upon request. After eating, all held forks become dirty. This "
                        "approach provides both deadlock freedom and a degree of fairness without requiring a central "
                        "coordinator, making it applicable to distributed systems where global ordering is impractical."
                    ),
                    "key_concepts": [
                        (
                            "Resource Ordering",
                            "Assigning a total order to resources and requiring that all threads acquire resources in "
                            "increasing order breaks the circular wait condition. In the dining philosophers problem, "
                            "numbering forks 1 through 5 and always picking up the lower-numbered fork first guarantees "
                            "that at least one philosopher can acquire both forks. This technique generalizes to any system "
                            "with multiple lockable resources."
                        ),
                        (
                            "Chandy/Misra Solution",
                            "The Chandy/Misra algorithm is a distributed, message-passing solution. Initially, forks are "
                            "distributed so that each fork is held by the philosopher with the lower ID (creating an acyclic "
                            "precedence graph). Forks start dirty. A hungry philosopher requests any needed forks; a "
                            "neighbor holding a dirty fork cleans and sends it. After eating, all held forks become dirty. "
                            "This ensures deadlock freedom and starvation freedom."
                        ),
                        (
                            "Starvation",
                            "A solution is starvation-free if every philosopher who wants to eat will eventually get to eat. "
                            "Simple solutions like resource ordering prevent deadlock but do not guarantee fairness — a "
                            "philosopher could be repeatedly preempted. The Chandy/Misra solution addresses starvation by "
                            "ensuring that dirty forks are yielded, giving priority to hungry philosophers."
                        ),
                    ],
                    "best_practices": [
                        "Use resource ordering as the simplest deadlock prevention strategy for problems with multiple shared resources.",
                        "Consider limiting concurrency with a semaphore when resource ordering is complex or impractical.",
                        "Evaluate fairness requirements carefully — preventing deadlock alone does not prevent starvation.",
                        "In distributed settings, prefer message-passing solutions like Chandy/Misra over centralized coordinators.",
                    ],
                    "interview_questions": [
                        "Explain the dining philosophers problem and why naive solutions lead to deadlock.",
                        "How does resource ordering prevent deadlock in the dining philosophers problem?",
                        "Describe the Chandy/Misra solution and explain how it achieves both deadlock and starvation freedom.",
                        "How does the dining philosophers problem relate to real-world resource allocation challenges?",
                    ],
                    "related": [
                        ("Deadlocks", "../concepts/deadlocks.md"),
                        ("Semaphores", "../concepts/semaphores.md"),
                        ("Readers-Writers", "../problems/reader_writer.md"),
                    ],
                },
                {
                    "filename": "reader_writer.md",
                    "title": "Readers-Writers",
                    "overview": (
                        "The readers-writers problem addresses concurrent access to a shared resource where reads can "
                        "happen in parallel but writes require exclusive access. This is a pervasive pattern in computing: "
                        "database systems, file systems, caches, and in-memory data structures all face this challenge. "
                        "The goal is to maximize concurrency by allowing multiple simultaneous readers while ensuring "
                        "that writers have exclusive access to maintain data consistency.\n\n"
                        "The first readers-writers problem (readers-preference) gives priority to readers: as long as any "
                        "reader holds the lock, additional readers can enter without waiting, but writers must wait until "
                        "all readers have finished. This can lead to writer starvation under heavy read traffic. The "
                        "second readers-writers problem (writers-preference) gives priority to writers: once a writer is "
                        "waiting, no new readers are admitted. This prevents writer starvation but can starve readers.\n\n"
                        "A fair solution ensures that neither readers nor writers can be starved by using a FIFO ordering "
                        "of requests. Read-write locks (shared-exclusive locks) in standard libraries implement this "
                        "pattern with configurable fairness policies. Modern concurrent data structures often use more "
                        "sophisticated techniques like RCU (Read-Copy-Update), used extensively in the Linux kernel, "
                        "which allows readers to proceed with zero overhead while writers create modified copies."
                    ),
                    "key_concepts": [
                        (
                            "Read-Write Locks",
                            "A read-write lock allows multiple threads to hold it in shared (read) mode simultaneously, "
                            "but only one thread can hold it in exclusive (write) mode. Acquiring a write lock blocks "
                            "until all readers release, and acquiring a read lock blocks if a writer holds or is waiting "
                            "for the lock (depending on the fairness policy). Java's ReentrantReadWriteLock and Python's "
                            "threading provide implementations."
                        ),
                        (
                            "Starvation Prevention",
                            "Readers-preference solutions can starve writers if readers continuously arrive, and "
                            "writers-preference solutions can starve readers. Fair solutions process requests in arrival "
                            "order, often using a queue. Some implementations use a write-biased policy by default, as "
                            "writes are typically less frequent but more critical for correctness."
                        ),
                        (
                            "Fairness Policies",
                            "Fairness determines how readers and writers are scheduled when both are waiting. A fair lock "
                            "services requests in FIFO order regardless of type. An unfair lock may favor one type for "
                            "throughput. The choice depends on workload characteristics: read-heavy workloads benefit from "
                            "reader-preference, while write-heavy or latency-sensitive workloads need writer-preference or "
                            "fair policies."
                        ),
                        (
                            "Read-Copy-Update (RCU)",
                            "RCU is an advanced synchronization mechanism that allows readers to access data without any "
                            "locking overhead. Writers create a modified copy of the data structure, atomically swap the "
                            "pointer, and defer reclamation of the old version until all pre-existing readers have finished. "
                            "RCU is heavily used in the Linux kernel for routing tables, module lists, and other "
                            "read-dominated data structures."
                        ),
                    ],
                    "best_practices": [
                        "Use standard library read-write locks rather than implementing reader-writer synchronization from scratch.",
                        "Choose the fairness policy based on your workload: reader-preference for read-heavy, fair or writer-preference when write latency matters.",
                        "Consider RCU or copy-on-write strategies for extremely read-heavy workloads where reader performance is critical.",
                        "Profile lock contention to determine whether a read-write lock actually improves performance over a simple mutex.",
                    ],
                    "interview_questions": [
                        "Explain the difference between the first and second readers-writers problems.",
                        "How can you implement a fair readers-writers solution that prevents starvation of both readers and writers?",
                        "What is RCU, and how does it achieve zero-overhead reads?",
                        "When might a simple mutex outperform a read-write lock?",
                    ],
                    "related": [
                        ("Locks & Mutexes", "../concepts/locks_and_mutexes.md"),
                        ("Semaphores", "../concepts/semaphores.md"),
                        ("Producer-Consumer", "../problems/producer_consumer.md"),
                    ],
                },
            ],
        },
    },
}
