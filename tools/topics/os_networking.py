SECTION = {
    "base_dir": "os_and_networking",
    "title": "OS & Networking",
    "description": "Operating system internals and computer networking fundamentals.",
    "categories": {
        "os": {
            "title": "Operating Systems",
            "topics": [
                {
                    "filename": "processes_and_threads.md",
                    "title": "Processes & Threads",
                    "overview": (
                        "A process is an instance of a program in execution, encapsulating its own address space, "
                        "file descriptors, and execution state within a Process Control Block (PCB). The PCB stores "
                        "the program counter, CPU registers, memory management info, scheduling priority, and I/O "
                        "status, enabling the OS to suspend and resume processes transparently. Threads exist within "
                        "a process and share its address space and resources, making inter-thread communication "
                        "cheaper but introducing synchronization challenges such as race conditions and deadlocks.\n\n"
                        "Thread models vary across operating systems. The many-to-one model maps multiple user-level "
                        "threads to a single kernel thread, offering lightweight creation but blocking the entire "
                        "process on any blocking call. The one-to-one model (used by Linux and Windows) gives each "
                        "user thread its own kernel thread, enabling true parallelism at the cost of higher overhead. "
                        "The many-to-many model multiplexes user threads onto a smaller pool of kernel threads, "
                        "balancing concurrency with resource efficiency.\n\n"
                        "Context switching is the mechanism by which the CPU transitions from executing one process "
                        "or thread to another. It involves saving the current execution state to the PCB, loading "
                        "the state of the next scheduled entity, and flushing or updating TLB entries when switching "
                        "between processes. Thread context switches within the same process are cheaper because the "
                        "address space and TLB entries remain valid. IPC mechanisms—pipes, shared memory, message "
                        "queues, and sockets—allow processes to exchange data despite having isolated address spaces, "
                        "each offering different trade-offs in latency, throughput, and programming complexity."
                    ),
                    "key_concepts": [
                        (
                            "Process Control Block (PCB)",
                            "The PCB is a kernel data structure that stores all information needed to manage a "
                            "process: process ID, state (new, ready, running, waiting, terminated), program counter, "
                            "CPU register contents, memory management information (page tables, segment tables), "
                            "scheduling metadata (priority, time slice remaining), and lists of open files and I/O "
                            "devices. When a context switch occurs, the kernel saves the running process's state "
                            "into its PCB and loads the next process's state from its PCB, making the switch "
                            "transparent to the process itself.",
                        ),
                        (
                            "Thread Models",
                            "User-level threads are managed entirely in user space by a threading library, making "
                            "creation and switching fast but invisible to the OS scheduler—meaning one blocking "
                            "syscall blocks all threads. Kernel-level threads are managed by the OS, enabling true "
                            "parallelism on multicore systems but incurring higher creation and context-switch "
                            "overhead. Hybrid models like the many-to-many model attempt to combine both advantages "
                            "by multiplexing user threads onto a smaller set of kernel threads, though they add "
                            "scheduling complexity.",
                        ),
                        (
                            "Context Switching",
                            "A context switch saves the CPU state (registers, program counter, stack pointer) of "
                            "the outgoing process/thread and restores the state of the incoming one. For process "
                            "switches, the OS must also switch memory mappings (page table base register) and flush "
                            "or tag TLB entries, which is expensive—typically 1-10 microseconds on modern hardware. "
                            "Thread switches within the same process skip the memory mapping change, reducing cost "
                            "significantly. Excessive context switching leads to thrashing of CPU caches and TLB, "
                            "degrading overall throughput.",
                        ),
                        (
                            "Inter-Process Communication (IPC)",
                            "Pipes provide unidirectional byte streams between related processes and are simple but "
                            "limited to parent-child relationships (named pipes/FIFOs remove this restriction). "
                            "Shared memory maps a region of physical memory into multiple process address spaces, "
                            "offering the fastest IPC but requiring explicit synchronization via semaphores or "
                            "mutexes. Message queues provide structured, asynchronous message passing with priority "
                            "support. Sockets enable IPC across machine boundaries using network protocols and are "
                            "the most flexible but highest-overhead mechanism.",
                        ),
                    ],
                    "best_practices": [
                        "Prefer threads over processes when tasks share significant state, but use proper synchronization primitives to avoid race conditions and deadlocks.",
                        "Minimize context switching overhead by tuning thread pool sizes to match available CPU cores and avoiding excessive thread creation.",
                        "Choose the IPC mechanism that matches your latency and throughput requirements—shared memory for high-throughput same-machine communication, sockets for networked or loosely coupled services.",
                        "Use thread-local storage to avoid contention on shared data structures where possible, reducing lock overhead.",
                    ],
                    "interview_questions": [
                        "What is the difference between a process and a thread, and when would you choose one over the other?",
                        "Describe what happens during a context switch at the hardware and OS level.",
                        "Compare shared memory and message passing as IPC mechanisms—what are the trade-offs?",
                        "How does the many-to-many threading model work, and what advantages does it offer over one-to-one?",
                    ],
                    "related": [
                        ("CPU Scheduling", "../os/cpu_scheduling.md"),
                        ("Memory Management", "../os/memory_management.md"),
                        ("Virtual Memory", "../os/virtual_memory.md"),
                    ],
                },
                {
                    "filename": "memory_management.md",
                    "title": "Memory Management",
                    "overview": (
                        "Memory management is a core OS responsibility that controls how physical memory is "
                        "allocated, tracked, and reclaimed. Modern systems use virtual memory to give each process "
                        "the illusion of a large, contiguous address space while the OS maps virtual addresses to "
                        "physical frames via page tables. This abstraction enables isolation between processes, "
                        "allows memory overcommitment, and simplifies programming by decoupling logical addresses "
                        "from physical layout.\n\n"
                        "Paging divides virtual memory into fixed-size pages (typically 4 KB) and physical memory "
                        "into frames of the same size. The OS maintains a page table per process that maps virtual "
                        "page numbers to physical frame numbers. Segmentation, by contrast, divides memory into "
                        "variable-sized segments based on logical divisions (code, data, stack), offering more "
                        "natural protection boundaries but suffering from external fragmentation. Most modern "
                        "architectures use paging with segmentation features layered on top.\n\n"
                        "When physical memory is exhausted, the OS must choose pages to evict using page replacement "
                        "algorithms. LRU (Least Recently Used) evicts the page that has not been accessed for the "
                        "longest time, offering good performance but expensive exact implementation. FIFO evicts "
                        "the oldest page, which is simple but can suffer from Belady's anomaly. The clock algorithm "
                        "approximates LRU efficiently using a circular buffer and reference bits. The Translation "
                        "Lookaside Buffer (TLB) caches recent page table entries, and memory-mapped files allow "
                        "file I/O through direct memory access, avoiding explicit read/write syscalls."
                    ),
                    "key_concepts": [
                        (
                            "Virtual Memory and Address Translation",
                            "Each process operates in its own virtual address space, with the Memory Management "
                            "Unit (MMU) translating virtual addresses to physical addresses at runtime using page "
                            "tables. Multi-level page tables (2-level, 4-level as in x86-64) reduce the memory "
                            "overhead of storing mappings for sparse address spaces. The translation splits the "
                            "virtual address into indices for each page table level plus an offset within the "
                            "physical frame, enabling the CPU to locate the exact byte in physical memory.",
                        ),
                        (
                            "Paging and Segmentation",
                            "Paging eliminates external fragmentation by using fixed-size allocation units but can "
                            "waste memory through internal fragmentation (unused space within the last page). "
                            "Segmentation matches program structure more naturally—separate segments for code, heap, "
                            "and stack—and supports fine-grained protection (execute-only for code, read-write for "
                            "data). Modern x86-64 effectively uses flat segmentation with paging, while ARM "
                            "architectures rely on paging with memory domains for protection.",
                        ),
                        (
                            "Page Replacement Algorithms",
                            "LRU is optimal among online algorithms for many workloads but requires tracking access "
                            "recency, which is costly without hardware support. FIFO maintains a simple queue but "
                            "can paradoxically increase page faults when given more frames (Belady's anomaly). The "
                            "clock (second-chance) algorithm uses a circular list with reference bits: on eviction, "
                            "it scans for a page with its reference bit cleared, clearing bits as it goes. Enhanced "
                            "variants consider both reference and dirty bits to minimize I/O from writing dirty "
                            "pages back to disk.",
                        ),
                        (
                            "TLB and Memory-Mapped Files",
                            "The TLB is a small, fully associative hardware cache that stores recent virtual-to-"
                            "physical mappings. A TLB hit avoids the multi-level page table walk entirely, making "
                            "address translation nearly free. TLB misses are expensive—requiring a page table walk "
                            "that may itself miss in the data cache. Memory-mapped files (via mmap) map file "
                            "contents directly into a process's address space, leveraging the page fault mechanism "
                            "to load data on demand and the page cache for transparent caching, which is "
                            "particularly effective for random-access patterns on large files.",
                        ),
                    ],
                    "best_practices": [
                        "Understand the memory hierarchy (registers, L1/L2/L3 cache, RAM, disk) and design data access patterns to maximize cache locality.",
                        "Use huge pages (2 MB or 1 GB) for workloads with large memory footprints to reduce TLB misses and page table overhead.",
                        "Prefer memory-mapped files for random-access patterns on large datasets, but use buffered I/O for sequential workloads where the kernel's read-ahead is more effective.",
                        "Monitor page fault rates and resident set sizes to detect memory pressure before thrashing degrades application performance.",
                    ],
                    "interview_questions": [
                        "Explain how a virtual address is translated to a physical address using multi-level page tables.",
                        "What is a TLB, and what happens on a TLB miss?",
                        "Compare LRU, FIFO, and clock page replacement algorithms—what are the trade-offs?",
                        "What is the difference between internal and external fragmentation, and how does paging address external fragmentation?",
                    ],
                    "related": [
                        ("Virtual Memory", "../os/virtual_memory.md"),
                        ("Processes & Threads", "../os/processes_and_threads.md"),
                        ("File Systems", "../os/file_systems.md"),
                    ],
                },
                {
                    "filename": "cpu_scheduling.md",
                    "title": "CPU Scheduling",
                    "overview": (
                        "CPU scheduling determines which process or thread gets to use the CPU and for how long, "
                        "directly impacting system throughput, response time, and fairness. The scheduler selects "
                        "from the ready queue according to a scheduling algorithm, and the dispatcher performs the "
                        "actual context switch, updates the program counter, and transitions the CPU to user mode. "
                        "Scheduling decisions occur when a process finishes, blocks on I/O, yields voluntarily, or "
                        "is preempted by a higher-priority process or timer interrupt.\n\n"
                        "Non-preemptive (cooperative) scheduling lets a running process keep the CPU until it "
                        "voluntarily relinquishes control, simplifying implementation but risking starvation of "
                        "other processes if one misbehaves. Preemptive scheduling uses timer interrupts to forcibly "
                        "reclaim the CPU after a time quantum, ensuring fairness and responsiveness at the cost of "
                        "more frequent context switches and the need for careful synchronization of shared kernel "
                        "data structures.\n\n"
                        "Real-world operating systems combine multiple algorithms. Linux's Completely Fair Scheduler "
                        "(CFS) uses a red-black tree ordered by virtual runtime to approximate ideal fair "
                        "scheduling. Windows uses a multilevel feedback queue with priority boosting for interactive "
                        "processes. Understanding these algorithms is essential for diagnosing performance issues, "
                        "tuning real-time systems, and answering systems design questions about resource allocation."
                    ),
                    "key_concepts": [
                        (
                            "First-Come First-Served (FCFS) and Shortest Job First (SJF)",
                            "FCFS schedules processes in arrival order—simple and fair in a FIFO sense, but it "
                            "suffers from the convoy effect where short processes wait behind long-running ones, "
                            "inflating average waiting time. SJF selects the process with the shortest expected CPU "
                            "burst, minimizing average waiting time optimally, but it requires knowing burst times "
                            "in advance (typically estimated via exponential averaging) and can starve long "
                            "processes indefinitely if short ones keep arriving.",
                        ),
                        (
                            "Round Robin Scheduling",
                            "Round Robin assigns each process a fixed time quantum (typically 10-100 ms) and cycles "
                            "through the ready queue. When a process's quantum expires, it is preempted and placed "
                            "at the back of the queue. This ensures bounded waiting time proportional to the number "
                            "of processes. Choosing the quantum is critical: too small increases context-switch "
                            "overhead; too large degrades to FCFS behavior. A common guideline is that 80% of CPU "
                            "bursts should complete within one quantum.",
                        ),
                        (
                            "Priority Scheduling",
                            "Each process is assigned a priority, and the highest-priority process runs first. "
                            "Priority can be static (assigned at creation) or dynamic (adjusted based on behavior). "
                            "The main danger is indefinite starvation of low-priority processes, which is solved by "
                            "aging—gradually increasing the priority of waiting processes over time. Priority "
                            "inversion, where a high-priority process waits for a lock held by a low-priority "
                            "process, is addressed by priority inheritance or priority ceiling protocols.",
                        ),
                        (
                            "Multilevel Feedback Queue (MLFQ)",
                            "MLFQ uses multiple queues with different priority levels and scheduling algorithms. "
                            "New processes enter the highest-priority queue and are demoted to lower queues if they "
                            "use their full time quantum (indicating CPU-bound behavior). I/O-bound processes that "
                            "block quickly remain at higher priorities, ensuring good interactive response. "
                            "Periodic priority boosting prevents starvation by moving all processes back to the top "
                            "queue. This adaptive approach is the basis for schedulers in Windows, macOS, and "
                            "older Linux kernels.",
                        ),
                    ],
                    "best_practices": [
                        "Use preemptive scheduling in interactive systems to ensure responsiveness, and reserve non-preemptive scheduling for batch processing or real-time systems with predictable workloads.",
                        "Tune the time quantum based on workload characteristics—shorter quanta for interactive workloads, longer for compute-bound tasks.",
                        "Implement aging mechanisms in any priority-based system to prevent starvation of lower-priority processes.",
                        "Profile CPU burst distributions before selecting or tuning a scheduling algorithm in performance-critical systems.",
                        "Understand the scheduling algorithm used by your target OS when diagnosing latency or fairness issues in production.",
                    ],
                    "interview_questions": [
                        "Compare FCFS, SJF, and Round Robin scheduling—what are the strengths and weaknesses of each?",
                        "What is the convoy effect, and which scheduling algorithm is most susceptible to it?",
                        "Explain how a multilevel feedback queue scheduler works and how it balances interactive and batch workloads.",
                        "What is priority inversion, and how is it solved?",
                        "How does Linux's CFS scheduler differ from traditional MLFQ-based schedulers?",
                    ],
                    "related": [
                        ("Processes & Threads", "../os/processes_and_threads.md"),
                        ("Virtual Memory", "../os/virtual_memory.md"),
                    ],
                },
                {
                    "filename": "virtual_memory.md",
                    "title": "Virtual Memory",
                    "overview": (
                        "Virtual memory extends physical memory by using disk storage as a backing store, allowing "
                        "the system to run programs whose total memory requirements exceed available RAM. Each "
                        "process has its own virtual address space, and the OS loads pages into physical memory on "
                        "demand, swapping them to disk when physical frames are needed. This mechanism underpins "
                        "memory isolation, memory-mapped files, shared libraries, and copy-on-write fork semantics.\n\n"
                        "Page tables map virtual pages to physical frames, with each entry containing the frame "
                        "number, valid/invalid bit, dirty bit, reference bit, and protection bits. When a process "
                        "accesses a virtual page not currently in memory, a page fault occurs: the CPU traps to the "
                        "OS, which locates the page on disk, selects a victim frame using a replacement algorithm, "
                        "writes the victim to disk if dirty, loads the requested page, updates the page table, and "
                        "restarts the faulting instruction. This entire sequence takes milliseconds due to disk "
                        "latency, making page fault minimization critical for performance.\n\n"
                        "Demand paging loads pages only when accessed, reducing startup time and memory usage but "
                        "incurring page faults during initial execution. Thrashing occurs when the working set of "
                        "actively used pages exceeds available physical memory, causing the system to spend more "
                        "time swapping than executing useful work. The working set model tracks the set of pages "
                        "referenced within a recent time window, and the OS can use this information to allocate "
                        "sufficient frames per process or suspend processes to break the thrashing cycle. Copy-on-"
                        "write optimizes fork by sharing pages between parent and child until one writes, "
                        "triggering a copy of only the modified page."
                    ),
                    "key_concepts": [
                        (
                            "Page Tables and Translation",
                            "Page tables are hierarchical data structures (commonly 4-level on x86-64) that map "
                            "virtual page numbers to physical frame numbers. Each level indexes into a table using "
                            "a portion of the virtual address, with the final level pointing to the physical frame. "
                            "Page table entries contain metadata: the present/valid bit indicates if the page is in "
                            "memory, the dirty bit tracks modifications requiring write-back, the reference/accessed "
                            "bit aids replacement algorithms, and permission bits enforce read/write/execute "
                            "protections. The page table base register (CR3 on x86) stores the root of the current "
                            "process's page table hierarchy.",
                        ),
                        (
                            "Page Faults and Demand Paging",
                            "A page fault is a trap triggered when the CPU accesses a virtual address whose page "
                            "table entry is marked invalid (not in physical memory). The OS page fault handler "
                            "determines whether the access is legal (valid virtual address with correct permissions) "
                            "or a segmentation fault. For valid accesses, the handler finds a free frame (or evicts "
                            "one), reads the page from disk, updates the page table, and returns to the instruction "
                            "that faulted. Demand paging defers all page loading to fault time, meaning a process "
                            "starts with zero resident pages and builds its working set incrementally.",
                        ),
                        (
                            "Thrashing and the Working Set Model",
                            "Thrashing occurs when processes collectively demand more physical memory than is "
                            "available, causing a cascade of page faults that saturate the disk I/O subsystem. CPU "
                            "utilization drops because processes spend most of their time waiting for pages to be "
                            "loaded. The working set model defines a process's working set as the set of pages "
                            "referenced in the most recent delta time units. If the sum of all processes' working "
                            "sets exceeds available memory, the OS should suspend processes to prevent thrashing. "
                            "The page fault frequency (PFF) algorithm adjusts frame allocation per process based on "
                            "its observed fault rate—allocating more frames when faults are frequent and reclaiming "
                            "frames when they are rare.",
                        ),
                        (
                            "Copy-on-Write (COW)",
                            "Copy-on-write is an optimization for process creation (fork) that avoids duplicating "
                            "the parent's entire address space. Instead, both parent and child share the same "
                            "physical pages, which are marked read-only. When either process writes to a shared "
                            "page, a protection fault occurs, and the OS copies the page to a new frame before "
                            "allowing the write. This dramatically reduces fork overhead, especially when the child "
                            "immediately calls exec to load a new program (the common case in Unix shells). COW is "
                            "also used in memory-mapped files and virtual machine memory management.",
                        ),
                    ],
                    "best_practices": [
                        "Monitor page fault rates and swap usage to detect memory pressure early—high major fault rates indicate the working set exceeds available RAM.",
                        "Size application memory and container limits based on working set analysis rather than total virtual memory allocation.",
                        "Use mlock or huge pages for latency-sensitive applications that cannot tolerate page fault jitter.",
                        "Leverage copy-on-write semantics in application design (e.g., immutable data structures) to reduce memory copying overhead.",
                    ],
                    "interview_questions": [
                        "Walk through what happens when a page fault occurs, from the CPU trap to resuming the instruction.",
                        "What is thrashing, and how can the OS detect and mitigate it?",
                        "Explain copy-on-write and why it makes fork efficient.",
                        "How does the working set model help the OS decide how many frames to allocate to each process?",
                        "What is demand paging, and what are its advantages over pre-paging?",
                    ],
                    "related": [
                        ("Memory Management", "../os/memory_management.md"),
                        ("Processes & Threads", "../os/processes_and_threads.md"),
                        ("File Systems", "../os/file_systems.md"),
                    ],
                },
                {
                    "filename": "file_systems.md",
                    "title": "File Systems",
                    "overview": (
                        "A file system organizes and manages data on storage devices, providing the abstraction of "
                        "named files and directories on top of raw block devices. It handles allocation of disk "
                        "blocks to files, maintains metadata (permissions, timestamps, size), and provides "
                        "operations for creating, reading, writing, and deleting files. The file system is a "
                        "critical interface between applications and persistent storage, and its design profoundly "
                        "affects performance, reliability, and data integrity.\n\n"
                        "Inodes are the fundamental metadata structure in Unix file systems—each inode stores the "
                        "file's attributes and a set of pointers (direct, indirect, double indirect, triple "
                        "indirect) to the data blocks on disk. Directories are simply files that map names to inode "
                        "numbers. This separation of names from metadata enables hard links (multiple names pointing "
                        "to the same inode) and simplifies operations like rename (updating a directory entry "
                        "without moving data).\n\n"
                        "Modern file systems like ext4 and NTFS use journaling to protect against data corruption "
                        "from crashes. A journal records intended changes before applying them to the file system; "
                        "if a crash occurs, the journal is replayed during recovery to complete or roll back "
                        "partial operations. ext4 defaults to metadata journaling for performance, while full data "
                        "journaling offers stronger consistency at higher overhead. File descriptors are integer "
                        "handles that the OS assigns to open files, abstracting the underlying inode and maintaining "
                        "per-process state such as the current file offset. Understanding buffered vs. direct I/O "
                        "is essential for performance tuning: buffered I/O uses the kernel page cache for "
                        "transparent caching, while direct I/O bypasses the cache for applications that manage "
                        "their own caching (e.g., databases)."
                    ),
                    "key_concepts": [
                        (
                            "Inodes and Directory Structure",
                            "An inode contains the file's metadata—owner, permissions, timestamps (created, "
                            "modified, accessed), size, and link count—along with pointers to data blocks. Direct "
                            "pointers address the first ~48 KB of data (12 pointers × 4 KB blocks), while indirect, "
                            "double indirect, and triple indirect pointers reference blocks of pointers, enabling "
                            "files up to several terabytes. Directories map filename strings to inode numbers using "
                            "linear lists, hash tables, or B-trees (ext4 uses HTree, a hash-based B-tree, for "
                            "large directories). Symbolic links store a path string and are resolved at access "
                            "time, unlike hard links which directly reference the inode.",
                        ),
                        (
                            "Journaling and Crash Recovery",
                            "Journaling file systems maintain a write-ahead log (journal) of pending changes. In "
                            "metadata-only journaling (ext4 default), only metadata changes (inode updates, "
                            "directory modifications, block allocations) are journaled; data blocks are written "
                            "directly. Full journaling journals both metadata and data for maximum consistency at "
                            "the cost of writing data twice. On crash recovery, the file system replays committed "
                            "journal transactions and discards incomplete ones, restoring the file system to a "
                            "consistent state in seconds rather than requiring a full fsck scan.",
                        ),
                        (
                            "ext4 and NTFS",
                            "ext4 is the default Linux file system, supporting volumes up to 1 EiB, files up to "
                            "16 TiB, extents-based allocation (contiguous block ranges replacing indirect block "
                            "lists), delayed allocation for better contiguity, and online resizing. NTFS is the "
                            "Windows default, using a Master File Table (MFT) where each file is a row with "
                            "attribute streams (data, filename, security descriptor). NTFS supports transparent "
                            "compression, encryption (EFS), alternate data streams, and change journals for "
                            "efficient backup and indexing.",
                        ),
                        (
                            "File Descriptors and Buffered vs. Direct I/O",
                            "A file descriptor is an integer index into a per-process table of open file entries, "
                            "each pointing to a system-wide open file table entry that tracks the current offset "
                            "and access mode, which in turn points to the inode. Buffered I/O (the default) routes "
                            "reads and writes through the kernel page cache, enabling read-ahead, write-behind, and "
                            "memory-mapped access. Direct I/O (O_DIRECT on Linux) bypasses the page cache, "
                            "requiring aligned buffers and transferring data directly between user space and disk, "
                            "which is essential for databases that implement their own buffer pool to avoid double "
                            "caching.",
                        ),
                    ],
                    "best_practices": [
                        "Choose the appropriate journaling mode based on your consistency requirements—metadata-only for general use, full journaling for critical data where performance is secondary.",
                        "Use direct I/O for database engines and applications that manage their own caching to avoid double-buffering overhead.",
                        "Monitor inode usage alongside disk space—file systems can run out of inodes before running out of blocks when storing many small files.",
                        "Leverage extent-based allocation (ext4 extents) for large files to reduce fragmentation and metadata overhead compared to indirect block lists.",
                    ],
                    "interview_questions": [
                        "Explain the inode structure and how a file's data blocks are located using direct and indirect pointers.",
                        "What is journaling in file systems, and how does it differ from a full fsck recovery?",
                        "Describe the file descriptor table hierarchy (per-process table, system-wide open file table, inode table) and what each level stores.",
                        "When would you use direct I/O instead of buffered I/O, and why?",
                        "Compare ext4 and NTFS—what are the key architectural differences?",
                    ],
                    "related": [
                        ("Memory Management", "../os/memory_management.md"),
                        ("Virtual Memory", "../os/virtual_memory.md"),
                    ],
                },
            ],
        },
        "networking": {
            "title": "Networking",
            "topics": [
                {
                    "filename": "osi_model.md",
                    "title": "OSI Model",
                    "overview": (
                        "The Open Systems Interconnection (OSI) model is a conceptual framework that standardizes "
                        "network communication into seven distinct layers, each responsible for a specific aspect "
                        "of data transmission. From bottom to top: the Physical layer deals with raw bit "
                        "transmission over a medium; the Data Link layer handles frame-level communication and MAC "
                        "addressing; the Network layer manages logical addressing and routing; the Transport layer "
                        "provides end-to-end communication reliability; the Session layer manages connections and "
                        "sessions; the Presentation layer handles data encoding and encryption; and the Application "
                        "layer provides network services to end-user applications.\n\n"
                        "Encapsulation is the process by which each layer adds its own header (and sometimes trailer) "
                        "to the data received from the layer above, creating a Protocol Data Unit (PDU) specific to "
                        "that layer. Application data becomes segments at the Transport layer, packets at the "
                        "Network layer, frames at the Data Link layer, and bits at the Physical layer. At the "
                        "receiving end, each layer strips its header in reverse order (decapsulation), passing the "
                        "payload up to the next layer.\n\n"
                        "While the OSI model is the standard teaching framework, the TCP/IP model used in practice "
                        "consolidates seven layers into four: Network Access (combining Physical and Data Link), "
                        "Internet (Network), Transport, and Application (combining Session, Presentation, and "
                        "Application). Understanding both models and how they map to real protocols is essential "
                        "for troubleshooting network issues, designing distributed systems, and answering "
                        "networking interview questions."
                    ),
                    "key_concepts": [
                        (
                            "The Seven Layers",
                            "Layer 1 (Physical) defines electrical signals, connectors, and bit rates—Ethernet "
                            "cables, fiber optics, and Wi-Fi radio. Layer 2 (Data Link) provides node-to-node "
                            "delivery using MAC addresses, error detection (CRC), and flow control—Ethernet switches "
                            "operate here. Layer 3 (Network) handles logical addressing (IP) and routing between "
                            "networks—routers operate here. Layer 4 (Transport) provides end-to-end communication "
                            "with TCP or UDP. Layer 5 (Session) manages sessions and synchronization. Layer 6 "
                            "(Presentation) handles data format conversion, compression, and encryption. Layer 7 "
                            "(Application) provides the interface to the user—HTTP, SMTP, DNS.",
                        ),
                        (
                            "Encapsulation and PDUs",
                            "As data flows down the stack, each layer wraps the upper layer's PDU with its own "
                            "header. The Transport layer creates segments (TCP) or datagrams (UDP) by adding port "
                            "numbers and sequence information. The Network layer creates packets by adding source "
                            "and destination IP addresses. The Data Link layer creates frames by adding MAC "
                            "addresses and a Frame Check Sequence trailer for error detection. This layered "
                            "encapsulation enables each layer to function independently and allows intermediate "
                            "devices to process only the relevant headers.",
                        ),
                        (
                            "TCP/IP Model Comparison",
                            "The TCP/IP model, developed for ARPANET, predates the OSI model and reflects how "
                            "internet protocols actually work. Its Network Access layer merges Physical and Data "
                            "Link, recognizing that the internet does not specify physical media. Its Internet layer "
                            "corresponds to OSI Network. Its Transport layer matches OSI Transport. Its Application "
                            "layer merges OSI Session, Presentation, and Application—protocols like TLS handle "
                            "presentation concerns within the application layer. The TCP/IP model is more practical "
                            "but less granular for discussing specific protocol responsibilities.",
                        ),
                    ],
                    "best_practices": [
                        "Use the OSI model as a troubleshooting framework—start at Layer 1 (physical connectivity) and work upward to isolate the faulty layer.",
                        "Map real-world protocols to their OSI layers to build intuition: Ethernet (L2), IP (L3), TCP/UDP (L4), HTTP/TLS (L7/L6).",
                        "Understand encapsulation overhead when designing systems—each layer's header adds bytes that reduce the effective payload (e.g., Ethernet MTU of 1500 bytes minus IP and TCP headers limits payload to ~1460 bytes).",
                    ],
                    "interview_questions": [
                        "Name and describe each layer of the OSI model with an example protocol at each layer.",
                        "Explain the encapsulation process as data moves from the Application layer to the Physical layer.",
                        "What are the key differences between the OSI model and the TCP/IP model?",
                        "At which OSI layer do switches and routers operate, and why?",
                    ],
                    "related": [
                        ("TCP vs UDP", "../networking/tcp_vs_udp.md"),
                        ("HTTP/HTTPS", "../networking/http_https.md"),
                        ("DNS", "../networking/dns.md"),
                    ],
                },
                {
                    "filename": "tcp_vs_udp.md",
                    "title": "TCP vs UDP",
                    "overview": (
                        "TCP (Transmission Control Protocol) and UDP (User Datagram Protocol) are the two primary "
                        "transport-layer protocols in the TCP/IP suite, offering fundamentally different service "
                        "models. TCP provides reliable, ordered, connection-oriented byte-stream delivery by "
                        "establishing a connection via a three-way handshake, assigning sequence numbers to every "
                        "byte, and requiring acknowledgments for each segment received. UDP provides unreliable, "
                        "unordered, connectionless datagram delivery with minimal overhead—no handshake, no "
                        "sequence numbers, no acknowledgments.\n\n"
                        "TCP's reliability mechanisms include flow control (sliding window protocol where the "
                        "receiver advertises its available buffer size), congestion control (algorithms like slow "
                        "start, congestion avoidance, fast retransmit, and fast recovery that adapt the sending "
                        "rate to network conditions), and retransmission of lost segments detected via timeouts or "
                        "duplicate acknowledgments. These mechanisms make TCP ideal for applications requiring "
                        "complete, ordered data delivery such as web browsing, file transfer, and email.\n\n"
                        "UDP's simplicity and low overhead make it the protocol of choice for latency-sensitive "
                        "applications where occasional packet loss is acceptable: real-time gaming, voice and video "
                        "streaming, DNS queries, and IoT telemetry. Applications using UDP often implement their "
                        "own reliability mechanisms tailored to their specific needs—for example, QUIC (the "
                        "protocol underlying HTTP/3) builds reliable, multiplexed streams on top of UDP to avoid "
                        "TCP's head-of-line blocking problem."
                    ),
                    "key_concepts": [
                        (
                            "Three-Way Handshake",
                            "TCP connection establishment uses a three-message exchange: the client sends a SYN "
                            "segment with an initial sequence number (ISN), the server responds with SYN-ACK "
                            "containing its own ISN and acknowledging the client's ISN+1, and the client completes "
                            "the handshake with an ACK. This exchange synchronizes sequence numbers and establishes "
                            "connection state at both endpoints. Connection teardown uses a four-way handshake (FIN, "
                            "ACK, FIN, ACK) to gracefully close each direction of the full-duplex connection. The "
                            "TIME_WAIT state after closing ensures delayed segments are not misinterpreted by a new "
                            "connection using the same port pair.",
                        ),
                        (
                            "Flow Control and Congestion Control",
                            "Flow control prevents a fast sender from overwhelming a slow receiver by using a "
                            "receive window (rwnd) that the receiver advertises in each ACK. The sender limits its "
                            "unacknowledged data to min(cwnd, rwnd). Congestion control prevents the sender from "
                            "overwhelming the network. Slow start exponentially grows the congestion window (cwnd) "
                            "until a loss occurs or the slow-start threshold is reached, then congestion avoidance "
                            "grows cwnd linearly. Fast retransmit detects loss via three duplicate ACKs (without "
                            "waiting for timeout), and fast recovery avoids resetting cwnd to 1, instead halving it "
                            "for faster recovery.",
                        ),
                        (
                            "Reliability Mechanisms",
                            "TCP ensures reliable delivery through sequence numbers (tracking every byte sent), "
                            "cumulative acknowledgments (indicating the next expected byte), checksums (detecting "
                            "corruption), and retransmission timers (exponentially backed off). Selective "
                            "Acknowledgment (SACK) extends the basic cumulative scheme by allowing the receiver to "
                            "report non-contiguous blocks of received data, enabling the sender to retransmit only "
                            "truly lost segments rather than everything after the gap. These mechanisms combine to "
                            "guarantee that data arrives complete, in order, and uncorrupted.",
                        ),
                        (
                            "UDP Use Cases",
                            "UDP adds only an 8-byte header (source port, destination port, length, checksum) to "
                            "IP datagrams, offering minimal latency and no connection state overhead. DNS uses UDP "
                            "for its query-response pattern because establishing a TCP connection for a single small "
                            "query would be wasteful (though DNS over TCP is used for large responses and zone "
                            "transfers). Real-time media streaming tolerates occasional packet loss but cannot "
                            "tolerate TCP's retransmission delays. Online gaming sends frequent small state updates "
                            "where the latest state supersedes any lost packet. QUIC demonstrates that "
                            "sophisticated reliability can be built atop UDP when TCP's semantics are insufficient.",
                        ),
                    ],
                    "best_practices": [
                        "Choose TCP for any application requiring reliable, ordered data delivery (web, file transfer, database replication).",
                        "Choose UDP when low latency matters more than guaranteed delivery, and implement application-level reliability if needed.",
                        "Understand TCP congestion control behavior when debugging performance issues—bandwidth may be limited by cwnd rather than the network link.",
                        "Monitor TIME_WAIT socket counts on high-traffic servers, as excessive TIME_WAIT states can exhaust ephemeral ports.",
                    ],
                    "interview_questions": [
                        "Walk through the TCP three-way handshake and explain the purpose of each message.",
                        "Explain the difference between flow control and congestion control in TCP.",
                        "Why would an application choose UDP over TCP? Give specific examples.",
                        "What is head-of-line blocking in TCP, and how does QUIC (over UDP) solve it?",
                        "How does TCP detect and handle packet loss?",
                    ],
                    "related": [
                        ("OSI Model", "../networking/osi_model.md"),
                        ("HTTP/HTTPS", "../networking/http_https.md"),
                        ("REST vs gRPC", "../networking/rest_vs_grpc.md"),
                    ],
                },
                {
                    "filename": "http_https.md",
                    "title": "HTTP/HTTPS",
                    "overview": (
                        "HTTP (Hypertext Transfer Protocol) is the foundation of data communication on the World "
                        "Wide Web, defining a request-response protocol between clients and servers. Each HTTP "
                        "request specifies a method (GET, POST, PUT, DELETE, PATCH, etc.), a target resource URI, "
                        "headers containing metadata, and an optional body. Servers respond with a status code "
                        "(1xx informational, 2xx success, 3xx redirection, 4xx client error, 5xx server error), "
                        "response headers, and a body. HTTP is stateless—each request is independent, with state "
                        "management handled through cookies, sessions, or tokens.\n\n"
                        "HTTPS wraps HTTP inside a TLS (Transport Layer Security) connection, providing encryption, "
                        "integrity, and authentication. The TLS handshake negotiates a cipher suite, verifies the "
                        "server's identity via X.509 certificates, and establishes symmetric encryption keys using "
                        "asymmetric key exchange (typically ECDHE). TLS 1.3 reduces the handshake to one round trip "
                        "(from two in TLS 1.2), and supports 0-RTT resumption for repeat connections at the cost "
                        "of some replay vulnerability.\n\n"
                        "HTTP has evolved significantly: HTTP/1.1 introduced persistent connections and chunked "
                        "transfer encoding but still suffers from head-of-line blocking. HTTP/2 uses binary "
                        "framing, multiplexes multiple streams over a single TCP connection, supports header "
                        "compression (HPACK), and enables server push. HTTP/3 replaces TCP with QUIC (over UDP), "
                        "eliminating TCP-level head-of-line blocking and reducing connection establishment latency. "
                        "Understanding these protocol versions and their trade-offs is essential for web "
                        "performance optimization and systems design."
                    ),
                    "key_concepts": [
                        (
                            "HTTP Methods and Status Codes",
                            "GET retrieves a resource and should be idempotent and safe (no side effects). POST "
                            "submits data for processing (creation, form submission) and is neither safe nor "
                            "idempotent. PUT replaces a resource entirely and is idempotent. PATCH partially updates "
                            "a resource. DELETE removes a resource and is idempotent. Status codes communicate the "
                            "outcome: 200 OK, 201 Created, 204 No Content, 301/302 redirects, 400 Bad Request, "
                            "401 Unauthorized, 403 Forbidden, 404 Not Found, 429 Too Many Requests, 500 Internal "
                            "Server Error, 502 Bad Gateway, 503 Service Unavailable.",
                        ),
                        (
                            "Headers, Cookies, and Sessions",
                            "HTTP headers carry metadata about the request or response: Content-Type specifies the "
                            "media type, Authorization carries credentials, Cache-Control directs caching behavior, "
                            "and Accept-Encoding negotiates compression. Cookies are key-value pairs set by the "
                            "server via Set-Cookie and sent back by the client on subsequent requests, enabling "
                            "stateful sessions on top of the stateless HTTP protocol. Session IDs stored in cookies "
                            "reference server-side session state, while JWTs (JSON Web Tokens) encode session data "
                            "directly in the token, trading server-side storage for increased token size.",
                        ),
                        (
                            "HTTP/2 and HTTP/3",
                            "HTTP/2's binary framing layer divides communication into streams, messages, and "
                            "frames, enabling full multiplexing over a single TCP connection—eliminating HTTP/1.1's "
                            "head-of-line blocking at the application layer. HPACK compresses headers using a "
                            "static table, dynamic table, and Huffman coding. Server push allows the server to "
                            "proactively send resources the client will need. HTTP/3 uses QUIC, which provides "
                            "independent stream multiplexing at the transport layer (packet loss on one stream "
                            "does not block others), built-in TLS 1.3 encryption, connection migration via "
                            "connection IDs (surviving IP address changes), and faster connection establishment.",
                        ),
                        (
                            "TLS Handshake",
                            "In TLS 1.2, the handshake requires two round trips: ClientHello (supported ciphers, "
                            "random), ServerHello (chosen cipher, certificate, random), key exchange, and Finished "
                            "messages. TLS 1.3 reduces this to one round trip by combining key exchange with "
                            "ClientHello. The client sends supported key shares in the first message, the server "
                            "responds with its key share and encrypted extensions, and both sides derive the "
                            "session keys. Certificate verification uses a chain of trust: the server's certificate "
                            "is signed by a Certificate Authority (CA) whose root certificate the client trusts.",
                        ),
                    ],
                    "best_practices": [
                        "Always use HTTPS in production—TLS protects data in transit and is required by modern browsers for features like HTTP/2 and service workers.",
                        "Use appropriate HTTP methods and status codes to build clear, standards-compliant APIs that clients and intermediaries can understand.",
                        "Enable HTTP/2 on your server to benefit from multiplexing and header compression without changing application code.",
                        "Implement proper cache headers (Cache-Control, ETag, Last-Modified) to reduce latency and server load.",
                        "Set secure cookie attributes (HttpOnly, Secure, SameSite) to mitigate XSS and CSRF vulnerabilities.",
                    ],
                    "interview_questions": [
                        "Explain the difference between HTTP/1.1, HTTP/2, and HTTP/3—what problems does each version solve?",
                        "Walk through the TLS handshake process and explain how encryption keys are established.",
                        "What is the difference between cookies and JWTs for session management? What are the trade-offs?",
                        "Explain idempotency in the context of HTTP methods—which methods are idempotent and why does it matter?",
                    ],
                    "related": [
                        ("TCP vs UDP", "../networking/tcp_vs_udp.md"),
                        ("REST vs gRPC", "../networking/rest_vs_grpc.md"),
                        ("DNS", "../networking/dns.md"),
                    ],
                },
                {
                    "filename": "dns.md",
                    "title": "DNS",
                    "overview": (
                        "The Domain Name System (DNS) is a hierarchical, distributed naming system that translates "
                        "human-readable domain names (like www.example.com) into IP addresses that machines use to "
                        "route traffic. DNS is often called the phonebook of the internet and is critical "
                        "infrastructure—virtually every internet communication begins with a DNS lookup. The system "
                        "is designed for scalability and fault tolerance, distributing the global namespace across "
                        "thousands of authoritative name servers organized in a tree structure.\n\n"
                        "The DNS resolution process involves multiple actors: the client's stub resolver sends "
                        "queries to a recursive resolver (typically operated by the ISP or a public service like "
                        "8.8.8.8), which traverses the DNS hierarchy on the client's behalf. Starting at one of "
                        "the 13 root server clusters, the recursive resolver queries top-level domain (TLD) servers "
                        "(e.g., .com, .org), then authoritative servers for the specific domain, caching each "
                        "response according to its Time-to-Live (TTL) value. Iterative queries return referrals "
                        "to the next server, while recursive queries ask the server to fully resolve the name.\n\n"
                        "DNS records come in many types, each serving a specific purpose. A records map names to "
                        "IPv4 addresses, AAAA records map to IPv6 addresses, CNAME records create aliases, MX "
                        "records direct email routing, NS records delegate authority to name servers, TXT records "
                        "store arbitrary text (used for SPF, DKIM, domain verification), and SOA records contain "
                        "zone metadata. DNS caching at multiple levels (browser, OS resolver, recursive resolver) "
                        "dramatically reduces latency and load on authoritative servers, but TTL management is "
                        "crucial during DNS changes such as migrations."
                    ),
                    "key_concepts": [
                        (
                            "DNS Resolution Process",
                            "When a client requests www.example.com, the stub resolver checks its local cache, "
                            "then queries the configured recursive resolver. The recursive resolver checks its "
                            "cache, and on a miss, queries a root server which returns a referral to the .com TLD "
                            "servers. The resolver queries a .com TLD server which returns a referral to "
                            "example.com's authoritative name server. Finally, the authoritative server returns the "
                            "IP address. The recursive resolver caches each response (root referral, TLD referral, "
                            "final answer) according to its TTL, so subsequent queries resolve faster. The entire "
                            "process typically completes in under 100 milliseconds.",
                        ),
                        (
                            "Record Types",
                            "A records (Address) map a domain to an IPv4 address—the most common record type. AAAA "
                            "records do the same for IPv6. CNAME (Canonical Name) records alias one domain to "
                            "another (e.g., www.example.com to example.com), but cannot coexist with other record "
                            "types at the same name. MX (Mail Exchange) records specify mail servers with "
                            "priorities for email routing. NS (Name Server) records delegate a zone to specific "
                            "authoritative servers. TXT records store text strings used for email authentication "
                            "(SPF, DKIM, DMARC), domain ownership verification, and other metadata.",
                        ),
                        (
                            "Caching and TTL",
                            "DNS caching occurs at every level: the browser caches recent lookups (typically for "
                            "minutes), the OS resolver maintains a system-wide cache, and recursive resolvers cache "
                            "responses for the duration specified by each record's TTL (Time-to-Live). Long TTLs "
                            "reduce DNS traffic and latency but slow down propagation of changes. Short TTLs enable "
                            "faster updates but increase query load on authoritative servers. A common migration "
                            "strategy is to lower TTLs well in advance of a DNS change, make the change, verify "
                            "propagation, then raise TTLs back to their normal values.",
                        ),
                        (
                            "Recursive vs. Iterative Queries",
                            "In a recursive query, the client asks the resolver to provide the final answer, and "
                            "the resolver takes responsibility for following the chain of referrals. In an iterative "
                            "query, the server responds with the best answer it has (which may be a referral to "
                            "another server), and the querier must follow up. Stub resolvers typically send "
                            "recursive queries to their configured recursive resolver. Recursive resolvers "
                            "typically send iterative queries to authoritative servers. This separation of "
                            "responsibilities distributes the work efficiently and enables caching at the recursive "
                            "resolver layer.",
                        ),
                    ],
                    "best_practices": [
                        "Set appropriate TTLs based on how frequently records change—use shorter TTLs for records that may need rapid updates and longer TTLs for stable records.",
                        "Use multiple authoritative name servers in different geographic locations for redundancy and lower latency.",
                        "Lower TTLs before planned DNS migrations, then raise them after verifying the change has propagated.",
                        "Implement DNSSEC to authenticate DNS responses and prevent cache poisoning and spoofing attacks.",
                    ],
                    "interview_questions": [
                        "Walk through the complete DNS resolution process for a domain name, starting from the browser.",
                        "What are the main DNS record types, and when would you use each one?",
                        "Explain the difference between recursive and iterative DNS queries.",
                        "How does DNS caching work, and what role does TTL play?",
                        "What is DNS cache poisoning, and how can it be prevented?",
                    ],
                    "related": [
                        ("HTTP/HTTPS", "../networking/http_https.md"),
                        ("OSI Model", "../networking/osi_model.md"),
                    ],
                },
                {
                    "filename": "rest_vs_grpc.md",
                    "title": "REST vs gRPC",
                    "overview": (
                        "REST (Representational State Transfer) and gRPC (Google Remote Procedure Call) are two "
                        "dominant paradigms for building APIs and enabling communication between services. REST is "
                        "an architectural style that uses standard HTTP methods on resource-oriented URLs, "
                        "typically exchanging data as JSON. It leverages the existing web infrastructure—caches, "
                        "proxies, load balancers—and is human-readable, making it the default choice for public "
                        "APIs and web applications.\n\n"
                        "gRPC uses HTTP/2 as its transport and Protocol Buffers (protobuf) as its interface "
                        "definition language and serialization format. Services are defined in .proto files that "
                        "specify methods, request types, and response types, from which client and server code is "
                        "generated in multiple languages. Protobuf's binary encoding is significantly more compact "
                        "and faster to serialize/deserialize than JSON, and HTTP/2 enables multiplexed streams, "
                        "header compression, and four communication patterns: unary (request-response), server "
                        "streaming, client streaming, and bidirectional streaming.\n\n"
                        "The choice between REST and gRPC depends on the use case. REST excels for external-facing "
                        "APIs where broad client compatibility, human readability, and tooling support matter. gRPC "
                        "excels for internal microservice communication where performance, type safety, and "
                        "streaming are priorities. Many organizations use gRPC internally between services and "
                        "expose REST APIs at the edge via an API gateway that translates between the two. "
                        "Understanding both paradigms and their trade-offs is essential for systems design "
                        "discussions."
                    ),
                    "key_concepts": [
                        (
                            "REST Principles",
                            "REST is resource-oriented: each URL represents a resource (e.g., /users/123), and "
                            "standard HTTP methods define operations (GET to read, POST to create, PUT to replace, "
                            "DELETE to remove). REST APIs should be stateless (each request contains all information "
                            "needed to process it), support caching (via HTTP cache headers), and use hypermedia "
                            "links (HATEOAS) to guide clients through available actions. JSON is the dominant "
                            "serialization format due to its human readability and universal language support, "
                            "though it is verbose and slower to parse than binary formats.",
                        ),
                        (
                            "gRPC and Protocol Buffers",
                            "gRPC defines services and message types in .proto files using Protocol Buffers' IDL. "
                            "The protobuf compiler (protoc) generates strongly-typed client stubs and server "
                            "interfaces in languages like Go, Java, Python, and C++. Messages are serialized to a "
                            "compact binary format that is 3-10x smaller than JSON and faster to encode/decode. "
                            "gRPC leverages HTTP/2 for transport, providing multiplexed streams over a single "
                            "connection, flow control, and header compression. Built-in features include deadlines, "
                            "cancellation propagation, interceptors (middleware), and health checking.",
                        ),
                        (
                            "Streaming Patterns",
                            "gRPC supports four communication patterns. Unary RPCs are simple request-response, "
                            "analogous to a REST call. Server streaming sends a single request and receives a "
                            "stream of responses—useful for real-time feeds or pagination. Client streaming sends a "
                            "stream of requests and receives a single response—useful for file uploads or batch "
                            "processing. Bidirectional streaming allows both sides to send and receive "
                            "simultaneously—useful for chat applications, collaborative editing, or real-time "
                            "monitoring dashboards. REST has no native streaming support (WebSockets and SSE are "
                            "separate protocols).",
                        ),
                        (
                            "When to Use Each",
                            "Choose REST when building public APIs that need broad client compatibility (browsers, "
                            "mobile apps, third-party integrators), when human readability of requests and responses "
                            "aids debugging, and when leveraging HTTP caching infrastructure is important. Choose "
                            "gRPC for internal microservice communication where latency and bandwidth efficiency "
                            "matter, when strong typing and code generation reduce integration errors, and when "
                            "streaming communication is needed. A common hybrid approach uses gRPC between backend "
                            "services and an API gateway that translates to REST for external clients using "
                            "gRPC-Gateway or similar tools.",
                        ),
                    ],
                    "best_practices": [
                        "Design REST APIs around resources and use standard HTTP semantics—clients and intermediaries rely on these conventions.",
                        "Use gRPC for performance-critical internal service communication and invest in the .proto schema as a contract between teams.",
                        "Version your APIs explicitly (URL path for REST, package versioning for protobuf) to enable backward-compatible evolution.",
                        "Implement an API gateway pattern when exposing gRPC services to external REST clients, translating between protocols at the edge.",
                        "Use gRPC deadlines and cancellation propagation to prevent resource leaks from abandoned requests in distributed systems.",
                    ],
                    "interview_questions": [
                        "Compare REST and gRPC—what are the key differences in architecture, serialization, and communication patterns?",
                        "When would you choose gRPC over REST for a microservices architecture?",
                        "Explain the four gRPC streaming patterns and give a use case for each.",
                        "How does Protocol Buffers serialization compare to JSON in terms of performance and usability?",
                    ],
                    "related": [
                        ("HTTP/HTTPS", "../networking/http_https.md"),
                        ("TCP vs UDP", "../networking/tcp_vs_udp.md"),
                        ("OSI Model", "../networking/osi_model.md"),
                    ],
                },
            ],
        },
    },
}
