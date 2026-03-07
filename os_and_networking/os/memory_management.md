# Memory Management

## Overview

Memory management is a core OS responsibility that controls how physical memory is allocated, tracked, and reclaimed. Modern systems use virtual memory to give each process the illusion of a large, contiguous address space while the OS maps virtual addresses to physical frames via page tables. This abstraction enables isolation between processes, allows memory overcommitment, and simplifies programming by decoupling logical addresses from physical layout.

Paging divides virtual memory into fixed-size pages (typically 4 KB) and physical memory into frames of the same size. The OS maintains a page table per process that maps virtual page numbers to physical frame numbers. Segmentation, by contrast, divides memory into variable-sized segments based on logical divisions (code, data, stack), offering more natural protection boundaries but suffering from external fragmentation. Most modern architectures use paging with segmentation features layered on top.

When physical memory is exhausted, the OS must choose pages to evict using page replacement algorithms. LRU (Least Recently Used) evicts the page that has not been accessed for the longest time, offering good performance but expensive exact implementation. FIFO evicts the oldest page, which is simple but can suffer from Belady's anomaly. The clock algorithm approximates LRU efficiently using a circular buffer and reference bits. The Translation Lookaside Buffer (TLB) caches recent page table entries, and memory-mapped files allow file I/O through direct memory access, avoiding explicit read/write syscalls.

## Key Concepts

### Virtual Memory and Address Translation

Each process operates in its own virtual address space, with the Memory Management Unit (MMU) translating virtual addresses to physical addresses at runtime using page tables. Multi-level page tables (2-level, 4-level as in x86-64) reduce the memory overhead of storing mappings for sparse address spaces. The translation splits the virtual address into indices for each page table level plus an offset within the physical frame, enabling the CPU to locate the exact byte in physical memory.

### Paging and Segmentation

Paging eliminates external fragmentation by using fixed-size allocation units but can waste memory through internal fragmentation (unused space within the last page). Segmentation matches program structure more naturally—separate segments for code, heap, and stack—and supports fine-grained protection (execute-only for code, read-write for data). Modern x86-64 effectively uses flat segmentation with paging, while ARM architectures rely on paging with memory domains for protection.

### Page Replacement Algorithms

LRU is optimal among online algorithms for many workloads but requires tracking access recency, which is costly without hardware support. FIFO maintains a simple queue but can paradoxically increase page faults when given more frames (Belady's anomaly). The clock (second-chance) algorithm uses a circular list with reference bits: on eviction, it scans for a page with its reference bit cleared, clearing bits as it goes. Enhanced variants consider both reference and dirty bits to minimize I/O from writing dirty pages back to disk.

### TLB and Memory-Mapped Files

The TLB is a small, fully associative hardware cache that stores recent virtual-to-physical mappings. A TLB hit avoids the multi-level page table walk entirely, making address translation nearly free. TLB misses are expensive—requiring a page table walk that may itself miss in the data cache. Memory-mapped files (via mmap) map file contents directly into a process's address space, leveraging the page fault mechanism to load data on demand and the page cache for transparent caching, which is particularly effective for random-access patterns on large files.

## Best Practices

- Understand the memory hierarchy (registers, L1/L2/L3 cache, RAM, disk) and design data access patterns to maximize cache locality.
- Use huge pages (2 MB or 1 GB) for workloads with large memory footprints to reduce TLB misses and page table overhead.
- Prefer memory-mapped files for random-access patterns on large datasets, but use buffered I/O for sequential workloads where the kernel's read-ahead is more effective.
- Monitor page fault rates and resident set sizes to detect memory pressure before thrashing degrades application performance.

## Common Interview Questions

- [ ] Explain how a virtual address is translated to a physical address using multi-level page tables.
- [ ] What is a TLB, and what happens on a TLB miss?
- [ ] Compare LRU, FIFO, and clock page replacement algorithms—what are the trade-offs?
- [ ] What is the difference between internal and external fragmentation, and how does paging address external fragmentation?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Virtual Memory](../os/virtual_memory.md)
- [Processes & Threads](../os/processes_and_threads.md)
- [File Systems](../os/file_systems.md)
