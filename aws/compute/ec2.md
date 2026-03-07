# EC2 (Elastic Compute Cloud)

## Overview

Amazon EC2 provides resizable virtual servers (instances) in the cloud, giving you complete control over compute resources including the operating system, networking, and storage. EC2 is the foundational compute service in AWS, and understanding it deeply is essential because many other services (ECS, EKS, EMR, etc.) run on EC2 under the hood. Instances are launched from Amazon Machine Images (AMIs), which are templates containing the OS, application server, and applications.

EC2 instance types are organized into families optimized for different workloads: General Purpose (M, T series) for balanced compute/memory, Compute Optimized (C series) for CPU-intensive workloads, Memory Optimized (R, X series) for in-memory databases and caches, Storage Optimized (I, D series) for high sequential I/O, and Accelerated Computing (P, G series) for GPU workloads. The instance type naming convention (e.g., m5.xlarge) encodes the family, generation, and size.

EC2 pricing models significantly impact cost: On-Demand instances charge per second with no commitment, Reserved Instances (RIs) offer up to 72% discount for 1 or 3-year commitments, Spot Instances offer up to 90% discount for interruptible workloads using spare capacity, and Savings Plans provide flexible discounts based on a commitment to a consistent amount of usage. Understanding placement groups (cluster, spread, partition) is also important for controlling instance placement across the underlying hardware.

## Key Concepts

### Instance Types and Families

EC2 instance types determine the hardware of the host computer. Each instance type offers different combinations of CPU, memory, storage, and networking capacity. The naming convention follows the pattern: family + generation + optional attributes + size (e.g., c5n.2xlarge = Compute optimized, 5th generation, network-enhanced, 2xlarge size). T-series instances use a CPU credit model where you accumulate credits during low usage and spend them during bursts, making them cost-effective for variable workloads.

### Amazon Machine Images (AMIs)

An AMI is a template that contains the software configuration (OS, application server, applications) required to launch an instance. AMIs can be AWS-provided (Amazon Linux, Ubuntu), marketplace AMIs from third-party vendors, or custom AMIs you create from configured instances. AMIs are Region-specific but can be copied across Regions. They include a block device mapping that specifies the EBS volumes to attach at launch.

### Instance Store vs EBS

Instance store provides temporary block-level storage physically attached to the host machine. It offers very high I/O performance but data is lost when the instance stops, terminates, or the underlying hardware fails. EBS (Elastic Block Store) provides persistent, network-attached block storage that persists independently from the instance lifecycle. EBS volumes can be detached and reattached to other instances in the same AZ. For data that must survive instance termination, always use EBS.

### Placement Groups

Placement groups influence how instances are placed on underlying hardware. Cluster placement groups pack instances close together within a single AZ for low-latency, high-throughput networking (ideal for HPC). Spread placement groups place instances on distinct hardware racks, reducing correlated failures (max 7 instances per AZ). Partition placement groups distribute instances across logical partitions on separate racks, useful for large distributed systems like HDFS and Cassandra.

### Pricing Models

On-Demand provides maximum flexibility with per-second billing and no commitments. Reserved Instances (Standard and Convertible) offer significant discounts for 1 or 3-year terms, with options for All Upfront, Partial Upfront, or No Upfront payment. Spot Instances let you bid on unused EC2 capacity at up to 90% discount, but AWS can reclaim instances with a 2-minute warning. Savings Plans offer similar discounts with more flexibility — Compute Savings Plans apply to any EC2 instance family, region, OS, or tenancy.

## Best Practices

- Right-size instances using AWS Compute Optimizer and CloudWatch metrics before committing to Reserved Instances.
- Use Auto Scaling groups to maintain application availability and scale capacity based on demand.
- Create custom AMIs with your application pre-configured (golden AMIs) for faster, more consistent launches.
- Use Spot Instances for fault-tolerant workloads like batch processing, CI/CD, and stateless web servers.
- Enable detailed monitoring (1-minute intervals) in production for better visibility and faster Auto Scaling response.

## Common Interview Questions

- [ ] Explain the different EC2 pricing models. When would you choose Spot over Reserved Instances?
- [ ] What is the difference between instance store and EBS? When would you use each?
- [ ] Describe the three types of placement groups and give a use case for each.
- [ ] How do T-series burstable instances work? What happens when CPU credits are exhausted?
- [ ] Walk through the process of launching an EC2 instance — what decisions do you need to make?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [Auto Scaling](../compute/auto_scaling.md)
- [EBS](../storage/ebs.md)
- [VPC & Networking](../core_concepts/vpc_networking.md)
- [Elastic Load Balancing](../networking/elb.md)
