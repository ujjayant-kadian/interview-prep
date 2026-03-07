# Processes & Threads

## Overview

A process is an instance of a program in execution, encapsulating its own address space, file descriptors, and execution state within a Process Control Block (PCB). The PCB stores the program counter, CPU registers, memory management info, scheduling priority, and I/O status, enabling the OS to suspend and resume processes transparently. Threads exist within a process and share its address space and resources, making inter-thread communication cheaper but introducing synchronization challenges such as race conditions and deadlocks.

Thread models vary across operating systems. The many-to-one model maps multiple user-level threads to a single kernel thread, offering lightweight creation but blocking the entire process on any blocking call. The one-to-one model (used by Linux and Windows) gives each user thread its own kernel thread, enabling true parallelism at the cost of higher overhead. The many-to-many model multiplexes user threads onto a smaller pool of kernel threads, balancing concurrency with resource efficiency.

Context switching is the mechanism by which the CPU transitions from executing one process or thread to another. It involves saving the current execution state to the PCB, loading the state of the next scheduled entity, and flushing or updating TLB entries when switching between processes. Thread context switches within the same process are cheaper because the address space and TLB entries remain valid. IPC mechanisms—pipes, shared memory, message queues, and sockets—allow processes to exchange data despite having isolated address spaces, each offering different trade-offs in latency, throughput, and programming complexity.

## Key Concepts

### Process Control Block (PCB)

The PCB is a kernel data structure that stores all information needed to manage a process: process ID, state (new, ready, running, waiting, terminated), program counter, CPU register contents, memory management information (page tables, segment tables), scheduling metadata (priority, time slice remaining), and lists of open files and I/O devices. When a context switch occurs, the kernel saves the running process's state into its PCB and loads the next process's state from its PCB, making the switch transparent to the process itself.

### Thread Models

User-level threads are managed entirely in user space by a threading library, making creation and switching fast but invisible to the OS scheduler—meaning one blocking syscall blocks all threads. Kernel-level threads are managed by the OS, enabling true parallelism on multicore systems but incurring higher creation and context-switch overhead. Hybrid models like the many-to-many model attempt to combine both advantages by multiplexing user threads onto a smaller set of kernel threads, though they add scheduling complexity.

### Context Switching

A context switch saves the CPU state (registers, program counter, stack pointer) of the outgoing process/thread and restores the state of the incoming one. For process switches, the OS must also switch memory mappings (page table base register) and flush or tag TLB entries, which is expensive—typically 1-10 microseconds on modern hardware. Thread switches within the same process skip the memory mapping change, reducing cost significantly. Excessive context switching leads to thrashing of CPU caches and TLB, degrading overall throughput.

### Inter-Process Communication (IPC)

Pipes provide unidirectional byte streams between related processes and are simple but limited to parent-child relationships (named pipes/FIFOs remove this restriction). Shared memory maps a region of physical memory into multiple process address spaces, offering the fastest IPC but requiring explicit synchronization via semaphores or mutexes. Message queues provide structured, asynchronous message passing with priority support. Sockets enable IPC across machine boundaries using network protocols and are the most flexible but highest-overhead mechanism.

## Best Practices

- Prefer threads over processes when tasks share significant state, but use proper synchronization primitives to avoid race conditions and deadlocks.
- Minimize context switching overhead by tuning thread pool sizes to match available CPU cores and avoiding excessive thread creation.
- Choose the IPC mechanism that matches your latency and throughput requirements—shared memory for high-throughput same-machine communication, sockets for networked or loosely coupled services.
- Use thread-local storage to avoid contention on shared data structures where possible, reducing lock overhead.

## Common Interview Questions

- [ ] What is the difference between a process and a thread, and when would you choose one over the other?
- [ ] Describe what happens during a context switch at the hardware and OS level.
- [ ] Compare shared memory and message passing as IPC mechanisms—what are the trade-offs?
- [ ] How does the many-to-many threading model work, and what advantages does it offer over one-to-one?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CPU Scheduling](../os/cpu_scheduling.md)
- [Memory Management](../os/memory_management.md)
- [Virtual Memory](../os/virtual_memory.md)
