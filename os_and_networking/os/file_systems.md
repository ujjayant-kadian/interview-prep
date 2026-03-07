# File Systems

## Overview

A file system organizes and manages data on storage devices, providing the abstraction of named files and directories on top of raw block devices. It handles allocation of disk blocks to files, maintains metadata (permissions, timestamps, size), and provides operations for creating, reading, writing, and deleting files. The file system is a critical interface between applications and persistent storage, and its design profoundly affects performance, reliability, and data integrity.

Inodes are the fundamental metadata structure in Unix file systems—each inode stores the file's attributes and a set of pointers (direct, indirect, double indirect, triple indirect) to the data blocks on disk. Directories are simply files that map names to inode numbers. This separation of names from metadata enables hard links (multiple names pointing to the same inode) and simplifies operations like rename (updating a directory entry without moving data).

Modern file systems like ext4 and NTFS use journaling to protect against data corruption from crashes. A journal records intended changes before applying them to the file system; if a crash occurs, the journal is replayed during recovery to complete or roll back partial operations. ext4 defaults to metadata journaling for performance, while full data journaling offers stronger consistency at higher overhead. File descriptors are integer handles that the OS assigns to open files, abstracting the underlying inode and maintaining per-process state such as the current file offset. Understanding buffered vs. direct I/O is essential for performance tuning: buffered I/O uses the kernel page cache for transparent caching, while direct I/O bypasses the cache for applications that manage their own caching (e.g., databases).

## Key Concepts

### Inodes and Directory Structure

An inode contains the file's metadata—owner, permissions, timestamps (created, modified, accessed), size, and link count—along with pointers to data blocks. Direct pointers address the first ~48 KB of data (12 pointers × 4 KB blocks), while indirect, double indirect, and triple indirect pointers reference blocks of pointers, enabling files up to several terabytes. Directories map filename strings to inode numbers using linear lists, hash tables, or B-trees (ext4 uses HTree, a hash-based B-tree, for large directories). Symbolic links store a path string and are resolved at access time, unlike hard links which directly reference the inode.

### Journaling and Crash Recovery

Journaling file systems maintain a write-ahead log (journal) of pending changes. In metadata-only journaling (ext4 default), only metadata changes (inode updates, directory modifications, block allocations) are journaled; data blocks are written directly. Full journaling journals both metadata and data for maximum consistency at the cost of writing data twice. On crash recovery, the file system replays committed journal transactions and discards incomplete ones, restoring the file system to a consistent state in seconds rather than requiring a full fsck scan.

### ext4 and NTFS

ext4 is the default Linux file system, supporting volumes up to 1 EiB, files up to 16 TiB, extents-based allocation (contiguous block ranges replacing indirect block lists), delayed allocation for better contiguity, and online resizing. NTFS is the Windows default, using a Master File Table (MFT) where each file is a row with attribute streams (data, filename, security descriptor). NTFS supports transparent compression, encryption (EFS), alternate data streams, and change journals for efficient backup and indexing.

### File Descriptors and Buffered vs. Direct I/O

A file descriptor is an integer index into a per-process table of open file entries, each pointing to a system-wide open file table entry that tracks the current offset and access mode, which in turn points to the inode. Buffered I/O (the default) routes reads and writes through the kernel page cache, enabling read-ahead, write-behind, and memory-mapped access. Direct I/O (O_DIRECT on Linux) bypasses the page cache, requiring aligned buffers and transferring data directly between user space and disk, which is essential for databases that implement their own buffer pool to avoid double caching.

## Best Practices

- Choose the appropriate journaling mode based on your consistency requirements—metadata-only for general use, full journaling for critical data where performance is secondary.
- Use direct I/O for database engines and applications that manage their own caching to avoid double-buffering overhead.
- Monitor inode usage alongside disk space—file systems can run out of inodes before running out of blocks when storing many small files.
- Leverage extent-based allocation (ext4 extents) for large files to reduce fragmentation and metadata overhead compared to indirect block lists.

## Common Interview Questions

- [ ] Explain the inode structure and how a file's data blocks are located using direct and indirect pointers.
- [ ] What is journaling in file systems, and how does it differ from a full fsck recovery?
- [ ] Describe the file descriptor table hierarchy (per-process table, system-wide open file table, inode table) and what each level stores.
- [ ] When would you use direct I/O instead of buffered I/O, and why?
- [ ] Compare ext4 and NTFS—what are the key architectural differences?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Memory Management](../os/memory_management.md)
- [Virtual Memory](../os/virtual_memory.md)
