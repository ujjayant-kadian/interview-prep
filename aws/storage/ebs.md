# EBS (Elastic Block Store)

## Overview

Amazon Elastic Block Store (EBS) provides persistent block-level storage volumes for use with EC2 instances. An EBS volume behaves like a raw, unformatted block device that you can mount as a file system or use as a raw block device. EBS volumes are automatically replicated within their Availability Zone to protect against hardware failure. They persist independently from the EC2 instance lifecycle, meaning data survives instance stops and terminations (unless the DeleteOnTermination flag is set).

EBS offers several volume types optimized for different performance characteristics and cost profiles. General Purpose SSD (gp3/gp2) provides a balance of price and performance for most workloads. Provisioned IOPS SSD (io2/io1) delivers sustained high IOPS for databases and I/O-intensive applications. Throughput Optimized HDD (st1) provides low-cost magnetic storage for large, sequential workloads. Cold HDD (sc1) is the lowest-cost option for infrequently accessed data.

EBS snapshots are point-in-time copies of volumes stored in S3 (managed by AWS, not visible in your S3 buckets). Snapshots are incremental — only the blocks that have changed since the last snapshot are stored. You can create new volumes from snapshots in any AZ within the same Region, copy snapshots across Regions, and share snapshots with other AWS accounts. EBS encryption uses AWS KMS to encrypt volumes, snapshots, and data in transit between the instance and the volume, with minimal impact on performance.

## Key Concepts

### Volume Types

gp3 is the latest General Purpose SSD, providing a baseline of 3,000 IOPS and 125 MB/s throughput regardless of size, with the ability to provision up to 16,000 IOPS and 1,000 MB/s independently. gp2 provides burst IOPS based on volume size (3 IOPS per GB, max 16,000). io2 Block Express delivers up to 256,000 IOPS and 4,000 MB/s for the most demanding databases. st1 provides up to 500 MB/s throughput for sequential workloads like data warehouses and log processing. sc1 provides up to 250 MB/s for the lowest-cost cold storage.

### Snapshots

EBS snapshots are incremental backups stored in AWS-managed S3. The first snapshot copies all data; subsequent snapshots only copy changed blocks. Despite being incremental, any single snapshot contains everything needed to restore the volume — you can delete older snapshots without affecting newer ones. Snapshots can be used to create new volumes in any AZ, copy volumes across AZs or Regions, and migrate encrypted volumes to different KMS keys.

### Encryption

EBS encryption provides at-rest and in-transit encryption for volumes and snapshots using AES-256 and AWS KMS keys. When you create an encrypted volume, all data on the volume, all snapshots taken from it, and all volumes created from those snapshots are encrypted. You can use the default aws/ebs key or a customer-managed KMS key. Encryption is handled transparently by EC2 with negligible performance impact. You can set an account-level default to encrypt all new volumes.

### IOPS and Throughput

IOPS (Input/Output Operations Per Second) measures random read/write performance, critical for databases. Throughput (MB/s) measures sequential read/write performance, important for big data and streaming workloads. gp3 decouples IOPS and throughput from volume size, letting you provision exactly what you need. The maximum IOPS also depends on the EC2 instance type — the instance must support enough EBS bandwidth to fully utilize the volume's provisioned IOPS and throughput.

## Best Practices

- Use gp3 instead of gp2 for most workloads — gp3 provides better price-performance with independently configurable IOPS and throughput.
- Create regular EBS snapshots and consider using Amazon Data Lifecycle Manager to automate snapshot schedules.
- Enable encryption by default at the account level so all new volumes are encrypted automatically.
- Right-size volumes based on both capacity and performance needs — monitor IOPS and throughput usage with CloudWatch.

## Common Interview Questions

- [ ] Compare the EBS volume types (gp3, io2, st1, sc1). When would you use each?
- [ ] How do EBS snapshots work? Why are they incremental and what does that mean for deleting old snapshots?
- [ ] Explain EBS encryption. What is encrypted and what key management options exist?
- [ ] What is the difference between instance store and EBS? When would you choose instance store?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [EC2](../compute/ec2.md)
- [S3](../storage/s3.md)
- [EFS](../storage/efs.md)
