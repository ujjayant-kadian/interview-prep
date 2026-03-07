# CPU Scheduling

## Overview

CPU scheduling determines which process or thread gets to use the CPU and for how long, directly impacting system throughput, response time, and fairness. The scheduler selects from the ready queue according to a scheduling algorithm, and the dispatcher performs the actual context switch, updates the program counter, and transitions the CPU to user mode. Scheduling decisions occur when a process finishes, blocks on I/O, yields voluntarily, or is preempted by a higher-priority process or timer interrupt.

Non-preemptive (cooperative) scheduling lets a running process keep the CPU until it voluntarily relinquishes control, simplifying implementation but risking starvation of other processes if one misbehaves. Preemptive scheduling uses timer interrupts to forcibly reclaim the CPU after a time quantum, ensuring fairness and responsiveness at the cost of more frequent context switches and the need for careful synchronization of shared kernel data structures.

Real-world operating systems combine multiple algorithms. Linux's Completely Fair Scheduler (CFS) uses a red-black tree ordered by virtual runtime to approximate ideal fair scheduling. Windows uses a multilevel feedback queue with priority boosting for interactive processes. Understanding these algorithms is essential for diagnosing performance issues, tuning real-time systems, and answering systems design questions about resource allocation.

## Key Concepts

### First-Come First-Served (FCFS) and Shortest Job First (SJF)

FCFS schedules processes in arrival order—simple and fair in a FIFO sense, but it suffers from the convoy effect where short processes wait behind long-running ones, inflating average waiting time. SJF selects the process with the shortest expected CPU burst, minimizing average waiting time optimally, but it requires knowing burst times in advance (typically estimated via exponential averaging) and can starve long processes indefinitely if short ones keep arriving.

### Round Robin Scheduling

Round Robin assigns each process a fixed time quantum (typically 10-100 ms) and cycles through the ready queue. When a process's quantum expires, it is preempted and placed at the back of the queue. This ensures bounded waiting time proportional to the number of processes. Choosing the quantum is critical: too small increases context-switch overhead; too large degrades to FCFS behavior. A common guideline is that 80% of CPU bursts should complete within one quantum.

### Priority Scheduling

Each process is assigned a priority, and the highest-priority process runs first. Priority can be static (assigned at creation) or dynamic (adjusted based on behavior). The main danger is indefinite starvation of low-priority processes, which is solved by aging—gradually increasing the priority of waiting processes over time. Priority inversion, where a high-priority process waits for a lock held by a low-priority process, is addressed by priority inheritance or priority ceiling protocols.

### Multilevel Feedback Queue (MLFQ)

MLFQ uses multiple queues with different priority levels and scheduling algorithms. New processes enter the highest-priority queue and are demoted to lower queues if they use their full time quantum (indicating CPU-bound behavior). I/O-bound processes that block quickly remain at higher priorities, ensuring good interactive response. Periodic priority boosting prevents starvation by moving all processes back to the top queue. This adaptive approach is the basis for schedulers in Windows, macOS, and older Linux kernels.

## Best Practices

- Use preemptive scheduling in interactive systems to ensure responsiveness, and reserve non-preemptive scheduling for batch processing or real-time systems with predictable workloads.
- Tune the time quantum based on workload characteristics—shorter quanta for interactive workloads, longer for compute-bound tasks.
- Implement aging mechanisms in any priority-based system to prevent starvation of lower-priority processes.
- Profile CPU burst distributions before selecting or tuning a scheduling algorithm in performance-critical systems.
- Understand the scheduling algorithm used by your target OS when diagnosing latency or fairness issues in production.

## Common Interview Questions

- [ ] Compare FCFS, SJF, and Round Robin scheduling—what are the strengths and weaknesses of each?
- [ ] What is the convoy effect, and which scheduling algorithm is most susceptible to it?
- [ ] Explain how a multilevel feedback queue scheduler works and how it balances interactive and batch workloads.
- [ ] What is priority inversion, and how is it solved?
- [ ] How does Linux's CFS scheduler differ from traditional MLFQ-based schedulers?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Processes & Threads](../os/processes_and_threads.md)
- [Virtual Memory](../os/virtual_memory.md)
