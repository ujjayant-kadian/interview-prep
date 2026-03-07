# Route 53

## Overview

Amazon Route 53 is a highly available and scalable DNS (Domain Name System) web service. It serves three main functions: domain registration (purchasing and managing domain names), DNS routing (translating domain names to IP addresses or other AWS resources), and health checking (monitoring the health of resources and triggering DNS failover). Route 53 is named after port 53, the traditional port for DNS traffic.

Route 53 uses hosted zones to manage DNS records for a domain. A public hosted zone contains records that determine how traffic is routed on the internet. A private hosted zone contains records that determine how traffic is routed within one or more VPCs. DNS records (A, AAAA, CNAME, MX, TXT, NS, SOA, etc.) map domain names to values. Route 53 also supports alias records, which are a Route 53-specific extension that maps to AWS resources (ALB, CloudFront, S3 websites, etc.) without CNAME limitations and at no additional charge for queries.

Route 53 provides several routing policies for sophisticated traffic management: Simple (single resource), Weighted (distribute traffic by percentage), Latency-based (route to the lowest-latency region), Failover (active-passive with health checks), Geolocation (route based on user location), Geoproximity (route based on geographic distance with bias), and Multivalue Answer (return multiple healthy targets). Health checks monitor endpoint health and can trigger automatic DNS failover.

## Key Concepts

### Hosted Zones

A hosted zone is a container for DNS records for a domain. A public hosted zone routes traffic from the internet. A private hosted zone routes traffic within associated VPCs — it is not resolvable from the internet. When you register a domain with Route 53 or transfer it, a public hosted zone is created automatically. Each hosted zone has NS (name server) and SOA (start of authority) records. You are charged per hosted zone per month and per DNS query.

### Record Types

A records map a domain to an IPv4 address. AAAA records map to IPv6. CNAME records create an alias from one domain to another (cannot be used at the zone apex). Alias records are Route 53-specific and can point to AWS resources like ALB, CloudFront, S3 website, and another Route 53 record — they work at the zone apex and are free for AWS resource queries. MX records specify mail servers. TXT records contain text data for verification. NS records delegate a subdomain to other name servers.

### Routing Policies

Simple routing returns a single record value (or multiple values, returned in random order). Weighted routing distributes traffic across resources in proportions you specify (e.g., 70/30). Latency-based routing sends traffic to the region with the lowest latency for the user. Failover routing uses health checks to route traffic to a primary resource and automatically fail over to a secondary. Geolocation routing directs traffic based on the user's geographic location (continent, country, or US state).

### Health Checks and DNS Failover

Route 53 health checks monitor endpoints by sending requests at regular intervals (10 or 30 seconds) from multiple locations globally. A health check can monitor an endpoint by IP or domain name, monitor the status of other health checks (calculated health check), or monitor a CloudWatch alarm state. When a health check fails, Route 53 stops including the associated record in DNS responses. Combined with failover routing, this enables automatic DNS failover to standby resources.

## Best Practices

- Use alias records instead of CNAME records when pointing to AWS resources — they work at the zone apex and are free.
- Configure health checks for all routing policies that support them to enable automatic failover.
- Use latency-based routing for multi-region deployments to direct users to the nearest Region.
- Set appropriate TTL values — lower TTLs enable faster failover but increase DNS query volume and cost.

## Common Interview Questions

- [ ] What is the difference between a CNAME record and an alias record in Route 53?
- [ ] Describe the Route 53 routing policies. When would you use latency-based vs geolocation routing?
- [ ] How does Route 53 health checking and DNS failover work? Design a failover architecture.
- [ ] Explain the difference between a public and private hosted zone.

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [CloudFront](../networking/cloudfront.md)
- [Elastic Load Balancing](../networking/elb.md)
- [VPC & Networking](../core_concepts/vpc_networking.md)
