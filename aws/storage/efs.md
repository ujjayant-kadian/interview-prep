# EFS (Elastic File System)

## Overview

Amazon Elastic File System (EFS) provides a fully managed, elastic, shared file system that can be mounted concurrently by thousands of EC2 instances, ECS containers, Lambda functions, and on-premises servers. Unlike EBS, which is a block device attached to a single instance, EFS provides a POSIX-compliant file system interface with standard file system semantics (directories, permissions, locks), making it suitable for workloads that require shared storage.

EFS automatically grows and shrinks as you add and remove files, so you never need to provision storage capacity. It stores data redundantly across multiple AZs within a Region for durability and availability. Mount targets are created in each AZ's subnet, and clients connect through these mount targets using the NFS v4.1 protocol. EFS supports two performance modes: General Purpose (default, low latency) and Max I/O (higher aggregate throughput for highly parallel workloads).

EFS offers two throughput modes: Bursting (throughput scales with file system size) and Provisioned (you specify throughput independent of size). Storage classes include Standard (frequently accessed), Infrequent Access (IA), and Archive, with lifecycle policies to automatically move files between classes. EFS access points simplify managing application access by enforcing a specific POSIX user/group, root directory, and permissions — useful for containerized applications and Lambda functions.

## Key Concepts

### File Systems and Mount Targets

An EFS file system is the primary resource — it stores your data and metadata. Mount targets are the network access points for the file system, created in one or more AZ subnets. Each mount target has an IP address and DNS name. EC2 instances mount the file system using the NFS protocol via the mount target in their AZ. For high availability, create mount targets in all AZs where you have instances. Security groups on mount targets control which instances can connect.

### Performance Modes

General Purpose mode provides the lowest latency and is suitable for most workloads (web serving, content management, home directories). It supports up to 35,000 IOPS. Max I/O mode supports higher levels of aggregate throughput and IOPS at the cost of slightly higher latency. It is designed for highly parallel big data and media processing workloads that need to maximize total throughput across many clients. Elastic Throughput is a newer mode that automatically scales throughput based on workload needs.

### Throughput Modes

Bursting Throughput provides a baseline throughput proportional to the file system size (50 KB/s per GB), with the ability to burst to higher levels using burst credits. Small file systems (< 1 TB) get a minimum burst throughput of 100 MB/s. Provisioned Throughput lets you specify the throughput independent of the file system size, useful when you need consistently high throughput with a small amount of stored data. Elastic Throughput automatically scales up to the needed throughput and you pay only for what you use.

### Access Points

EFS access points are application-specific entry points that enforce a POSIX user identity (UID/GID), a root directory path, and optional directory creation permissions. They simplify shared file system access for multiple applications by isolating each application to its own directory with its own identity, without requiring coordination between applications. Access points are particularly useful with ECS and Lambda, where you can map a container or function to a specific access point.

## Best Practices

- Use EFS lifecycle policies to automatically move infrequently accessed files to IA storage for cost savings.
- Create mount targets in all AZs where your compute resources run for high availability and low latency.
- Use access points to enforce per-application isolation on shared file systems.
- Choose the appropriate throughput mode — Elastic Throughput is often the best default for variable workloads.

## Common Interview Questions

- [ ] Compare EFS, EBS, and S3. When would you use each for storage?
- [ ] How does EFS achieve high availability and durability?
- [ ] Explain the difference between EFS performance modes and throughput modes.
- [ ] What are EFS access points and how do they simplify multi-tenant or multi-application access?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [EBS](../storage/ebs.md)
- [S3](../storage/s3.md)
- [ECS](../compute/ecs.md)
