# Virtual Memory

## Overview

Virtual memory extends physical memory by using disk storage as a backing store, allowing the system to run programs whose total memory requirements exceed available RAM. Each process has its own virtual address space, and the OS loads pages into physical memory on demand, swapping them to disk when physical frames are needed. This mechanism underpins memory isolation, memory-mapped files, shared libraries, and copy-on-write fork semantics.

Page tables map virtual pages to physical frames, with each entry containing the frame number, valid/invalid bit, dirty bit, reference bit, and protection bits. When a process accesses a virtual page not currently in memory, a page fault occurs: the CPU traps to the OS, which locates the page on disk, selects a victim frame using a replacement algorithm, writes the victim to disk if dirty, loads the requested page, updates the page table, and restarts the faulting instruction. This entire sequence takes milliseconds due to disk latency, making page fault minimization critical for performance.

Demand paging loads pages only when accessed, reducing startup time and memory usage but incurring page faults during initial execution. Thrashing occurs when the working set of actively used pages exceeds available physical memory, causing the system to spend more time swapping than executing useful work. The working set model tracks the set of pages referenced within a recent time window, and the OS can use this information to allocate sufficient frames per process or suspend processes to break the thrashing cycle. Copy-on-write optimizes fork by sharing pages between parent and child until one writes, triggering a copy of only the modified page.

## Key Concepts

### Page Tables and Translation

Page tables are hierarchical data structures (commonly 4-level on x86-64) that map virtual page numbers to physical frame numbers. Each level indexes into a table using a portion of the virtual address, with the final level pointing to the physical frame. Page table entries contain metadata: the present/valid bit indicates if the page is in memory, the dirty bit tracks modifications requiring write-back, the reference/accessed bit aids replacement algorithms, and permission bits enforce read/write/execute protections. The page table base register (CR3 on x86) stores the root of the current process's page table hierarchy.

### Page Faults and Demand Paging

A page fault is a trap triggered when the CPU accesses a virtual address whose page table entry is marked invalid (not in physical memory). The OS page fault handler determines whether the access is legal (valid virtual address with correct permissions) or a segmentation fault. For valid accesses, the handler finds a free frame (or evicts one), reads the page from disk, updates the page table, and returns to the instruction that faulted. Demand paging defers all page loading to fault time, meaning a process starts with zero resident pages and builds its working set incrementally.

### Thrashing and the Working Set Model

Thrashing occurs when processes collectively demand more physical memory than is available, causing a cascade of page faults that saturate the disk I/O subsystem. CPU utilization drops because processes spend most of their time waiting for pages to be loaded. The working set model defines a process's working set as the set of pages referenced in the most recent delta time units. If the sum of all processes' working sets exceeds available memory, the OS should suspend processes to prevent thrashing. The page fault frequency (PFF) algorithm adjusts frame allocation per process based on its observed fault rate—allocating more frames when faults are frequent and reclaiming frames when they are rare.

### Copy-on-Write (COW)

Copy-on-write is an optimization for process creation (fork) that avoids duplicating the parent's entire address space. Instead, both parent and child share the same physical pages, which are marked read-only. When either process writes to a shared page, a protection fault occurs, and the OS copies the page to a new frame before allowing the write. This dramatically reduces fork overhead, especially when the child immediately calls exec to load a new program (the common case in Unix shells). COW is also used in memory-mapped files and virtual machine memory management.

## Best Practices

- Monitor page fault rates and swap usage to detect memory pressure early—high major fault rates indicate the working set exceeds available RAM.
- Size application memory and container limits based on working set analysis rather than total virtual memory allocation.
- Use mlock or huge pages for latency-sensitive applications that cannot tolerate page fault jitter.
- Leverage copy-on-write semantics in application design (e.g., immutable data structures) to reduce memory copying overhead.

## Common Interview Questions

- [ ] Walk through what happens when a page fault occurs, from the CPU trap to resuming the instruction.
- [ ] What is thrashing, and how can the OS detect and mitigate it?
- [ ] Explain copy-on-write and why it makes fork efficient.
- [ ] How does the working set model help the OS decide how many frames to allocate to each process?
- [ ] What is demand paging, and what are its advantages over pre-paging?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Memory Management](../os/memory_management.md)
- [Processes & Threads](../os/processes_and_threads.md)
- [File Systems](../os/file_systems.md)
