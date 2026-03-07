# Regions & Availability Zones

## Overview

AWS's global infrastructure is built around Regions, Availability Zones (AZs), and edge locations. A Region is a separate geographic area (e.g., us-east-1 in Northern Virginia, eu-west-1 in Ireland) that contains multiple, isolated Availability Zones. Each AZ consists of one or more discrete data centers with redundant power, networking, and connectivity. AZs within a Region are connected via low-latency, high-throughput, redundant networking, making it practical to build highly available applications that span multiple AZs.

Choosing the right Region depends on several factors: data residency and compliance requirements (some regulations mandate data stays in a specific country), proximity to end users (lower latency), service availability (not all services are available in all Regions), and pricing (costs vary by Region). Some services are global and do not require Region selection, including IAM, Route 53, CloudFront, and AWS Organizations.

Edge locations are part of the AWS CloudFront CDN and are spread across many more cities than Regions. They cache content close to end users to reduce latency. Regional Edge Caches sit between CloudFront edge locations and the origin, providing an additional caching layer for less frequently accessed content. AWS Local Zones and Wavelength Zones extend AWS infrastructure to the edge for ultra-low-latency use cases.

## Key Concepts

### Regions

An AWS Region is a physical location around the world where AWS clusters data centers. Each Region is completely independent and isolated from other Regions, providing fault isolation. Data is not replicated between Regions unless you explicitly configure it (e.g., S3 Cross-Region Replication, RDS cross-region read replicas). AWS has over 30 launched Regions globally. Each Region has a code name (e.g., us-west-2) and a friendly name (e.g., US West - Oregon).

### Availability Zones

Each Region contains at least three Availability Zones. An AZ is one or more data centers with independent power, cooling, and physical security. AZs are physically separated by a meaningful distance (up to 100 km / 60 miles) but connected with high-bandwidth, low-latency networking. Deploying across multiple AZs is the foundation of high availability on AWS. Services like RDS Multi-AZ, ELB, and Auto Scaling groups are designed to distribute resources across AZs automatically.

### Edge Locations

Edge locations are sites that CloudFront uses to cache copies of your content closer to end users. There are hundreds of edge locations globally, far more than the number of Regions. Beyond CloudFront, edge locations are also used by AWS WAF, AWS Shield, Route 53, and Lambda@Edge. Regional Edge Caches provide a mid-tier cache between edge locations and the origin server, improving cache hit ratios for content that is not popular enough to stay at the edge.

### Data Residency and Compliance

AWS never moves your data between Regions without your explicit action. This is critical for compliance with regulations like GDPR (EU), PDPA (Singapore), and various data sovereignty laws. You can use AWS Config rules and Service Control Policies (SCPs) to enforce that resources are only created in approved Regions. Some regulated industries also require specific AWS compliance programs (HIPAA, PCI-DSS, FedRAMP) which are available in certain Regions.

## Best Practices

- Design multi-AZ architectures by default for production workloads to achieve high availability.
- Select Regions based on compliance requirements, latency to users, available services, and cost.
- Use Service Control Policies to restrict resource creation to approved Regions.
- Understand which AWS services are global vs regional and plan accordingly.

## Common Interview Questions

- [ ] What is the difference between a Region and an Availability Zone? How many AZs does a typical Region have?
- [ ] How would you design an application for high availability using multiple AZs?
- [ ] What factors would you consider when choosing an AWS Region for a new workload?
- [ ] Name some AWS services that are global (not Region-scoped). Why is that distinction important?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [VPC & Networking](../core_concepts/vpc_networking.md)
- [CloudFront](../networking/cloudfront.md)
- [Well-Architected Framework](../core_concepts/well_architected_framework.md)
