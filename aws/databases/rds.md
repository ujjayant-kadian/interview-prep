# RDS (Relational Database Service)

## Overview

Amazon RDS is a managed relational database service that simplifies the setup, operation, and scaling of relational databases in the cloud. RDS handles time-consuming administration tasks like hardware provisioning, database setup, patching, and backups, allowing you to focus on your application. RDS supports multiple database engines: Amazon Aurora (MySQL and PostgreSQL compatible), MySQL, PostgreSQL, MariaDB, Oracle, and Microsoft SQL Server.

A DB instance is the fundamental building block of RDS — it is an isolated database environment running in the cloud. You choose the DB instance class (CPU, memory), allocated storage (EBS-backed, with options for gp3, io1/io2, or magnetic), and the database engine and version. RDS handles automated backups (point-in-time recovery within a retention window up to 35 days) and manual snapshots (which persist until you delete them).

For high availability, RDS Multi-AZ deployments maintain a synchronous standby replica in a different Availability Zone. If the primary instance fails, RDS automatically fails over to the standby, typically within 60-120 seconds. Read replicas provide read scaling by creating asynchronous copies of the database — read traffic can be directed to replicas to offload the primary. Read replicas can be in the same Region, a different Region (for disaster recovery or serving users in other regions), or promoted to standalone databases. Amazon Aurora takes these concepts further with a distributed, fault-tolerant storage layer and up to 15 read replicas with sub-10ms replica lag.

## Key Concepts

### DB Instances

A DB instance is a database environment in the cloud with compute and storage. Instance classes determine the compute and memory capacity (e.g., db.m6g.xlarge). Storage uses EBS volumes and can be configured with gp3 (general purpose SSD), io1/io2 (provisioned IOPS), or magnetic (legacy). Storage Auto Scaling automatically increases storage when the free storage falls below a threshold. You can modify instance class and storage with minimal downtime using Multi-AZ.

### Multi-AZ Deployments

Multi-AZ creates a synchronous standby replica in a different AZ. The primary handles all reads and writes; the standby receives real-time replication via synchronous storage-level replication. Failover is automatic — RDS updates the DNS record to point to the standby, which becomes the new primary. Failover triggers include AZ outage, primary instance failure, instance type change, and manual reboot with failover. Multi-AZ is for availability, not read scaling.

### Read Replicas

Read replicas use asynchronous replication to create copies of the database that serve read traffic. You can create up to 5 read replicas for MySQL, MariaDB, PostgreSQL, and Oracle (15 for Aurora). Replicas can be within the same AZ, cross-AZ, or cross-Region. Applications direct read queries to replica endpoints to offload the primary. Replica lag is the delay between a write on the primary and its availability on the replica. Replicas can be promoted to standalone databases for disaster recovery.

### Amazon Aurora

Aurora is a MySQL and PostgreSQL-compatible database built for the cloud. Its storage layer automatically replicates data 6 ways across 3 AZs, providing 99.99% availability. Aurora supports up to 15 read replicas with sub-10ms replica lag (compared to seconds for standard RDS replicas). Aurora Serverless v2 automatically scales compute capacity based on demand. Aurora Global Database provides cross-region replication with sub-second replication lag for disaster recovery and low-latency global reads.

### Automated Backups

RDS automated backups perform daily snapshots and capture transaction logs, enabling point-in-time recovery (PITR) to any second within the retention period (1-35 days, default 7). Backups are stored in S3. PITR creates a new DB instance restored to the specified point in time. Manual snapshots are user-initiated and persist until explicitly deleted, even after the DB instance is deleted. Snapshots can be copied across Regions and shared with other accounts.

## Best Practices

- Enable Multi-AZ for all production databases to ensure automatic failover and high availability.
- Use read replicas to offload read traffic from the primary and improve application read performance.
- Set the backup retention period to at least 7 days and test point-in-time recovery procedures regularly.
- Use Aurora for new MySQL/PostgreSQL workloads where you need high availability and performance at scale.

## Common Interview Questions

- [ ] Explain the difference between Multi-AZ and Read Replicas. When would you use each?
- [ ] How does RDS automated backup and point-in-time recovery work?
- [ ] What makes Aurora different from standard RDS MySQL or PostgreSQL? What are the advantages?
- [ ] Describe how you would design a highly available database tier using RDS.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [DynamoDB](../databases/dynamodb.md)
- [ElastiCache](../databases/elasticache.md)
- [VPC & Networking](../core_concepts/vpc_networking.md)
