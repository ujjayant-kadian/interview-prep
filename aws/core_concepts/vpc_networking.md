# VPC & Networking

## Overview

Amazon Virtual Private Cloud (VPC) is the foundational networking layer in AWS. A VPC is a logically isolated virtual network that you define, spanning all Availability Zones in a region. Within a VPC, you create subnets — each subnet lives in a single Availability Zone and has a CIDR block that is a subset of the VPC CIDR. Subnets are classified as public (with a route to an internet gateway) or private (no direct internet route), and this distinction is purely a function of routing, not an inherent subnet property.

Traffic flow within a VPC is governed by route tables, security groups, and network ACLs (NACLs). Route tables contain rules that determine where network traffic is directed. Security groups act as stateful firewalls at the ENI (Elastic Network Interface) level — they evaluate rules for inbound and outbound traffic, and return traffic is automatically allowed. NACLs operate at the subnet level and are stateless, meaning you must explicitly allow both inbound and outbound traffic including ephemeral ports.

For internet access, public subnets use an Internet Gateway (IGW), which provides a target in the route table for internet-routable traffic and performs NAT for instances with public IPs. Private subnets access the internet through a NAT Gateway placed in a public subnet. VPC Peering enables direct private connectivity between two VPCs (even cross-account or cross-region) using AWS's backbone network, with no single point of failure or bandwidth bottleneck.

## Key Concepts

### Subnets (Public and Private)

A subnet is a range of IP addresses in your VPC, bound to a single Availability Zone. A public subnet has a route table entry directing 0.0.0.0/0 traffic to an Internet Gateway, and instances in it can have public or Elastic IP addresses. A private subnet routes internet-bound traffic through a NAT Gateway or NAT instance. Best practice is to deploy application tiers across multiple AZs: public subnets for load balancers, private subnets for application servers, and isolated private subnets for databases.

### Route Tables

Every subnet is associated with exactly one route table, which contains a set of rules (routes) that determine where traffic is directed. The most specific route wins. A default local route (matching the VPC CIDR) allows intra-VPC communication and cannot be removed. Additional routes can point to an IGW, NAT Gateway, VPC peering connection, VPN gateway, transit gateway, or VPC endpoint. The main route table is the default for subnets that are not explicitly associated with a custom table.

### Security Groups vs NACLs

Security groups are stateful firewalls attached to ENIs. They only support allow rules (no deny rules), and return traffic is automatically permitted. You can reference other security groups as sources, enabling patterns like 'allow traffic only from the web tier SG.' NACLs are stateless firewalls at the subnet boundary. They support both allow and deny rules, evaluated in order by rule number. Both inbound and outbound rules must be defined, including ephemeral port ranges for return traffic. NACLs are useful as a secondary defense layer and for blocking specific IPs.

### Internet Gateway and NAT Gateway

An Internet Gateway (IGW) is a horizontally scaled, redundant VPC component that enables communication between instances in a VPC and the internet. It performs 1:1 NAT for instances with public IPs. A NAT Gateway allows instances in private subnets to initiate outbound connections to the internet while preventing unsolicited inbound connections. NAT Gateways are managed by AWS, support up to 45 Gbps, and are deployed per-AZ for high availability.

### VPC Peering

VPC Peering creates a networking connection between two VPCs using private IP addresses, as if they were in the same network. It works cross-account and cross-region. Peering is not transitive — if VPC A peers with VPC B and VPC B peers with VPC C, VPC A cannot reach VPC C through VPC B. CIDR blocks must not overlap. For hub-and-spoke or many-to-many topologies, AWS Transit Gateway is the preferred solution.

## Best Practices

- Plan your CIDR ranges carefully to avoid overlaps, especially if you anticipate VPC peering or hybrid connectivity.
- Deploy resources across multiple Availability Zones with separate subnets per AZ for high availability.
- Use security groups as the primary firewall and NACLs as an additional defense-in-depth layer.
- Place NAT Gateways in each AZ to avoid cross-AZ data transfer charges and single points of failure.
- Use VPC Flow Logs for network traffic monitoring, troubleshooting, and security analysis.

## Common Interview Questions

- [ ] What makes a subnet public vs private? How would you set up a three-tier architecture in a VPC?
- [ ] Explain the difference between security groups and NACLs. Why are NACLs stateless and what does that mean in practice?
- [ ] How does a NAT Gateway work and why would you place one in each Availability Zone?
- [ ] What is VPC Peering and why is it not transitive? What alternative would you use for connecting many VPCs?

## Deep Dive Notes

<!-- TODO: Add your detailed notes, diagrams, and examples here -->

## Related Topics

- [IAM](../core_concepts/iam.md)
- [Elastic Load Balancing](../networking/elb.md)
- [Route 53](../networking/route53.md)
- [EC2](../compute/ec2.md)
